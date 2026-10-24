#!/usr/bin/env python3
"""Read-only completeness/revision gate; eligibility is not mathematical acceptance."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

PROFILES = {
    "base": {"statement_fidelity", "decisive_implication", "boundary_control",
             "dependency_scope", "original_target_residual", "contradiction_scan"},
    "optimization": {"global_bound", "attainment", "zeros_ties_endpoints"},
    "classification": {"complete_fibre", "quotient_equality"},
    "asymptotic": {"tail_quantifiers", "uniform_remainder", "limit_order"},
    "records": {"full_label_task", "reference_orthogonality", "decoding_error"},
    "quantitative": {"norm_conversion", "constants_rederived", "nonzero_control"},
    "dynamics": {"compression_invariance", "generator_validity", "time_regime"},
    "reduction": {"domain_realizability", "objective_both_directions", "encoding"},
    "genericity": {"ambient_coverage", "exceptional_set_scope", "off_slice_control"},
    "dichotomy": {"predicate_coverage", "exclusivity_scope", "information_boundary"},
    "exact": {"deciding_steps_certified", "coverage_certificate", "rejecting_control"},
}
STATEMENT_FIELDS = {"original_obligation", "objects", "domain", "hypotheses",
                    "quantifiers", "quotient", "conclusion", "physical_inputs"}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def validate(packet: dict) -> dict:
    errors: list[str] = []

    def need(condition, message):
        if not condition:
            errors.append(message)

    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())

    def mapping(value):
        return value if isinstance(value, dict) else {}

    def sequence(value):
        return value if isinstance(value, list) else []

    need(isinstance(packet, dict), "packet must be an object")
    packet = mapping(packet)
    need(packet.get("schema") == "arl-claim-acceptance-v1", "unsupported schema")
    for key in ("claim_id", "producer", "reviewer"):
        need(nonempty(packet.get(key)), f"missing {key}")
    need(packet.get("producer") != packet.get("reviewer"), "producer and reviewer must differ")
    statement = mapping(packet.get("statement"))
    for key in sorted(STATEMENT_FIELDS):
        need(nonempty(statement.get(key)), f"statement.{key} is required")
    fingerprint = hashlib.sha256(json.dumps(statement, sort_keys=True, ensure_ascii=False,
                                            separators=(",", ":")).encode("utf-8")).hexdigest()
    profiles = packet.get("profiles")
    need(isinstance(profiles, list) and all(isinstance(p, str) for p in profiles),
         "profiles must be a list of strings")
    selected = set(p for p in sequence(profiles) if isinstance(p, str)) | {"base"}
    need(not selected.difference(PROFILES), f"unknown profiles: {sorted(selected.difference(PROFILES))}")
    if "classification" in selected:
        selected.add("optimization")
    required = set().union(*(PROFILES[p] for p in selected if p in PROFILES))

    pins = mapping(packet.get("pins"))
    need(bool(pins), "pins must contain consumed artifacts")
    for name, pin_value in pins.items():
        pin = mapping(pin_value)
        path_text, sha = pin.get("path"), pin.get("sha256")
        need(nonempty(path_text), f"pin {name}: missing path")
        need(isinstance(sha, str) and bool(re.fullmatch(r"[0-9a-f]{64}", sha)),
             f"pin {name}: invalid sha256")
        if nonempty(path_text):
            path = Path(path_text)
            need(path.is_absolute(), f"pin {name}: path must be absolute")
            try:
                need(path.is_file() and digest(path) == sha, f"pin {name}: absent or changed bytes")
            except OSError as exc:
                errors.append(f"pin {name}: {exc}")
    final = packet.get("final_sources")
    need(isinstance(final, list) and bool(final) and all(isinstance(x, str) for x in final),
         "final_sources must be a nonempty list of pin IDs")
    final = [x for x in sequence(final) if isinstance(x, str)]
    need(len(final) == len(set(final)), "duplicate final source ID")
    need(all(x in pins for x in final), "unknown final source ID")
    review_pin = packet.get("review_pin")
    need(isinstance(review_pin, str) and review_pin in pins and review_pin not in final,
         "review_pin must name a distinct pinned review artifact")
    if isinstance(review_pin, str) and review_pin in pins:
        review_artifact = mapping(pins[review_pin])
        for name in final:
            source = mapping(pins.get(name))
            if isinstance(review_artifact.get("path"), str) and isinstance(source.get("path"), str):
                need(Path(review_artifact["path"]).resolve() != Path(source["path"]).resolve(),
                     "review artifact aliases a final source path")
            need(review_artifact.get("sha256") != source.get("sha256"),
                 "review artifact duplicates final source bytes")

    review = mapping(packet.get("review"))
    need(review.get("result") == "ACCEPT_SCOPED", "review has not accepted the written scope")
    need(review.get("reviewed_statement_sha256") == fingerprint,
         "review does not bind the final structured statement fingerprint")
    need(isinstance(review.get("entry_id"), str) and
         bool(re.fullmatch(r"[0-9a-f]{24}", review["entry_id"])), "invalid review entry_id")
    need(isinstance(review.get("entry_sha256"), str) and
         bool(re.fullmatch(r"[0-9a-f]{64}", review["entry_sha256"])), "invalid review entry_sha256")
    expected = {x: mapping(pins[x]).get("sha256") for x in final if x in pins}
    need(review.get("reviewed_sources") == expected, "review does not bind exactly the final source revisions")
    findings = review.get("findings")
    need(isinstance(findings, list), "review.findings must be an explicit list")
    for index, value in enumerate(sequence(findings)):
        finding = mapping(value)
        need(finding.get("severity") in {"MAJOR", "MINOR", "NOTE"}, f"finding {index}: invalid severity")
        need(isinstance(finding.get("resolved"), bool) and
             isinstance(finding.get("correctness_or_scope"), bool), f"finding {index}: missing boolean disposition")
        need(nonempty(finding.get("reason")), f"finding {index}: missing reason")
        blocker = finding.get("severity") == "MAJOR" or finding.get("correctness_or_scope") is True
        need(not blocker or finding.get("resolved") is True, f"finding {index}: unresolved acceptance blocker")
    checks = mapping(review.get("checks"))
    need(required.issubset(checks), f"missing required checks: {sorted(required.difference(checks))}")
    for key in sorted(required.intersection(checks)):
        check = mapping(checks[key])
        need(check.get("result") in {"PASS", "NOT_APPLICABLE"}, f"check {key}: undecided")
        need(nonempty(check.get("argument_locator")), f"check {key}: missing derivation/control locator")
        evidence = check.get("evidence")
        need(isinstance(evidence, list) and bool(evidence) and
             all(isinstance(x, str) and x in pins for x in sequence(evidence)),
             f"check {key}: missing/unknown evidence pins")
        if check.get("result") == "NOT_APPLICABLE":
            need(nonempty(check.get("reason")), f"check {key}: inapplicability needs a reason")
    deps = packet.get("dependencies")
    need(isinstance(deps, list), "dependencies must be explicit")
    for index, value in enumerate(sequence(deps)):
        dep = mapping(value)
        need(nonempty(dep.get("claim_id")) and nonempty(dep.get("scope")), f"dependency {index}: missing identity/scope")
        need(dep.get("claim_id") != packet.get("claim_id"), f"dependency {index}: direct self-dependency")
        need(dep.get("status") == "ACCEPTED_SCOPED", f"dependency {index}: not accepted at the consumed scope")
        need(isinstance(dep.get("pin"), str) and dep.get("pin") in pins, f"dependency {index}: unknown pin")
        need(dep.get("pin") in final, f"dependency {index}: source omitted from final review bindings")
    impact = mapping(packet.get("impact"))
    need(impact.get("reconciled") is True, "affected consumers not reconciled")
    need(isinstance(impact.get("consumers"), list) and
         all(nonempty(x) for x in sequence(impact.get("consumers"))), "impact.consumers must be explicit")
    need(nonempty(impact.get("residual")), "missing original-target residual/closure")
    return {"schema": "arl-claim-eligibility-v1", "claim_id": packet.get("claim_id"),
            "status": "BLOCKED" if errors else "ELIGIBLE_FOR_INTEGRATION",
            "mathematical_acceptance": "NOT_DECIDED", "statement_sha256": fingerprint,
            "profiles": sorted(selected), "required_checks": sorted(required), "errors": errors}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = validate(json.loads(args.packet.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError, TypeError) as exc:
        result = {"status": "BLOCKED", "mathematical_acceptance": "NOT_DECIDED", "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if result["status"] == "ELIGIBLE_FOR_INTEGRATION" else 2


if __name__ == "__main__":
    sys.exit(main())
