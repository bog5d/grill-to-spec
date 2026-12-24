#!/usr/bin/env python3
"""Six-layer companion structural gate. Trust and semantic verification are external."""
import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def require_fields(row, keys):
    return isinstance(row, dict) and all(nonempty(row.get(k)) for k in keys)

def ids(xs):
    return isinstance(xs, list) and all(nonempty(x) for x in xs) and len(xs) == len(set(xs))

def index(rows, key, label, errors):
    out = {}
    if not isinstance(rows, list):
        errors.append(label + ": expected array")
        return out
    for r in rows:
        if not isinstance(r, dict) or not nonempty(r.get(key)) or r[key] in out:
            errors.append(label + ": invalid/duplicate " + key)
        else:
            out[r[key]] = r
    return out

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def timestamp(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).utcoffset() is not None
    except (ValueError, AttributeError, TypeError, OverflowError):
        return False

def validate(braw, bhash, c, oraw, ohash, phase):
    errors = []
    if digest(braw) != bhash or digest(oraw) != ohash:
        return ["trusted digest mismatch"]
    try:
        b, o = json.loads(braw), json.loads(oraw)
    except (ValueError, UnicodeError):
        return ["invalid trusted JSON"]
    if any(not isinstance(d, dict) or type(d.get("version")) is not int or d["version"] != 1 for d in (b,c,o)):
        return ["version=1 object required"]
    if not require_fields(b, ("task_id","source_ref","north_star","user_scenario","baseline_ref","authorization_ref","completion_ref")) or not ids(b.get("non_goals")) or not b["non_goals"]:
        errors.append("intent lock incomplete")
    if any(d.get("task_id") != b.get("task_id") or d.get("baseline_sha256") != bhash for d in (c,o)):
        errors.append("task/baseline binding mismatch")
    req = index(b.get("requirements"), "id", "requirements", errors)
    if not req:
        errors.append("no frozen requirements")
    for k,r in req.items():
        w = r.get("weight")
        if not require_fields(r, ("acceptance","negative_case","environment")) or type(w) not in (int,float) or not 0 <= w <= 100 or type(r.get("hard")) is not bool:
            errors.append(k + ": invalid frozen acceptance")
    prior = b.get("prior_coverage")
    if not ids(prior) or not set(prior).issubset(req):
        errors.append("invalid prior coverage")
        prior = []
    work = index(c.get("work"), "id", "work", errors)
    covered = set(prior)
    for k,r in work.items():
        linked = r.get("requirements")
        if not ids(linked) or not linked or not set(linked).issubset(req):
            errors.append(k + ": orphan/unknown requirement")
        else:
            covered.update(linked)
        if not require_fields(r, ("action","reuse_ref","stop_condition","forbidden")):
            errors.append(k + ": incomplete work contract")
    if covered != set(req):
        errors.append("missing requirement coverage")
    if not require_fields(o, ("sha","author","reviewer")) or not re.fullmatch("[0-9a-f]{40}", str(o.get("sha"))) or o.get("author") == o.get("reviewer"):
        errors.append("independent reviewer/current SHA required")
    ev = index(o.get("evidence"), "requirement_id", "evidence", errors)
    passed = set()
    for k,r in ev.items():
        if k not in req or r.get("subject_id") != b.get("task_id") or r.get("sha") != o.get("sha") or r.get("reviewer") != o.get("reviewer") or r.get("environment") != req.get(k,{}).get("environment"):
            errors.append(k + ": evidence binding mismatch")
            continue
        if r.get("result") not in ("PASS","FAIL","UNKNOWN"):
            errors.append(k + ": invalid evidence status")
        if r.get("result") == "PASS":
            if not require_fields(r, ("positive_ref","negative_ref")) or r.get("negative_result") != "REJECTED" or not timestamp(r.get("observed_at")):
                errors.append(k + ": incomplete real evidence")
            else:
                passed.add(k)
    if not set(prior).issubset(passed):
        errors.append("prior coverage lacks current independent evidence")
    dep = index(o.get("dependencies"), "id", "dependencies", errors)
    if b.get("task_id") not in dep:
        errors.append("dependency graph missing current task")
    graph = {}
    for k,r in dep.items():
        links = r.get("waits_for")
        if not require_fields(r, ("owner",)) or not ids(links) or not set(links).issubset(dep):
            errors.append(k + ": incomplete dependency graph")
            links = []
        graph[k] = links
    # Kahn topological check, including cross-task cycles.
    remaining = set(graph)
    while remaining:
        ready = {k for k in remaining if not (set(graph[k]) & remaining)}
        if not ready:
            errors.append("dependency cycle")
            break
        remaining -= ready
    rounds = o.get("rounds")
    stale = 0
    seen_round, seen_ref = set(), set()
    if not isinstance(rounds, list):
        errors.append("round history required")
        rounds = []
    for r in rounds:
        if not require_fields(r, ("id",)) or r["id"] in seen_round or r.get("kind") not in ("EFFECTIVE","WAIT","POLL") or not ids(r.get("new_evidence_refs")):
            errors.append("invalid/duplicate round")
            continue
        seen_round.add(r["id"])
        refs = set(r["new_evidence_refs"])
        if refs & seen_ref or (refs and r["kind"] != "EFFECTIVE"):
            errors.append("reused/non-effective progress evidence")
        seen_ref.update(refs)
        if r["kind"] == "EFFECTIVE":
            stale = 0 if refs else stale + 1
    disposition = c.get("disposition")
    if disposition not in ("CONTINUE","CORRECT","REVIEW","STOP_REPLAN","BLOCKED","COMPLETE"):
        errors.append("invalid disposition")
    if disposition == "BLOCKED" and (not nonempty(c.get("wait_ref")) or c.get("wait_ref") != o.get("verified_wait_ref")):
        errors.append("blocked requires independently verified recovery reference")
    if disposition == "CONTINUE" and c.get("next_work_id") not in work:
        errors.append("next work not authorized")
    if disposition in ("CORRECT","REVIEW","STOP_REPLAN") and not nonempty(c.get("correction_ref")):
        errors.append("correction requires bounded action reference")
    if disposition != "COMPLETE":
        allowed = {5:("STOP_REPLAN","BLOCKED"),3:("REVIEW","STOP_REPLAN","BLOCKED"),2:("CORRECT","REVIEW","STOP_REPLAN","BLOCKED")}
        for threshold, choices in allowed.items():
            if stale >= threshold:
                if disposition not in choices:
                    errors.append("stagnation requires bounded correction")
                break
    if phase == "dispatch":
        approved = o.get("dispatchable_work_ids")
        next_id = c.get("next_work_id")
        if not ids(approved) or not set(approved).issubset(work) or not nonempty(next_id) or next_id not in approved:
            errors.append("dispatch requires independently authorized next work")
        if disposition not in ("CONTINUE","CORRECT","REVIEW","STOP_REPLAN"):
            errors.append("blocked/completed task cannot dispatch")
        if disposition in ("CORRECT","REVIEW","STOP_REPLAN") and c.get("correction_ref") != o.get("approved_correction_ref"):
            errors.append("corrective dispatch requires independently approved bounded action")
    if phase == "complete" or disposition == "COMPLETE":
        if phase != "complete" or disposition != "COMPLETE" or passed != set(req) or o.get("delivery_status") != "PASS":
            errors.append("completion requires all real evidence and delivery gate")
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline",type=Path,required=True)
    p.add_argument("--baseline-sha256",required=True)
    p.add_argument("--candidate",type=Path,required=True)
    p.add_argument("--observations",type=Path,required=True)
    p.add_argument("--observations-sha256",required=True)
    p.add_argument("--phase",choices=("plan","dispatch","review","complete"),required=True)
    a=p.parse_args()
    try:
        errors=validate(a.baseline.read_bytes(),a.baseline_sha256,json.loads(a.candidate.read_text(encoding="utf-8")),a.observations.read_bytes(),a.observations_sha256,a.phase)
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as e:
        print("INVALID:",e)
        return 2
    if errors:
        print("FAIL:", "; ".join(errors))
        return 1
    print("PASS: structural six-layer check only; trusted source and independent semantic gates required")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
