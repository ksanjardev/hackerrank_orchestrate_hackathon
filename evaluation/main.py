"""Evaluate the whole agent from its traces and output.  python code/evaluation/main.py

Three layers per case: evidence (what was retrieved), reasoning (metrics recomputed independently with
plain SQL), decision (eligibility, caps, budget, secondary limit). An optional LLM judge (--judge)
reviews whether the text claims follow from the evidence. Sample requests are compared to the worked plans.
"""
import argparse
import csv
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import config, data  # noqa: E402
from agent.llm import LLM  # noqa: E402

csv.field_size_limit(10 ** 8)
JSON_COLUMNS = ["allocations_json", "decision_metrics_json", "creative_recommendations_json",
                "comparisons_json", "evidence_refs_json"]


def connect():
    """Separate SQL path so the check does not reuse the agent's retrieval code."""
    con = sqlite3.connect(":memory:", uri=True)
    for name in data.DATABASES:
        uri = (config.DATASET / f"{name}.sqlite").resolve().as_uri() + "?mode=ro"
        con.execute(f"ATTACH DATABASE ? AS db_{name}", (uri,))
    return con


def check_evidence(con, req, row, trace):
    errors = []
    steps = {s["step"]: s for s in trace.get("steps", [])}
    if not steps.get("tool:get_brief", {}).get("file"):
        errors.append("campaign brief was not retrieved")
    if "tool:query_performance" not in steps:
        errors.append("performance was not queried")
    as_of = req["as_of"]
    dated = {"outcome-report": ("outcome_reports", "report_id", "reported_on"),
             "secondary-report": ("secondary_reports", "report_id", "reported_on"),
             "delivery": ("delivery_report", "delivery_id", "delivery_date"),
             "video-segment": ("video_segment_metrics", "segment_report_id", "reported_on"),
             "ab-test": ("ab_tests", "comparison_id", "reported_on"),
             "ad-limit": ("ad_limits", "limit_id", "reported_on")}
    for ref in json.loads(row["evidence_refs_json"]):
        sid = ref["source_id"]
        prefix = sid.rsplit("_", 1)[0]
        if prefix in dated:
            table, key, col = dated[prefix]
            found = con.execute(f"SELECT max({col}) FROM {table} WHERE {key}=?", (sid,)).fetchone()[0]
            if found is None:
                errors.append(f"cited source {sid} does not exist")
            elif found > as_of:
                errors.append(f"cited source {sid} is after the cutoff")
    return errors


def check_reasoning(con, req, row):
    errors = []
    for m in json.loads(row["decision_metrics_json"]):
        ad, scope = m["ad_variant_id"], m["scope"]["scope_id"]
        if m["primary"]["status"] == "projected":  # forecast rows: whole outcomes from the historical yield
            hist = next(h for h in json.loads(row["decision_metrics_json"])
                        if h["ad_variant_id"] == ad and h["scope"]["scope_id"] == scope
                        and h["primary"]["status"] != "projected")
            if int(m["spend_usd"] * hist["qualifying_outcomes"] / hist["spend_usd"] + 1e-9) != m["qualifying_outcomes"]:
                errors.append(f"{ad}/{scope}: projected outcomes do not recompute")
            continue
        deliveries = con.execute("SELECT delivery_id, spend_usd FROM delivery_report "
                                 "WHERE ad_id=? AND scope_id=? AND delivery_date<=?",
                                 (ad, scope, req["as_of"])).fetchall()
        if abs(sum(d[1] for d in deliveries) - m["spend_usd"]) > 0.01:
            errors.append(f"{ad}/{scope}: spend does not match delivery records")
        if m["secondary"]["value"] is not None:
            num = den = 0
            for did, _ in deliveries:
                r = con.execute("SELECT numerator, denominator FROM secondary_reports WHERE delivery_id=? AND "
                                "metric=? AND reported_on<=? ORDER BY reported_on DESC, report_id DESC LIMIT 1",
                                (did, req["secondary_metric"], req["as_of"])).fetchone()
                num, den = num + (r[0] or 0), den + (r[1] or 0)
            if not den or abs(100 * num / den - m["secondary"]["value"]) > 0.01:
                errors.append(f"{ad}/{scope}: secondary rate does not recompute")
        value = m["primary"]["value"]
        if req["objective"] == "cost_per_outcome" and value is not None and m["qualifying_outcomes"]:
            if abs(m["spend_usd"] / m["qualifying_outcomes"] - value) > 0.01:
                errors.append(f"{ad}/{scope}: cost per outcome does not recompute")
    for c in json.loads(row["comparisons_json"]):
        if c["status"] == "analyzed":
            n = con.execute("SELECT count(DISTINCT arm_id) FROM ab_tests WHERE comparison_id=?",
                            (c["comparison_id"],)).fetchone()[0]
            if n != len(c["arms"]):
                errors.append(f"{c['comparison_id']}: arm list is incomplete")
        else:
            if len(c["arms"]) < 2 or not c["varied"] or not c["held_fixed"] or not c.get("decision_rule"):
                errors.append("proposed test is missing arms, change, controls or decision rule")
            if "estimated_cost_usd" in c and c["fits_budget"] != (c["estimated_cost_usd"]
                                                                  <= c["available_for_test_usd"] + 1e-9):
                errors.append("test budget verdict is inconsistent")
    return errors


def check_decision(con, req, row, trace):
    errors = []
    budget = float(req["budget_usd"])
    allocs = json.loads(row["allocations_json"])
    total = sum(a["allocation_usd"] for a in allocs)
    if total > budget + 0.01:
        errors.append("allocations exceed the budget")
    if abs(budget - total - float(row["unallocated_budget_usd"])) > 0.01:
        errors.append("budget does not reconcile")
    metrics = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in json.loads(row["decision_metrics_json"])
               if m["primary"]["status"] != "projected"}
    per_scope = {}
    for a in allocs:
        ad, sid = a["ad_variant_id"], a["scope"]["scope_id"]
        per_scope[sid] = per_scope.get(sid, 0) + a["allocation_usd"]
        scope = con.execute("SELECT eligible, max_spend_usd FROM case_scopes WHERE scope_id=? AND case_id=?",
                            (sid, req["case_id"])).fetchone()
        if not scope or not scope[0]:
            errors.append(f"{sid} is not an eligible scope for this case")
            continue
        limit = con.execute("SELECT max_spend_usd FROM ad_limits WHERE scope_id=? AND ad_id=? AND reported_on<=? "
                            "AND effective_on<=? ORDER BY effective_on DESC, reported_on DESC, limit_id DESC LIMIT 1",
                            (sid, ad, req["as_of"], req["as_of"])).fetchone()
        if limit and limit[0] is not None and a["allocation_usd"] > limit[0] + 0.01:
            errors.append(f"{ad}/{sid}: exceeds the ad limit")
        meets = metrics.get((ad, sid), {}).get("secondary", {}).get("meets_limit")
        fixed = any(s.get("mode") == "fixed_options" for s in trace.get("steps", []))
        if meets is not True and not fixed:
            errors.append(f"{ad}/{sid}: funded without a passing secondary metric")
    for sid, spent in per_scope.items():
        cap = con.execute("SELECT max_spend_usd FROM case_scopes WHERE scope_id=?", (sid,)).fetchone()[0]
        if cap is not None and spent > cap + 0.01:
            errors.append(f"{sid}: exceeds the scope cap")
    steps = {s["step"]: s for s in trace.get("steps", [])}
    for s in (steps.get("interpret", {}).get("policy") or {}).get("shared_caps") or []:
        spent = sum(a["allocation_usd"] for a in allocs if a["ad_variant_id"] in s.get("ad_ids", []))
        if spent > float(s.get("amount_usd", 0)) + 0.01:
            errors.append("shared cap exceeded")
    solved = steps.get("solve", {})
    if solved.get("mode") == "fill" and float(row["unallocated_budget_usd"]) >= 1:
        blocked = {(n["ad_id"], n["scope_id"]) for n in solved.get("not_fundable", [])}
        policy = steps.get("interpret", {}).get("policy") or {}
        for (ad, sid), m in metrics.items():
            if (ad, sid) in blocked or policy.get("shared_caps") or m["secondary"]["meets_limit"] is not True \
                    or m["primary"]["status"] != "confirmed" or req["objective"] == "net_value":
                continue
            cap = con.execute("SELECT max_spend_usd FROM case_scopes WHERE scope_id=?", (sid,)).fetchone()[0]
            limit = con.execute("SELECT max_spend_usd, remaining_capacity FROM ad_limits WHERE scope_id=? AND ad_id=? "
                                "AND reported_on<=? AND effective_on<=? ORDER BY effective_on DESC, reported_on DESC, "
                                "limit_id DESC LIMIT 1", (sid, ad, req["as_of"], req["as_of"])).fetchone()
            used = sum(a["allocation_usd"] for a in allocs
                       if a["ad_variant_id"] == ad and a["scope"]["scope_id"] == sid)
            if cap is not None and cap - per_scope.get(sid, 0) < 1:
                continue
            if limit and (limit[1] is not None or (limit[0] is not None and limit[0] - used < 1)):
                continue
            errors.append(f"money left unallocated while supported {ad}/{sid} still had room")
    return errors


def check_coverage(req, row):
    """Things the request asks for that the plan did not deliver (REVIEW, not a hard failure)."""
    question = req["question"].lower()
    comparisons = json.loads(row["comparisons_json"])
    proposed = [c for c in comparisons if c["status"] == "proposed"]
    notes = []
    conditional = "only if" in question
    asks_test = any(w in question for w in ("propose", "design a", "a/b test", "follow-up test", "how would you test",
                                            "testable", "recommend a comparison"))
    if asks_test and not proposed and not conditional:
        notes.append("request asks for a test but none is proposed")
    if "media per arm" in question and proposed and "estimated_cost_usd" not in proposed[-1]:
        notes.append("test prices were given but no cost estimate")
    if any(w in question for w in ("timestamp", "creative edit", "what should we keep")) \
            and not json.loads(row["creative_recommendations_json"]) and not proposed:
        notes.append("request asks about the creative but there is no recommendation")
    return notes


def check_citations(req, row):
    cited = {r["source_id"] for r in json.loads(row["evidence_refs_json"])}
    return [f"creative source {r['source_id']} is not listed in evidence"
            for r in json.loads(row["creative_recommendations_json"])
            if r.get("source_id") and r["source_id"] not in cited]


def check_file(path, requests, columns):
    raw = Path(path).read_bytes()
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header, rows = reader.fieldnames, list(reader)
    ids = [r["case_id"] for r in rows]
    bad_json = 0
    for r in rows:
        for col in JSON_COLUMNS:
            try:
                value = json.loads(r[col])
                bad_json += not (isinstance(value, list) and all(isinstance(x, dict) for x in value))
            except (ValueError, TypeError):
                bad_json += 1
    return {"header matches the contract": header == columns,
            "one row per scored case_id": sorted(ids) == sorted(r["case_id"] for r in requests),
            "UTF-8 with LF line endings": b"\r\n" not in raw,
            "every _json cell is an array of objects": bad_json == 0}


def judge(llm, req, row, facts):
    system = ("You audit a media plan. Using only the request and the plan's own evidence, check that the "
              "rationale, creative recommendations and comparison findings are supported and answer the "
              "question. Flag only material problems. Return JSON {\"pass\": true|false, \"issue\": \"\"}.")
    payload = json.dumps({"request": req, "retrieved_facts": facts, "plan": row}, ensure_ascii=False, default=str)
    return llm.json(system, payload, tier="small", tag="judge", max_tokens=16000)


def compare_samples(samples_out, run_output):
    """Exact-allocation agreement against the worked plans (only for sample runs)."""
    with open(samples_out, encoding="utf-8-sig", newline="") as f:
        expected = {r["case_id"]: r for r in csv.DictReader(f)}

    def key(cell):
        return sorted((a["ad_variant_id"], a["scope"]["scope_id"], round(float(a["allocation_usd"]), 2))
                      for a in json.loads(cell))

    shared = [c for c in run_output if c in expected]
    wrong = [c for c in shared if key(run_output[c]["allocations_json"]) != key(expected[c]["allocations_json"])]
    return len(shared), wrong


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default=str(config.DATASET / "marketing_requests.csv"))
    ap.add_argument("--output", default=str(config.ROOT / "output.csv"))
    ap.add_argument("--report", default=str(config.EVAL_DIR / "evaluation.md"))
    ap.add_argument("--judge", action="store_true", help="add the LLM claim-support review (costs tokens)")
    args = ap.parse_args()
    config.use_traces_for(args.requests)

    requests = data.load_requests(args.requests)
    with open(args.output, encoding="utf-8", newline="") as f:
        output = {r["case_id"]: r for r in csv.DictReader(f)}
    llm = LLM() if args.judge else None
    if args.judge and not llm.available:
        sys.exit("--judge needs an API key.")
    con = connect()
    verdicts, counts = [], {"PASS": 0, "FAIL": 0, "REVIEW": 0}
    for req in requests:
        cid = req["case_id"]
        row = output.get(cid)
        if not row:
            verdicts.append((cid, "FAIL", "no output row"))
            counts["FAIL"] += 1
            continue
        path = config.TRACES / f"{cid}.json"
        trace = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"steps": []}
        try:
            for col in JSON_COLUMNS:
                if not isinstance(json.loads(row[col]), list):
                    raise ValueError(col)
            ev, rs, dc = (check_evidence(con, req, row, trace), check_reasoning(con, req, row),
                          check_decision(con, req, row, trace))
            ev += check_citations(req, row)
            coverage = check_coverage(req, row)
        except (ValueError, KeyError, TypeError) as exc:
            ev, rs, dc, coverage = [], [f"invalid row: {exc}"], [], []
        hard = [f"evidence: {e}" for e in ev] + [f"reasoning: {e}" for e in rs] + [f"decision: {e}" for e in dc]
        status, reason = "PASS", "evidence, arithmetic and limits checks passed"
        if hard:
            status, reason = "FAIL", "; ".join(hard[:4])
        elif any(s.get("mode") == "offline-fallback" for s in trace["steps"]):
            status, reason = "REVIEW", "limits pass, but the request text and creatives were not read by a model"
        elif coverage:
            status, reason = "REVIEW", "; ".join(coverage)
        elif args.judge:
            steps_by_name = {s["step"]: s for s in trace["steps"]}
            facts = {"figures": steps_by_name.get("facts", {}).get("facts"),
                     "inspected_creatives": [s["result"] for s in trace["steps"]
                                             if s["step"] == "tool:inspect_creative"]}
            verdict = judge(llm, req, row, facts)
            if verdict.get("pass") is not True:
                status, reason = "REVIEW", "judge: " + str(verdict.get("issue", ""))[:300]
        counts[status] += 1
        steps = ", ".join(dict.fromkeys(s["step"] for s in trace["steps"]))
        verdicts.append((cid, status, f"{reason} [steps: {steps}]"))

    lines = ["# Evaluation", "", f"Cases: {len(requests)}. PASS {counts['PASS']}, REVIEW {counts['REVIEW']}, "
             f"FAIL {counts['FAIL']}.", "",
             "Checks: (1) evidence: brief and performance retrieved, cited records exist and predate `as_of`; "
             "(2) reasoning: spend, rates and costs recomputed with independent SQL, comparison and test "
             "structure; (3) decision: eligibility, scope, ad and shared caps, secondary limit, budget "
             f"reconciliation. LLM claim review: {'on' if args.judge else 'off'}.",
             "PASS means these checks held. It does not prove the plan is optimal."]
    from agent.pipeline import COLUMNS
    lines += ["", "Submission file checks:", ""]
    lines += [f"- {name}: {'yes' if ok else 'NO'}" for name, ok in check_file(args.output, requests, COLUMNS).items()]
    sample_out = config.DATASET / "sample_output.csv"
    n, wrong = compare_samples(sample_out, output)
    if n and "sample" in Path(args.requests).name:
        lines += ["", f"Agreement with worked sample plans (allocations): {n - len(wrong)}/{n}."
                  + (f" Different: {', '.join(wrong)}." if wrong else "")]
    lines += ["", "| case_id | verdict | reason and steps |", "| --- | --- | --- |"]
    lines += [f"| {c} | {s} | {r.replace('|', '/').replace(chr(10), ' ')} |" for c, s, r in verdicts]
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"PASS {counts['PASS']}  REVIEW {counts['REVIEW']}  FAIL {counts['FAIL']}  -> {args.report}")
    if n and "sample" in Path(args.requests).name:
        print(f"Sample allocation agreement: {n - len(wrong)}/{n}")
    if llm and llm.calls:
        tin = sum(c["input_tokens"] for c in llm.calls)
        tout = sum(c["output_tokens"] for c in llm.calls)
        print(f"Judge usage: {len(llm.calls)} calls, {tin:,} input, {tout:,} output tokens")
        if config.is_scored_run(args.requests):
            report = config.EVAL_DIR / "usage_report.md"
            if report.is_file():
                old = report.read_text(encoding="utf-8").split("\n## Evaluator")[0].rstrip()
                price = config.price_for(llm.calls[0]["model"])
                cost = f", est. ${(tin * price[0] + tout * price[1]) / 1e6:.4f}" if price else ""
                report.write_text(f"{old}\n\n## Evaluator (--judge), not part of the agent totals above\n\n"
                                  f"- {llm.calls[0]['provider']} {llm.calls[0]['model']}: {len(llm.calls)} calls, "
                                  f"{tin:,} input and {tout:,} output tokens{cost}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
