#!/usr/bin/env python3
"""Property tests: every fixed validator bug becomes a regression case."""
import importlib.util, os, random, sys
spec = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(__file__), "..", "scripts", "validate.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
# bug 2026-12-21: empty list required field (findings=[]) was judged missing
assert v.validate("audit-report", {"audit_id":"a","auditor_actor_id":"x","independence_level":"L2","scope":{},"criteria_verdicts":[],"findings":[],"verdict":"PASS","residual_risks":[]}) == []
# property: random DAGs valid, adding a back-edge invalid
for seed in range(50):
    rng = random.Random(seed); n = rng.randint(2, 8)
    nodes = [{"node_id": str(i)} for i in range(n)]
    edges = [{"from": str(i), "to": str(j)} for i in range(n) for j in range(i+1, n) if rng.random() < .4]
    assert v.validate("task-graph", {"nodes": nodes, "edges": edges}) == [], seed
    if edges:
        bad = edges + [{"from": edges[0]["to"], "to": edges[0]["from"]}]
        assert v.validate("task-graph", {"nodes": nodes, "edges": bad}), seed
print("property tests passed")
