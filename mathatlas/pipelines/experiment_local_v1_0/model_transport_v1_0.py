"""One-attempt visible-answer transport; no task files, retries, or hidden reasoning.

The caller owns request authorization, prompt construction, retry policy, and
checkpointing. API authorization is explicit and credentials are read only in
that lane. Missing service metadata remains null, rather than being invented.
"""
import hashlib
import math
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.parse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerank_core_v1_1 import canonical
from safe_judge_v1_0 import ProtocolError, post_json, validate_endpoint


class GenerationError(RuntimeError):
    """Sanitized failure suitable for a pending-attempt record, not a low score."""

    def __init__(self, error_type, *, http_status=None, delivery_unknown=False,
                 wall_ms=None, request_sha256=None):
        super().__init__("generation interrupted: " + error_type)
        self.error_type = error_type
        self.http_status = http_status
        self.status = http_status
        self.delivery_unknown = delivery_unknown
        self.wall_ms = wall_ms
        self.request_sha256 = request_sha256


def _integer_or_null(value):
    if value is not None and (type(value) is not int or value < 0):
        raise ProtocolError("invalid integer metadata")
    return value


def _string_or_null(value):
    if value is not None and (type(value) is not str or not value.strip()):
        raise ProtocolError("invalid string metadata")
    return value


def _unpack(response, lane):
    if type(response) is not dict or "error" in response:
        raise ProtocolError("invalid service envelope")
    actual_model = _string_or_null(response.get("model"))
    durations = dict.fromkeys(("total_duration_ns", "load_duration_ns",
                               "prompt_eval_duration_ns", "eval_duration_ns"))
    if lane == "local":
        if "done" in response and response["done"] is not True:
            raise ProtocolError("nonterminal local response")
        message = response.get("message")
        finish = _string_or_null(response.get("done_reason"))
        allowed_finish = {None, "stop", "length"}
        prompt_tokens = _integer_or_null(response.get("prompt_eval_count"))
        completion_tokens = _integer_or_null(response.get("eval_count"))
        total_tokens = (prompt_tokens + completion_tokens
                        if prompt_tokens is not None and completion_tokens is not None else None)
        durations = {name: _integer_or_null(response.get(name.removesuffix("_ns")))
                     for name in durations}
    else:
        choices = response.get("choices")
        if type(choices) is not list or len(choices) != 1 or type(choices[0]) is not dict:
            raise ProtocolError("expected one completion")
        choice = choices[0]
        if "index" in choice and (type(choice["index"]) is not int or choice["index"] != 0):
            raise ProtocolError("invalid completion index")
        message = choice.get("message")
        finish = _string_or_null(choice.get("finish_reason"))
        allowed_finish = {None, "stop", "length", "max_tokens", "content_filter", "refusal"}
        usage = response.get("usage")
        if usage is None:
            usage = {}
        if type(usage) is not dict:
            raise ProtocolError("invalid usage metadata")
        prompt_tokens = _integer_or_null(usage.get("prompt_tokens"))
        completion_tokens = _integer_or_null(usage.get("completion_tokens"))
        total_tokens = _integer_or_null(usage.get("total_tokens"))
    if finish not in allowed_finish or type(message) is not dict:
        raise ProtocolError("unsupported completion envelope")
    if "role" in message and message["role"] != "assistant":
        raise ProtocolError("invalid message role")
    if message.get("tool_calls") or message.get("function_call"):
        raise ProtocolError("tool execution is not enabled")
    refusal = message.get("refusal")
    if refusal is not None and type(refusal) is not str:
        raise ProtocolError("invalid refusal field")
    refused = bool(refusal and refusal.strip()) or finish in {"content_filter", "refusal"}
    if "content" not in message and not refused:
        raise ProtocolError("missing visible content")
    answer = message.get("content")
    if answer is None:
        answer = ""
    if type(answer) is not str:
        raise ProtocolError("nontext visible content")
    # Do not read, copy, fall back to, or persist thinking/reasoning fields.
    if refused:
        status = "refused"
    elif finish in {"length", "max_tokens"}:
        status = "truncated_output"
    elif not answer.strip():
        status = "empty_output"
    else:
        status = "completed"
    return {"status": status, "answer": answer, "finish_reason": finish,
            "prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens,
            "total_tokens": total_tokens, "actual_model": actual_model, **durations}


def _validate(model, prompt, lane, endpoint, max_tokens, timeout, seed):
    if (lane not in ("local", "api") or type(model) is not str or not model.strip()
            or type(prompt) is not str or not prompt.strip()
            or type(max_tokens) is not int or max_tokens <= 0
            or type(timeout) not in (int, float) or not math.isfinite(timeout) or timeout <= 0
            or type(seed) is not int or type(endpoint) is not str):
        raise GenerationError("CONFIGURATION_ERROR")
    invalid = False
    try:
        validate_endpoint(endpoint, lane)
        parsed = urllib.parse.urlsplit(endpoint)
        if parsed.port is not None and parsed.port <= 0:
            invalid = True
        if lane == "api" and not parsed.path.endswith("/chat/completions"):
            invalid = True
    except (ValueError, TypeError):
        invalid = True
    if invalid:
        raise GenerationError("CONFIGURATION_ERROR")


def generate(model, prompt, *, lane="local",
             endpoint="http://127.0.0.1:11434/api/chat", max_tokens=1024,
             timeout=900, seed=20260907, external_authorized=False, transport=None,
             json_output=False):
    """Send one request and normalize visible content without altering its text.

    ``transport`` uses ``(endpoint, request_bytes, headers, timeout)`` and returns
    the decoded response object. The default disables proxies and redirects.
    ``GenerationError`` deliberately contains no provider error body or raw
    exception text. HTTP/protocol responses have delivery_unknown=False;
    transport exceptions remain conservatively delivery_unknown=True.
    """
    _validate(model, prompt, lane, endpoint, max_tokens, timeout, seed)
    if type(json_output) is not bool or (json_output and lane != "local"):
        raise GenerationError("CONFIGURATION_ERROR")
    headers = {"Content-Type": "application/json"}
    request = {"model": model, "messages": [{"role": "user", "content": prompt}]}
    if lane == "local":
        request.update(stream=False, options={"temperature": 0, "seed": seed,
                                              "num_predict": max_tokens})
        if json_output:
            request["format"] = "json"
    else:
        if external_authorized is not True:
            raise GenerationError("AUTHORIZATION_REQUIRED")
        key = os.environ.get("MATHATLAS_API_KEY")
        if not key or not key.strip() or "\r" in key or "\n" in key:
            raise GenerationError("CREDENTIALS_MISSING_OR_INVALID")
        headers["Authorization"] = "Bearer " + key
        request.update(temperature=0, seed=seed, max_tokens=max_tokens, stream=False)
    invalid_body = False
    try:
        body = canonical(request)
    except (ValueError, TypeError, UnicodeError):
        invalid_body = True
    if invalid_body:
        raise GenerationError("CONFIGURATION_ERROR")
    request_sha256 = hashlib.sha256(body).hexdigest()
    call = post_json if transport is None else transport
    started = time.perf_counter()
    failure = None
    try:
        response = call(endpoint, body, headers, timeout)
        result = _unpack(response, lane)
    except ProtocolError:
        failure = GenerationError("PROTOCOL_ERROR")
    except urllib.error.HTTPError as exc:
        http_status = exc.code if type(exc.code) is int and 100 <= exc.code <= 599 else None
        failure = GenerationError("HTTP_ERROR", http_status=http_status)
    except TimeoutError:
        failure = GenerationError("TIMEOUT_ERROR", delivery_unknown=True)
    except Exception:
        failure = GenerationError("TRANSPORT_ERROR", delivery_unknown=True)
    wall_ms = (time.perf_counter() - started) * 1000
    if failure is not None:
        failure.wall_ms = wall_ms
        failure.request_sha256 = request_sha256
        # Raise outside the handler to avoid retaining sensitive exception context.
        raise failure from None
    result["wall_ms"] = wall_ms
    result["request_sha256"] = request_sha256
    return result
