#!/usr/bin/env python3
"""Companion structural gate; trusted baseline digest comes from outside the candidate.
References and claimed execution must be verified independently, not by this checker.
"""
import argparse
import hashlib
import json
from pathlib import Path

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def strings(value):
    return (isinstance(value, list) and bool(value)
            and all(nonempty(x) for x in value) and len(set(value)) == len(value))

def index(doc, label, errors):
    if not isinstance(doc, dict) or type(doc.get("version")) is not int or doc["version"] != 1:
        errors.append(label + ": version=1 object required")
        return {}
    rows = doc.get("invariants")
    if not isinstance(rows, list) or not rows:
        errors.append(label + ": nonempty invariants required")
        return {}
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not nonempty(row.get("id")):
            errors.append(label + ": invalid invariant id")
            continue
        key = row["id"]
        if key in result:
            errors.append(label + ": duplicate invariant " + key)
        result[key] = row
    return result

def validate(baseline_bytes, candidate, trusted_sha256):
    errors = []
    actual = hashlib.sha256(baseline_bytes).hexdigest()
    if actual != trusted_sha256:
        errors.append("trusted baseline digest mismatch")
    try:
        baseline = json.loads(baseline_bytes)
    except (ValueError, UnicodeError):
        return errors + ["invalid baseline JSON"]
    original = index(baseline, "baseline", errors)
    proposed = index(candidate, "candidate", errors)
    if not isinstance(candidate, dict) or candidate.get("baseline_sha256") != actual:
        errors.append("candidate baseline digest mismatch")
    if set(original) != set(proposed):
        errors.append("invariant ID coverage mismatch")
    for key, prior in original.items():
        if not all(nonempty(prior.get(k)) for k in (
            "source_ref", "asset_id", "asset_version", "positive_case", "negative_case"
        )) or not strings(prior.get("required_capabilities")):
            errors.append(key + ": invalid frozen invariant")
            continue
        row = proposed.get(key, {})
        if any(row.get(k) != prior[k] for k in ("asset_id", "asset_version")):
            errors.append(key + ": designated asset/version mismatch")
        verified = row.get("verified_capabilities")
        if not strings(verified) or not set(prior["required_capabilities"]).issubset(verified):
            errors.append(key + ": required capability coverage missing")
        if not all(nonempty(row.get(k)) for k in (
            "execution_path_ref", "positive_evidence_ref", "negative_evidence_ref", "reviewer_ref"
        )):
            errors.append(key + ": missing evidence/reviewer reference")
        if row.get("negative_result") != "REJECTED":
            errors.append(key + ": bypass/negative case not rejected")
        if row.get("review_result") != "PASS" or row.get("status") != "PASS":
            errors.append(key + ": independent gate not PASS")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--baseline-sha256", required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    args = parser.parse_args()
    try:
        errors = validate(args.baseline.read_bytes(),
                          json.loads(args.candidate.read_text(encoding="utf-8")),
                          args.baseline_sha256)
    except (OSError, ValueError) as exc:
        print("INVALID:", exc)
        return 2
    if errors:
        print("FAIL:", "; ".join(errors))
        return 1
    print("PASS: invariant manifest structure only; independent real execution review required")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
