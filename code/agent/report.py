"""Assemble the output.csv JSON cells from retrieved records and the solver's plan."""
from datetime import date, timedelta
import math
import re

from . import creative, data, metrics


def _r(x, n=2):
    return None if x is None else (int(x) if float(x).is_integer() else round(float(x), n))


def decision_metrics(req, cands):
    unit = "count" if req["objective"] == "max_confirmed_outcomes" else "USD"
    return [{"ad_variant_id": c["ad_id"], "scope": {"scope_id": c["scope_id"]}, "spend_usd": _r(c["spend"]),
             "qualifying_outcomes": c["outcomes"],
             "primary": {"name": req["objective"], "value": _r(c["primary_value"]), "unit": unit,
                         "status": c["primary_status"]},
             "secondary": {"name": req["secondary_metric"], "value": _r(c["rate"]), "unit": "percent",
                           "status": c["secondary_status"], "operator": req["secondary_operator"],
                           "limit": _r(float(req["secondary_limit_pct"])), "meets_limit": c["meets_limit"]}}
            for c in cands]


def analyzed_comparisons(req, ab, policy):
    out = []
    details = policy.get("comparison_details") or {}
    for cid, rows in sorted(ab.items()):
        arms = {}
        for r in rows:
            arms.setdefault(r["arm_id"], []).append(r)
        parts = []
        for arm, items in sorted(arms.items()):
            deliveries = [data.index("delivery_report", "delivery_id")[i["delivery_id"]][0] for i in items]
            m = metrics.pooled([d["delivery_id"] for d in deliveries], req,
                               {d["delivery_id"]: d["spend_usd"] for d in deliveries})
            ads = "/".join(sorted({d["ad_id"] for d in deliveries}))
            if m["outcomes"] is None:
                primary = f"qualifying outcomes {m['primary_status']}"
            elif req["objective"] == "cost_per_outcome" and m["primary_value"] is not None:
                primary = f"{m['outcomes']} outcomes on ${m['spend']:g} (${m['primary_value']:.2f} each)"
            else:
                primary = f"{m['outcomes']} outcomes on ${m['spend']:g}"
            if m["rate"] is None:
                secondary = f"{req['secondary_metric']} {m['secondary_status']}"
            else:
                ok = metrics.passes(m["rate"], req["secondary_operator"], float(req["secondary_limit_pct"]))
                secondary = (f"{req['secondary_metric']} {m['num']}/{m['den']} = {m['rate']:.2f}% "
                             f"({'meets' if ok else 'misses'} the {float(req['secondary_limit_pct']):g}% limit)")
            used = ", ".join(d["delivery_id"] for d in deliveries)
            parts.append(f"{arm} ({ads}; {used}): {primary}; {secondary}.")
        info = details.get(cid) if isinstance(details.get(cid), dict) else {}
        note = info.get("takeaway") or rows[0]["changed_element"]
        first = sorted(arms)[0]
        varied = info.get("varied") or sorted({r["changed_element"] for r in rows if r["arm_id"] != first})
        held = info.get("held_fixed") or [rows[0]["held_fixed"].split(". ")[0]]
        out.append({"status": "analyzed", "comparison_id": cid, "arms": sorted(arms),
                    "varied": [str(v) for v in varied], "held_fixed": [str(v) for v in held],
                    "finding": " ".join(parts) + " " + str(note)})
    return out


def proposed_test(req, policy, unallocated):
    test = policy.get("test")
    if not isinstance(test, dict) or not test.get("arms"):
        return None
    item = {"status": "proposed", "comparison_id": None,
            "arms": [str(a) for a in test["arms"]],
            "varied": [str(a) for a in test.get("varied") or []],
            "held_fixed": [str(a) for a in test.get("held_fixed") or []],
            "decision_rule": str(test.get("decision_rule") or
                                 f"Switch only if the primary result improves and {req['secondary_metric']} stays "
                                 f"{req['secondary_operator']} {req['secondary_limit_pct']}%.")}

    def num(key):
        try:
            return float(test[key])
        except (KeyError, TypeError, ValueError):
            return None

    if num("arm_media_usd"):
        cost = len(item["arms"]) * num("arm_media_usd") + (num("setup_fee_usd") or 0)
        item.update(estimated_cost_usd=_r(cost), available_for_test_usd=unallocated,
                    fits_budget=cost <= float(unallocated) + 1e-9)
    sample, per_day = num("sample_per_arm"), num("per_day_per_arm")
    if sample:
        item["sample_per_arm"] = int(sample)
    start, needed, review = test.get("start_date"), test.get("result_needed_by"), num("review_days")
    if sample and per_day and start and review is not None:
        try:
            ready = date.fromisoformat(start) + timedelta(days=math.ceil(sample / per_day) + int(review))
            item["result_date"] = ready.isoformat()
            enough = num("available_per_arm") is None or num("available_per_arm") >= sample
            item["fits_sample"] = enough
            if needed:
                item["fits_deadline"] = enough and ready <= date.fromisoformat(needed)
        except ValueError:
            pass
    return item


def known_source(source_id, as_of):
    """A citation must name a real record that existed at the cutoff."""
    for table, key, col in (("ads", "ad_id", None), ("video_segment_metrics", "segment_report_id", "reported_on"),
                            ("outcome_reports", "report_id", "reported_on"),
                            ("secondary_reports", "report_id", "reported_on"),
                            ("delivery_report", "delivery_id", "delivery_date"),
                            ("ab_tests", "comparison_id", "reported_on"), ("ad_limits", "limit_id", "reported_on")):
        rows = data.index(table, key).get(source_id)
        if rows:
            return col is None or rows[0][col] <= as_of
    return False


def projections(req, cands, detail):
    """Forecast rows for indivisible bookings, labelled as projected."""
    out = []
    history = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in decision_metrics(req, cands)}
    for b in detail.get("blocks") or []:
        unit = "count" if req["objective"] == "max_confirmed_outcomes" else "USD"
        out.append({"ad_variant_id": b["ad_id"], "scope": {"scope_id": b["scope_id"]},
                    "spend_usd": _r(b["price_usd"]), "qualifying_outcomes": b["projected_outcomes"],
                    "primary": {"name": req["objective"], "value": _r(b["projected_value"]), "unit": unit,
                                "status": "projected"},
                    "secondary": history[(b["ad_id"], b["scope_id"])]["secondary"]})
    return out


def creative_recommendations(req, policy):
    out = []
    for r in policy.get("creative_recommendations") or []:
        if not isinstance(r, dict) or not r.get("proposed_change"):
            continue
        ad_id = r.get("ad_id") if r.get("ad_id") and data.ad(r["ad_id"]) else None
        source = str(r.get("source_id") or "")
        if not known_source(source, req["as_of"]):
            source = ad_id or ""
        out.append({"ad_variant_id": ad_id, "element": str(r.get("element", "")),
                    "proposed_change": str(r["proposed_change"]), "reference": str(r.get("reference", "")),
                    "source_id": source})
    return out


def evidence_refs(req, cands, ab, inspected, policy, creative_recs):
    refs = {}

    def add(source, detail):
        refs.setdefault(source, detail)

    add(req["case_id"], f"Request terms: ${float(req['budget_usd']):g} budget, cutoff {req['as_of']}, "
                        f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%.")
    add(req["campaign_id"], "Campaign brief: goal, audience and qualifying outcome.")
    for s in data.get_scopes(req["case_id"]):
        if s["eligible"]:
            add(s["scope_id"], f"Eligible placement in {s['region']}; cap "
                               f"{'none' if s['max_spend_usd'] is None else '$%g' % s['max_spend_usd']}.")
        else:
            add(s["scope_id"], f"{s['region']} placement is not eligible for this buy.")
    for c in cands:
        if c["limit"]:
            add(c["limit"]["limit_id"], f"{c['ad_id']}: {c['limit']['reason']}")
        for did in c["deliveries"]:
            add(did, f"{c['ad_id']} in {c['region']}: historical spend and delivery.")
        for ref in c["refs"]:
            if ref["kind"] == "outcome":
                add(ref["id"], f"{c['ad_id']} {c['region']}: " + (
                    f"{ref['count']} qualifying outcomes." if ref["count"] is not None else "outcome not settled."))
            elif ref["numerator"] is None:
                add(ref["id"], f"{c['ad_id']} {c['region']}: secondary count pending"
                               + (f" until {ref['settles_on']}." if ref["settles_on"] else "."))
            else:
                add(ref["id"], f"{c['ad_id']} {c['region']}: {ref['numerator']} of {ref['denominator']} "
                               f"over {ref['window_days']} days.")
    for cid in ab:
        add(cid, "Completed comparison used to explain what changed between arms.")
    for i in inspected:
        visual = i.get("visual")
        add(i["ad_id"], "Creative inspected: " + (str(visual.get("summary", "")) if isinstance(visual, dict)
                                                  else str(visual)))
    for r in creative_recs:
        if r["source_id"]:
            add(r["source_id"], f"Supports the creative recommendation on {r['element']}.")
    for i in inspected:
        if i.get("source") == "peer":
            add(i["ad_id"], "Peer creative, used for ideas only.")
    for did in re.findall(r"delivery_\d+", req["question"]):
        rows = data.index("delivery_report", "delivery_id").get(did)
        if rows and rows[0]["delivery_date"] <= req["as_of"]:
            add(did, str(policy.get("reference_note") or "Record cited by the request."))
    for c in cands:
        for d in c["deliveries"]:
            for seg in data.get_segments(d, req["as_of"]):
                if creative_recs or inspected:
                    add(seg["segment_report_id"],
                        f"{c['ad_id']} {seg['segment_start_ms'] / 1000:g}-{seg['segment_end_ms'] / 1000:g}s: "
                        f"{seg['playbacks_at_start']} starts, {seg['cta_clicks']} CTA clicks.")
    return [{"source_id": k, "detail": v} for k, v in refs.items()]
