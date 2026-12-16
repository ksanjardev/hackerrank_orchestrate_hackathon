"""Orchestrates one request: retrieve -> measure -> interpret -> allocate -> explain."""
import json
import time

from . import config, data, metrics, policy as policy_mod, rationale, report, solver

COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
           "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


class Trace:
    def __init__(self, case_id):
        self.case_id, self.steps, self.start = case_id, [], time.time()

    def log(self, step, **payload):
        self.steps.append({"t": round(time.time() - self.start, 3), "step": step, **payload})

    def save(self):
        config.TRACES.mkdir(parents=True, exist_ok=True)
        (config.TRACES / f"{self.case_id}.json").write_text(
            json.dumps({"case_id": self.case_id, "steps": self.steps}, indent=1, ensure_ascii=False, default=str),
            encoding="utf-8")


def run_case(req, llm):
    trace = Trace(req["case_id"])
    trace.log("request", request=req)
    brief = data.get_brief(req["campaign_id"])
    trace.log("tool:get_brief", file=brief["file"])
    cands = metrics.candidates(req)
    trace.log("tool:query_performance", scopes=[s["scope_id"] for s in data.get_scopes(req["case_id"])],
              candidates=[{k: c[k] for k in ("ad_id", "scope_id", "deliveries", "spend", "outcomes", "rate",
                                             "meets_limit")}
                          | {"sources": [r["id"] for r in c["refs"]]} for c in cands])
    ab = data.get_ab_tests([d for c in cands for d in c["deliveries"]], req["as_of"])
    trace.log("tool:get_ab_tests", comparisons=sorted(ab))
    policy, inspected = policy_mod.interpret(llm, req, cands, brief, ab, trace)
    metrics.apply_terms(req, cands, policy)
    allocations, unallocated, detail = solver.solve(req, cands, policy)
    trace.log("solve", allocations=allocations, unallocated=unallocated, **detail)
    comparisons = report.analyzed_comparisons(req, ab, policy)
    test = report.proposed_test(req, policy, unallocated)
    if test:
        comparisons.append(test)
    recs = report.creative_recommendations(req, policy)
    refs = report.evidence_refs(req, cands, ab, inspected, policy, recs)
    text = rationale.write(llm, req, allocations, unallocated, cands, detail, comparisons, policy, trace)
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    row = {"case_id": req["case_id"], "allocations_json": dump(allocations),
           "unallocated_budget_usd": unallocated,
           "decision_metrics_json": dump(report.decision_metrics(req, cands)
                                              + report.projections(req, cands, detail)),
           "creative_recommendations_json": dump(recs), "comparisons_json": dump(comparisons),
           "evidence_refs_json": dump(refs), "rationale": " ".join(text.split())}
    trace.log("output", row=row)
    trace.save()
    return row
