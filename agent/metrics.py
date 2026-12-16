"""Exact metric arithmetic. No model call ever computes a number that reaches the output."""
from . import data


def unit_value(req):
    return float(req.get("outcome_value_usd") or 0) - float(req.get("incentive_cost_usd") or 0)


def passes(rate, operator, limit):
    if rate is None:
        return None
    return rate <= limit + 1e-9 if operator.strip() == "<=" else rate >= limit - 1e-9


def pooled(delivery_ids, req, spend_by_id):
    """Pool deliveries of one ad in one scope. Missing or unsettled reports make the metric not confirmed."""
    as_of = req["as_of"]
    spend = outcomes = num = den = 0
    p_status, s_status = "confirmed", "confirmed"
    refs = []
    for did in delivery_ids:
        spend += spend_by_id[did]
        o = data.get_outcome(did, req["success_event"], as_of)
        if o:
            refs.append({"id": o["report_id"], "kind": "outcome", "delivery_id": did, "count": o["count"],
                         "reported_on": o["reported_on"], "settles_on": o["settles_on"]})
        if not o or o["count"] is None:
            p_status = "pending" if o and o["settles_on"] else "unavailable"
        else:
            outcomes += o["count"]
        s = data.get_secondary(did, req["secondary_metric"], as_of)
        if s:
            refs.append({"id": s["report_id"], "kind": "secondary", "delivery_id": did,
                         "numerator": s["numerator"], "denominator": s["denominator"],
                         "window_days": s["window_days"], "reported_on": s["reported_on"],
                         "settles_on": s["settles_on"]})
        if not s or s["numerator"] is None or not s["denominator"]:
            s_status = "pending" if s and s["settles_on"] else "unavailable"
        else:
            num += s["numerator"]
            den += s["denominator"]
    rate = 100.0 * num / den if s_status == "confirmed" and den else None
    if p_status != "confirmed":
        outcomes = None
    value = None
    if outcomes is not None:
        if req["objective"] == "cost_per_outcome":
            value = spend / outcomes if outcomes else None
            if not outcomes:
                p_status = "unavailable"
        elif req["objective"] == "max_confirmed_outcomes":
            value = outcomes
        else:
            value = unit_value(req) * outcomes - spend
    return {"spend": round(spend, 2), "outcomes": outcomes, "primary_value": value, "primary_status": p_status,
            "num": num if rate is not None else None, "den": den if rate is not None else None,
            "rate": rate, "secondary_status": s_status, "refs": refs}


def candidates(req):
    """One record per (ad, eligible scope) with its evidence."""
    out = []
    limit = float(req["secondary_limit_pct"])
    for scope in data.get_scopes(req["case_id"]):
        if not scope["eligible"]:
            continue
        sid = scope["scope_id"]
        cap = scope["max_spend_usd"]
        by_ad = {}
        for d in data.get_deliveries(sid, req["as_of"]):
            by_ad.setdefault(d["ad_id"], []).append(d)
        limits = data.current_limits(sid, req["as_of"])
        for ad_id, rows in sorted(by_ad.items()):
            meta = data.ad(ad_id)
            if not meta or meta["ad_source"] != "campaign" or meta["campaign_id"] != req["campaign_id"]:
                continue
            m = pooled([r["delivery_id"] for r in rows], req, {r["delivery_id"]: r["spend_usd"] for r in rows})
            m.update(ad_id=ad_id, scope_id=sid, region=scope["region"], audience=scope["audience"],
                     channel=scope["channel"], scope_cap=cap, limit=limits.get(ad_id),
                     deliveries=[r["delivery_id"] for r in rows],
                     meets_limit=passes(m["rate"], req["secondary_operator"], limit))
            out.append(m)
    return out


def apply_terms(req, cands, policy):
    """For net_value requests, value each ad with its signed per-unit contribution (less any incentive)."""
    if req["objective"] != "net_value":
        return cands
    terms = policy.get("contribution_by_ad") or {}
    incentive = float(req.get("incentive_cost_usd") or 0)
    for c in cands:
        if c["ad_id"] in terms:
            unit = float(terms[c["ad_id"]]) - incentive
        elif req.get("outcome_value_usd"):
            unit = unit_value(req)
        else:
            c["primary_value"], c["primary_status"] = None, "unavailable"
            continue
        if c["outcomes"] is not None:
            c["primary_value"] = unit * c["outcomes"] - c["spend"]
    return cands
