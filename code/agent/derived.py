"""Derived figures that requests ask for (per $100, margins, stress tests, peer records), computed in code."""
import math

from . import data, metrics, solver


def _r(x):
    return None if x is None else round(float(x), 2)


def placement(req, c, policy, spent_here=0.0, scope_spent=0.0):
    limit = float(req["secondary_limit_pct"])
    lower_is_better = req["secondary_operator"].strip() == "<="
    out = {"ad_id": c["ad_id"], "scope_id": c["scope_id"], "region": c["region"], "spend_usd": c["spend"],
           "outcomes": c["outcomes"]}
    if c["outcomes"]:
        out["cost_per_outcome_usd"] = _r(c["spend"] / c["outcomes"])
        out["outcomes_per_100_usd"] = _r(100 * c["outcomes"] / c["spend"]) if c["spend"] else None
    if c["rate"] is not None:
        n, d = c["num"], c["den"]
        out.update(rate_pct=_r(c["rate"]), numerator=n, denominator=d,
                   points_inside_limit=_r(limit - c["rate"] if lower_is_better else c["rate"] - limit))
        if lower_is_better:
            out["max_adverse_events_within_limit"] = math.floor(limit * d / 100 + 1e-9)
            out["rate_with_one_more_adverse_event_pct"] = _r(100 * min(n + 1, d) / d)
        else:
            out["min_successes_to_meet_floor"] = math.ceil(limit * d / 100 - 1e-9)
            out["rate_with_one_fewer_success_pct"] = _r(100 * max(n - 1, 0) / d)
    if req["objective"] == "net_value" and c["outcomes"] is not None and c["primary_value"] is not None:
        unit = (c["primary_value"] + c["spend"]) / c["outcomes"] if c["outcomes"] else 0
        out.update(net_value_usd=_r(c["primary_value"]), unit_value_usd=_r(unit),
                   gross_contribution_usd=_r(unit * c["outcomes"]),
                   net_value_per_usd=_r(c["primary_value"] / c["spend"]) if c["spend"] else None,
                   net_value_with_one_outcome_reversed_usd=_r(c["primary_value"] - unit))
    ceiling = solver.ad_room(c)
    if ceiling != float("inf"):
        out["ad_spend_ceiling_usd"] = _r(ceiling)
    rooms = [ceiling - spent_here]
    if c["scope_cap"] is not None:
        out["scope_cap_usd"] = c["scope_cap"]
        rooms.append(c["scope_cap"] - scope_spent)
    if min(rooms) != float("inf"):
        out["room_left_after_plan_usd"] = _r(max(0.0, min(rooms)))
    return out


def delivery_stats(delivery_id, req):
    """Delivery, funnel, every published outcome snapshot and video engagement for one delivery."""
    d = data.index("delivery_report", "delivery_id")[delivery_id][0]
    o = data.get_outcome(delivery_id, req["success_event"], req["as_of"])
    funnel = []
    for f in data.get_funnel(delivery_id, req["as_of"]):
        row = {"report_id": f["report_id"], "event": f["event"], "count": f["count"]}
        if o and o["count"] is not None and f["count"]:
            row["qualifying_share_pct"] = _r(100 * o["count"] / f["count"])
        funnel.append(row)
    history = [{"report_id": r["report_id"], "count": r["count"], "reported_on": r["reported_on"],
                "definition": r["measurement_definition"]}
               for r in data.index("outcome_reports", "delivery_id").get(delivery_id, [])
               if r["event"] == req["success_event"] and r["reported_on"] <= req["as_of"]]
    segments = [{"segment_report_id": s["segment_report_id"], "start_s": s["segment_start_ms"] / 1000,
                 "end_s": s["segment_end_ms"] / 1000, "playbacks_at_start": s["playbacks_at_start"],
                 "playbacks_at_end": s["playbacks_at_end"], "cta_clicks": s["cta_clicks"],
                 "cta_clicks_per_100_starts": _r(100 * s["cta_clicks"] / s["playbacks_at_start"])
                 if s["cta_clicks"] is not None and s["playbacks_at_start"] else None}
                for s in data.get_segments(delivery_id, req["as_of"])]
    return {"delivery_id": delivery_id, "date": d["delivery_date"], "spend_usd": d["spend_usd"],
            "impressions": d["impressions"], "clicks": d["clicks"],
            "ctr_pct": _r(100 * d["clicks"] / d["impressions"]) if d["impressions"] else None,
            "interactions": d["interactions"], "video_starts": d["video_starts"],
            "funnel": funnel, "outcome_snapshots": history, "video_segments": segments}


def funded_totals(allocations, cands):
    by = {(c["ad_id"], c["scope_id"]): c for c in cands}
    rows = [by[k] for k in ((a["ad_variant_id"], a["scope"]["scope_id"]) for a in allocations) if k in by]
    if not rows:
        return None
    spend = sum(c["spend"] for c in rows)
    out = sum(c["outcomes"] or 0 for c in rows)
    num = sum(c["num"] or 0 for c in rows)
    den = sum(c["den"] or 0 for c in rows)
    return {"allocated_usd": _r(sum(a["allocation_usd"] for a in allocations)),
            "historical_spend_usd": _r(spend), "historical_outcomes": out,
            "pooled_cost_per_outcome_usd": _r(spend / out) if out else None,
            "pooled_numerator": num, "pooled_denominator": den,
            "pooled_rate_pct": _r(100 * num / den) if den else None}


def facts(req, cands, policy, allocations):
    spent, scope_spent = {}, {}
    for a in allocations:
        sid = a["scope"]["scope_id"]
        spent[(a["ad_variant_id"], sid)] = a["allocation_usd"]
        scope_spent[sid] = scope_spent.get(sid, 0) + a["allocation_usd"]
    return {"placements": [placement(req, c, policy, spent.get((c["ad_id"], c["scope_id"]), 0),
                                     scope_spent.get(c["scope_id"], 0)) for c in cands],
            "funded_totals": funded_totals(allocations, cands)}


def peer_records(req):
    """Peer ads attached to this campaign, with their own delivery and outcomes up to the cutoff."""
    out = []
    scopes = data.index("case_scopes", "scope_id")
    for ad in data.table("ads"):
        if ad["ad_source"] != "peer" or ad["campaign_id"] != req["campaign_id"]:
            continue
        rows = []
        for d in data.index("delivery_report", "ad_id").get(ad["ad_id"], []):
            if d["delivery_date"] > req["as_of"]:
                continue
            scope = scopes[d["scope_id"]][0]
            latest = {}
            for r in sorted(data.index("outcome_reports", "delivery_id").get(d["delivery_id"], []),
                            key=lambda r: r["reported_on"]):
                if r["reported_on"] <= req["as_of"]:
                    latest[r["event"]] = {"report_id": r["report_id"], "event": r["event"], "count": r["count"],
                                          "definition": r["measurement_definition"]}
            rows.append({"delivery_id": d["delivery_id"], "date": d["delivery_date"], "region": scope["region"],
                         "audience": scope["audience"], "spend_usd": d["spend_usd"],
                         "impressions": d["impressions"], "clicks": d["clicks"], "outcomes": list(latest.values())})
        if rows:
            out.append({"ad_id": ad["ad_id"], "brand": ad["brand"], "copy": ad["ad_copy"], "cta": ad["cta"],
                        "media": ad["media_path"], "deliveries": rows[-6:]})
    return out
