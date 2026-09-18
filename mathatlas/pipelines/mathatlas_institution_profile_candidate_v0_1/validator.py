"""Primary validator for the declarative multi-institution profile candidate."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


MAX_BYTES = 65_536
MAX_DEPTH = 16
MAX_MEMBERS = 32
FORMAT = "mathatlas.institution-profile-candidate.v0_1"
PROTOCOL = "0.1"
ROOT_KEYS = frozenset(
    {
        "acceptance",
        "ancestor_bindings",
        "authority_effects",
        "data_policy",
        "declarative_extension_kind",
        "executable_plugin_allowed",
        "facts",
        "format",
        "institution_id",
        "ordered_domain_taxonomy_bindings",
        "profile_state",
        "protocol_version",
        "status",
        "submanifest_bindings",
    }
)
AUTHORITY_KEYS = frozenset(
    {
        "acl_authorized",
        "deployment_authorized",
        "experiment_authorized",
        "gpu_execution_authorized",
        "identity_activation_authorized",
        "model_execution_authorized",
        "network_authorized",
        "production_authorized",
        "secret_read_authorized",
        "storage_effect_authorized",
        "write_effect_authorized",
    }
)
FACT_KEYS = frozenset(
    {
        "backup_policy_id",
        "gpu_id",
        "host_id",
        "idp_id",
        "logging_policy_id",
        "model_id",
        "network_regime_id",
        "runtime_id",
        "storage_id",
    }
)
SUBMANIFEST_KEYS = frozenset(
    {
        "deployment_model_runtime_hardware",
        "experiment",
        "idp_acl",
        "network_storage_logging_backup",
        "roster_projection",
    }
)
INSTITUTION_RE = re.compile(r"ins_[0-9a-f]{32}\Z")
MANIFEST_RE = re.compile(r"man_[0-9a-f]{32}\Z")
BINDING_RE = re.compile(r"bnd_[0-9a-f]{32}\Z")
RESOURCE_RE = re.compile(r"res_[0-9a-f]{32}\Z")
DIGEST_RE = re.compile(r"[0-9a-f]{64}\Z")
ROLE_RE = re.compile(r"[a-z][a-z0-9_]{0,63}\Z")
LOCATOR_RE = re.compile(r"[A-Za-z0-9_./-]{1,180}\Z")
BIDI_CODEPOINTS = frozenset(
    list(range(0x202A, 0x202F))
    + list(range(0x2066, 0x206A))
    + [0x061C, 0x200E, 0x200F]
)


class ValidationError(ValueError):
    """A deterministic, non-authorizing profile validation failure."""


def _fail(path: str, message: str) -> None:
    raise ValidationError(f"{path}: {message}")


def _pairs_no_duplicates(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError(f"$: duplicate member {key!r}")
        result[key] = value
    return result


def _reject_constant(token: str) -> None:
    raise ValidationError(f"$: non-finite number {token!r}")


def canonical_bytes(value: object) -> bytes:
    return (
        json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        + "\n"
    ).encode("ascii")


def parse_canonical_bytes(raw: bytes) -> object:
    if type(raw) is not bytes:
        _fail("$", "input must be exact bytes")
    if not 0 < len(raw) <= MAX_BYTES:
        _fail("$", "byte length outside 1..65536")
    if raw.startswith(b"\xef\xbb\xbf"):
        _fail("$", "UTF-8 BOM is forbidden")
    try:
        text = raw.decode("utf-8", "strict")
    except UnicodeDecodeError as exc:
        raise ValidationError("$: invalid UTF-8") from exc
    try:
        value = json.loads(
            text,
            object_pairs_hook=_pairs_no_duplicates,
            parse_constant=_reject_constant,
        )
    except json.JSONDecodeError as exc:
        raise ValidationError("$: invalid JSON") from exc
    if raw != canonical_bytes(value):
        _fail("$", "non-canonical JSON bytes")
    return value


def _walk_limits(value: object, path: str, depth: int, seen: set[int]) -> None:
    if depth > MAX_DEPTH:
        _fail(path, "maximum depth exceeded")
    if type(value) is str:
        if any(ord(character) in BIDI_CODEPOINTS for character in value):
            _fail(path, "Unicode bidi control forbidden")
        return
    if type(value) in (dict, list):
        identity = id(value)
        if identity in seen:
            _fail(path, "cycle or container alias forbidden")
        seen.add(identity)
        if len(value) > MAX_MEMBERS:
            _fail(path, "collection bound exceeded")
        if type(value) is dict:
            for key, child in value.items():
                if type(key) is not str:
                    _fail(path, "object member name must be exact string")
                _walk_limits(key, f"{path}.<member>", depth + 1, seen)
                _walk_limits(child, f"{path}.{key}", depth + 1, seen)
        else:
            for index, child in enumerate(value):
                _walk_limits(child, f"{path}[{index}]", depth + 1, seen)
        return
    if value is None or type(value) in (bool, int):
        return
    _fail(path, "unsupported or inexact JSON type")


def _object(value: object, keys: frozenset[str], path: str) -> dict[str, object]:
    if type(value) is not dict:
        _fail(path, "must be exact object")
    actual = frozenset(value)
    if actual != keys:
        missing = sorted(keys - actual)
        extra = sorted(actual - keys)
        _fail(path, f"closed members mismatch missing={missing} extra={extra}")
    return value


def _array(value: object, maximum: int, path: str) -> list[object]:
    if type(value) is not list:
        _fail(path, "must be exact array")
    if len(value) > maximum:
        _fail(path, "array bound exceeded")
    return value


def _exact(value: object, expected: object, path: str) -> None:
    if type(value) is not type(expected) or value != expected:
        _fail(path, f"must be exact {expected!r}")


def _match(value: object, pattern: re.Pattern[str], path: str) -> str:
    if type(value) is not str or pattern.fullmatch(value) is None:
        _fail(path, "invalid opaque identifier or digest")
    return value


def _validate_locator(value: object, path: str) -> None:
    if type(value) is not str or LOCATOR_RE.fullmatch(value) is None:
        _fail(path, "invalid declarative artifact locator")
    if value.startswith("/") or "//" in value or any(
        part in ("", ".", "..") for part in value.split("/")
    ):
        _fail(path, "locator must be normalized project-relative data")


def _validate_ancestors(value: object) -> None:
    items = _array(value, 16, "$.ancestor_bindings")
    identities: set[tuple[str, str]] = set()
    for index, item in enumerate(items):
        path = f"$.ancestor_bindings[{index}]"
        obj = _object(
            item,
            frozenset({"artifact_locator", "bytes", "digest_sha256", "role"}),
            path,
        )
        _validate_locator(obj["artifact_locator"], f"{path}.artifact_locator")
        if type(obj["bytes"]) is not int or not 1 <= obj["bytes"] <= 10_000_000:
            _fail(f"{path}.bytes", "must be exact bounded positive integer")
        digest = _match(obj["digest_sha256"], DIGEST_RE, f"{path}.digest_sha256")
        role = _match(obj["role"], ROLE_RE, f"{path}.role")
        identity = (role, digest)
        if identity in identities:
            _fail(path, "duplicate ancestor role/digest")
        identities.add(identity)


def _validate_ordered_bindings(value: object, state: str) -> None:
    items = _array(value, 32, "$.ordered_domain_taxonomy_bindings")
    if state == "COMPLETE_SYNTHETIC_FIXTURE" and not items:
        _fail("$.ordered_domain_taxonomy_bindings", "complete fixture must be non-empty")
    known: set[str] = set()
    manifests: set[str] = set()
    edges: dict[str, tuple[str, ...]] = {}
    for index, item in enumerate(items):
        path = f"$.ordered_domain_taxonomy_bindings[{index}]"
        obj = _object(
            item,
            frozenset(
                {
                    "acceptance_state",
                    "binding_id",
                    "depends_on_binding_ids",
                    "digest_sha256",
                    "kind",
                    "manifest_id",
                    "ordinal",
                }
            ),
            path,
        )
        if type(obj["ordinal"]) is not int or obj["ordinal"] != index:
            _fail(f"{path}.ordinal", "must equal source-order index")
        binding_id = _match(obj["binding_id"], BINDING_RE, f"{path}.binding_id")
        manifest_id = _match(obj["manifest_id"], MANIFEST_RE, f"{path}.manifest_id")
        _match(obj["digest_sha256"], DIGEST_RE, f"{path}.digest_sha256")
        if binding_id in known or manifest_id in manifests:
            _fail(path, "binding and manifest IDs must be unique")
        expected_acceptance = (
            "PUBLIC_ANCESTOR_NOT_INSTITUTION_ACCEPTED"
            if state == "ZERO_STATE"
            else "FIXTURE_COMPLETE_NON_AUTHORIZING"
        )
        _exact(obj["acceptance_state"], expected_acceptance, f"{path}.acceptance_state")
        if obj["kind"] not in (
            "DOMAIN_MANIFEST",
            "TAXONOMY_MANIFEST",
            "DOMAIN_TAXONOMY_SET",
        ) or type(obj["kind"]) is not str:
            _fail(f"{path}.kind", "invalid dynamic binding kind")
        dependencies = _array(obj["depends_on_binding_ids"], 16, f"{path}.depends_on_binding_ids")
        checked: list[str] = []
        for dep_index, dependency in enumerate(dependencies):
            dependency = _match(
                dependency,
                BINDING_RE,
                f"{path}.depends_on_binding_ids[{dep_index}]",
            )
            if dependency in checked:
                _fail(path, "duplicate dependency")
            if dependency not in known:
                _fail(path, "dependency must refer to an earlier binding")
            checked.append(dependency)
        edges[binding_id] = tuple(checked)
        known.add(binding_id)
        manifests.add(manifest_id)
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            _fail("$.ordered_domain_taxonomy_bindings", "dependency cycle")
        if node in visited:
            return
        visiting.add(node)
        for dependency in edges[node]:
            visit(dependency)
        visiting.remove(node)
        visited.add(node)

    for node in edges:
        visit(node)


def _validate_submanifests(value: object, state: str) -> None:
    obj = _object(value, SUBMANIFEST_KEYS, "$.submanifest_bindings")
    zero_expected = {
        "acceptance_state": "UNBOUND_UNKNOWN",
        "digest_sha256": None,
        "manifest_id": None,
        "present": False,
    }
    for name in sorted(SUBMANIFEST_KEYS):
        path = f"$.submanifest_bindings.{name}"
        binding = _object(
            obj[name],
            frozenset({"acceptance_state", "digest_sha256", "manifest_id", "present"}),
            path,
        )
        if state == "ZERO_STATE":
            if binding != zero_expected:
                _fail(path, "zero state requires exact unbound submanifest")
        else:
            _exact(
                binding["acceptance_state"],
                "FIXTURE_COMPLETE_NON_AUTHORIZING",
                f"{path}.acceptance_state",
            )
            _match(binding["digest_sha256"], DIGEST_RE, f"{path}.digest_sha256")
            _match(binding["manifest_id"], MANIFEST_RE, f"{path}.manifest_id")
            _exact(binding["present"], True, f"{path}.present")


def validate_profile(value: object) -> None:
    _walk_limits(value, "$", 0, set())
    root = _object(value, ROOT_KEYS, "$")
    _exact(root["format"], FORMAT, "$.format")
    _exact(root["protocol_version"], PROTOCOL, "$.protocol_version")
    _exact(
        root["declarative_extension_kind"],
        "CLOSED_DIGEST_BOUND_MANIFESTS_ONLY",
        "$.declarative_extension_kind",
    )
    _exact(root["executable_plugin_allowed"], False, "$.executable_plugin_allowed")
    _match(root["institution_id"], INSTITUTION_RE, "$.institution_id")
    state = root["profile_state"]
    if type(state) is not str or state not in ("ZERO_STATE", "COMPLETE_SYNTHETIC_FIXTURE"):
        _fail("$.profile_state", "invalid state")
    acceptance = _object(root["acceptance"], frozenset({"accepted", "state"}), "$.acceptance")
    _exact(acceptance["accepted"], False, "$.acceptance.accepted")
    expected_acceptance = (
        "ZERO_STATE_NOT_ACCEPTED"
        if state == "ZERO_STATE"
        else "FIXTURE_COMPLETE_NOT_INSTITUTION_ACCEPTED"
    )
    _exact(acceptance["state"], expected_acceptance, "$.acceptance.state")
    expected_status = (
        "UNBOUND_ZERO_STATE_NON_AUTHORIZING"
        if state == "ZERO_STATE"
        else "COMPLETE_SYNTHETIC_FIXTURE_NON_AUTHORIZING"
    )
    _exact(root["status"], expected_status, "$.status")
    authority = _object(root["authority_effects"], AUTHORITY_KEYS, "$.authority_effects")
    for name, flag in authority.items():
        _exact(flag, False, f"$.authority_effects.{name}")
    policy = _object(
        root["data_policy"],
        frozenset({"contains_private_data", "contains_real_person_data", "synthetic_only"}),
        "$.data_policy",
    )
    _exact(policy["contains_private_data"], False, "$.data_policy.contains_private_data")
    _exact(policy["contains_real_person_data"], False, "$.data_policy.contains_real_person_data")
    _exact(policy["synthetic_only"], state == "COMPLETE_SYNTHETIC_FIXTURE", "$.data_policy.synthetic_only")
    facts = _object(root["facts"], FACT_KEYS, "$.facts")
    for name, fact in facts.items():
        if state == "ZERO_STATE":
            _exact(fact, None, f"$.facts.{name}")
        else:
            _match(fact, RESOURCE_RE, f"$.facts.{name}")
    _validate_ancestors(root["ancestor_bindings"])
    _validate_ordered_bindings(root["ordered_domain_taxonomy_bindings"], state)
    _validate_submanifests(root["submanifest_bindings"], state)


def validate_bytes(raw: bytes) -> None:
    validate_profile(parse_canonical_bytes(raw))


def _runtime_error() -> str | None:
    if sys.implementation.name != "cpython" or sys.version_info[:3] != (3, 12, 13):
        return "exact CPython 3.12.13 required"
    if not sys.flags.isolated or not sys.flags.dont_write_bytecode or not sys.flags.safe_path:
        return "CPython must run with -I -B and safe_path"
    return None


def main() -> int:
    if len(sys.argv) != 1:
        print("PROFILE_VALIDATION_FAIL fixed no-argument CLI", file=sys.stderr)
        return 2
    runtime_error = _runtime_error()
    if runtime_error is not None:
        print(f"PROFILE_VALIDATION_FAIL {runtime_error}", file=sys.stderr)
        return 2
    project_root = Path(__file__).resolve().parents[2]
    fixed_profiles = (
        project_root / "institutions" / "nuu" / "profile_v0_1.empty.json",
        project_root / "institutions" / "synthetic_university" / "profile_v0_1.fixture.json",
    )
    try:
        for profile in fixed_profiles:
            validate_bytes(profile.read_bytes())
    except (OSError, ValidationError) as exc:
        print(f"PROFILE_VALIDATION_FAIL {exc}", file=sys.stderr)
        return 1
    print("PROFILE_VALIDATION_PASS count=2 authority=false")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
