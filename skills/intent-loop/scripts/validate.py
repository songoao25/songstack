#!/usr/bin/env python3
"""IntentLoop validators: zero-dependency structural + invariant checks.

Usage:
  validate.py <artifact-type> <file.json>   # e.g. intent-specification intent.json
  validate.py --self-test                   # built-in positive/negative cases
Exit 0 = valid, 1 = invalid (reasons on stdout), 2 = usage/IO error.
"""
import json, os, sys

SCHEMA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schemas")
TYPES = ["intent-specification","grill-report","clarification-question","validated-intent",
 "execution-plan","task-graph","agent-assignment","task-result","audit-report",
 "final-delivery","capability-declaration"]
CAPABILITIES = ["user_interaction","parallel_execution","subagent_delegation","shared_state",
 "persistent_state","hooks","structured_output","independent_audit","human_approval"]

def load_schema(t):
    with open(os.path.join(SCHEMA_DIR, t + ".schema.json")) as f: return json.load(f)

def check_required(schema, doc, errs):
    for k in schema.get("required", []):
        if k not in doc or doc[k] is None or doc[k] == "":
            errs.append(f"missing/empty required field: {k}")

def check_enums(schema, doc, errs, path=""):
    # walk schema properties; validate enum + primitive type where declared
    props = schema.get("properties", {})
    if not isinstance(doc, dict): return
    for k, sub in props.items():
        if k not in doc: continue
        v = doc[k]
        if "enum" in sub and v not in sub["enum"]:
            errs.append(f"{path}{k}: {v!r} not in {sub['enum']}")
        t = sub.get("type")
        ok = {"string": str, "array": list, "object": dict,
              "boolean": bool, "number": (int, float), "integer": int}.get(t)
        if ok and not isinstance(v, ok) or (t == "integer" and isinstance(v, bool)):
            errs.append(f"{path}{k}: expected {t}, got {type(v).__name__}")
        if t == "object": check_enums(sub, v, errs, path + k + ".")
        if t == "array" and isinstance(v, list) and "items" in sub:
            for i, item in enumerate(v):
                if isinstance(item, dict): check_enums(sub["items"], item, errs, f"{path}{k}[{i}].")

def claims_origin(claims, allowed, label, errs):
    for i, c in enumerate(claims or []):
        if isinstance(c, dict) and c.get("origin") and c["origin"] not in allowed:
            errs.append(f"{label}[{i}].origin={c['origin']!r} mixes explicit/inferred (allowed {allowed})")

def invariants(t, doc, errs):
    if t == "intent-specification":
        claims_origin(doc.get("explicit_constraints"), ["explicit", "documented"], "explicit_constraints", errs)
        claims_origin(doc.get("inferred_constraints"), ["inferred", "assumption", "external"], "inferred_constraints", errs)
    if t == "task-graph":
        nodes = doc.get("nodes", []); ids = [n.get("node_id") or n.get("id") for n in nodes if isinstance(n, dict)]
        if len(ids) != len(set(ids)): errs.append("task-graph: duplicate node ids")
        graph = {i: [] for i in ids}
        for e in doc.get("edges", []):
            a, b = e.get("from") or e.get("source"), e.get("to") or e.get("target")
            if a not in graph or b not in graph: errs.append(f"task-graph: edge {a}->{b} references unknown node")
            else: graph[a].append(b)
        # cycle check (DFS)
        state = {}
        def dfs(n):
            state[n] = 1
            for m in graph.get(n, []):
                if state.get(m) == 1: return True
                if state.get(m, 0) == 0 and dfs(m): return True
            state[n] = 2; return False
        if any(state.get(i, 0) == 0 and dfs(i) for i in ids): errs.append("task-graph: cycle detected (must be a DAG)")
    if t == "audit-report":
        if doc.get("independence_level") == "L0": errs.append("audit: L0 self-check is not an audit")
        if doc.get("verdict") == "PASS" and any(
            isinstance(c, dict) and c.get("verdict") == "not_met" for c in doc.get("criteria_verdicts", [])):
            errs.append("audit: PASS with not_met criterion")
    if t == "capability-declaration":
        caps = doc.get("capabilities", {})
        if isinstance(caps, dict):
            for c in CAPABILITIES:
                if c not in caps: errs.append(f"capability-declaration: undeclared capability {c} (undeclared = absent, must say so)")
    if t == "clarification-question":
        p = doc.get("priority_score")
        if isinstance(p, (int, float)) and not 0 <= p <= 100: errs.append("question: priority_score out of 0-100")
    if t == "task-result" and doc.get("status") == "completed" and not doc.get("evidence"):
        errs.append("task-result: completed without evidence")

def validate(t, doc):
    if t not in TYPES: return [f"unknown artifact type {t!r}; known: {TYPES}"]
    if not isinstance(doc, dict): return ["document is not a JSON object"]
    errs = []
    schema = load_schema(t)
    check_required(schema, doc, errs); check_enums(schema, doc, errs); invariants(t, doc, errs)
    return errs

SELF_TEST = [
 ("intent-specification", {"schema_version":"0.1","document_type":"intent-specification","id":"i1","run_id":"r1","intent_id":"i1","revision":1,"created_at":"2026-12-21T00:00:00Z","actor":"agent","provenance":"test","raw_request_ref":"raw","restated_goal":"g","problem_to_solve":"p","desired_outcomes":["o"],"explicit_constraints":[{"claim":"c","origin":"explicit"}],"inferred_constraints":[{"claim":"c2","origin":"inferred"}],"unknowns":[],"risk_tier":"L1"}, True),
 ("intent-specification", {"restated_goal":"g","explicit_constraints":[{"claim":"c","origin":"inferred"}]}, False),
 ("task-graph", {"nodes":[{"node_id":"a"},{"node_id":"b"}],"edges":[{"from":"a","to":"b"}]}, True),
 ("task-graph", {"nodes":[{"node_id":"a"},{"node_id":"b"}],"edges":[{"from":"a","to":"b"},{"from":"b","to":"a"}]}, False),
 ("audit-report", {"audit_id":"a1","auditor_actor_id":"x","independence_level":"L2","scope":{},"criteria_verdicts":[{"criterion":"c","verdict":"met"}],"findings":[],"verdict":"PASS","residual_risks":[]}, True),
 ("audit-report", {"audit_id":"a1","auditor_actor_id":"x","independence_level":"L2","scope":{},"criteria_verdicts":[{"criterion":"c","verdict":"not_met"}],"findings":[],"verdict":"PASS","residual_risks":[]}, False),
 ("capability-declaration", {"schema_version":"0.1","platform_id":"generic","adapter_version":"0.1","declared_at":"2026-12-21T00:00:00Z","capabilities":{c:"absent" for c in CAPABILITIES}}, True),
 ("capability-declaration", {"schema_version":"0.1","platform_id":"generic","adapter_version":"0.1","declared_at":"2026-12-21T00:00:00Z","capabilities":{}}, False),
]

def main(argv):
    if argv == ["--self-test"]:
        failed = 0
        for t, doc, want_valid in SELF_TEST:
            errs = validate(t, doc); ok = (not errs) == want_valid
            print(("PASS" if ok else "FAIL"), t, "valid" if want_valid else "invalid", errs or "")
            failed += not ok
        print(f"self-test: {len(SELF_TEST)-failed}/{len(SELF_TEST)} passed")
        return 1 if failed else 0
    if len(argv) != 2:
        print(__doc__); return 2
    try:
        with open(argv[1]) as f: doc = json.load(f)
    except Exception as e:
        print(f"error: {e}"); return 2
    errs = validate(argv[0], doc)
    if errs:
        print("INVALID"); [print(" -", e) for e in errs]; return 1
    print("VALID", argv[0]); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
