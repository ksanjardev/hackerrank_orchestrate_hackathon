"""Deterministic allocation under scope caps, ad limits, shared caps, budget and policy gates."""
import math

from . import data, metrics

EPS = 1e-9


def _cents(x):
    return math.floor(x * 100 + 1e-6) / 100


def _num(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def eligibility(req, cand, policy):
    """Return the list of reasons this placement cannot be funded (empty list means fundable)."""
    why = []
    for e in policy.get("exclude") or []:
        if e.get("ad_id") in (cand["ad_id"], None) and e.get("scope_id") in (None, "", cand["scope_id"]) \
                and (e.get("ad_id") or e.get("scope_id")):
            why.append("excluded: " + str(e.get("reason", "")))
    if cand["primary_status"] != "confirmed" or cand["primary_value"] is None:
        why.append(f"primary metric {cand['primary_status']}")
    if cand["meets_limit"] is not True:
        why.append("secondary limit failed" if cand["meets_limit"] is False else f"secondary {cand['secondary_status']}")
    need = policy.get("min_outcomes")
    if need and (cand["outcomes"] or 0) < _num(need):
        why.append(f"fewer than {need} confirmed outcomes")
    for extra in policy.get("extra_limits") or []:
        num = den = 0
        for did in cand["deliveries"]:
            r = data.get_secondary(did, extra.get("metric"), req["as_of"])
            if r and r["numerator"] is not None:
                num += r["numerator"]
                den += r["denominator"]
        rate = 100 * num / den if den else None
        if metrics.passes(rate, extra.get("operator", "<="), _num(extra.get("limit_pct"))) is not True:
            why.append(f"extra limit on {extra.get('metric')} not met")
    if _value_per_dollar(req, cand, policy) is None and req["objective"] == "net_value":
        why.append("no positive net value")
    return why


def _unit(req, ad_id, policy):
    terms = policy.get("contribution_by_ad") or {}
    if ad_id in terms:  # signed terms are before the per-order incentive
        return _num(terms[ad_id]) - _num(req.get("incentive_cost_usd"))
    return metrics.unit_value(req)


def _value_per_dollar(req, cand, policy):
    """Higher is better."""
    if cand["outcomes"] is None or not cand["spend"]:
        return None
    if req["objective"] == "cost_per_outcome":
        return cand["outcomes"] / cand["spend"] if cand["outcomes"] else None
    if req["objective"] == "max_confirmed_outcomes":
        return cand["outcomes"] / cand["spend"]
    ratio = (_unit(req, cand["ad_id"], policy) * cand["outcomes"] - cand["spend"]) / cand["spend"]
    return ratio if ratio > 0 else None


def ad_room(cand):
    """Spend ceiling from the ad-level record: money cap and/or remaining fulfilment capacity."""
    lim = cand["limit"]
    room = float("inf")
    if lim:
        if lim["max_spend_usd"] is not None:
            room = lim["max_spend_usd"]
        if lim["remaining_capacity"] is not None and cand["outcomes"]:
            room = min(room, lim["remaining_capacity"] * cand["spend"] / cand["outcomes"])
    return room


def solve(req, cands, policy):
    budget = _num(req["budget_usd"])
    reasons = {(c["ad_id"], c["scope_id"]): eligibility(req, c, policy) for c in cands}
    by_key = {(c["ad_id"], c["scope_id"]): c for c in cands}
    mode = policy.get("selection_mode") or "fill"
    plan, detail = [], {"mode": mode}
    if mode == "single_block" and policy.get("blocks"):
        scored = []
        for b in policy["blocks"]:
            c = by_key.get((b.get("ad_id"), b.get("scope_id"))) or next(
                (x for x in cands if x["ad_id"] == b.get("ad_id")), None)
            price = _num(b.get("price_usd"))
            if not c or price <= 0 or price > budget + EPS or reasons[(c["ad_id"], c["scope_id"])]:
                continue
            if c["scope_cap"] is not None and price > c["scope_cap"] + EPS:
                continue
            projected = math.floor(price * c["outcomes"] / c["spend"] + EPS)
            value = projected if req["objective"] != "net_value" else _unit(req, c["ad_id"], policy) * projected - price
            scored.append((value, -price, c["ad_id"], c["scope_id"], price, projected))
        detail["blocks"] = [{"ad_id": s[2], "scope_id": s[3], "price_usd": s[4], "projected_outcomes": s[5],
                             "projected_value": s[0]} for s in scored]
        if scored:
            best = max(scored)
            if best[0] > 0:
                plan.append((best[2], best[3], best[4]))
    elif mode == "fixed_options" and policy.get("options"):
        best, table = None, []
        options = policy["options"][:12]
        for mask in range(1, 2 ** len(options)):
            chosen = [o for i, o in enumerate(options) if mask >> i & 1]
            lines = [l for o in chosen for l in o.get("lines", [])]
            cells = [(l.get("ad_id"), l.get("scope_id")) for l in lines]
            if len(cells) != len(set(cells)):  # overlapping options cannot be combined
                continue
            cost = sum(_num(l.get("amount_usd")) for l in lines)
            reviewed = sum(_num(l.get("reviewed")) for l in lines)
            rate = 100 * sum(_num(l.get("failures")) for l in lines) / reviewed if reviewed else None
            out = sum(_num(l.get("outcomes")) for l in lines)
            ok = cost <= budget + EPS and metrics.passes(rate, req["secondary_operator"],
                                                         _num(req["secondary_limit_pct"])) is True
            for l in lines:
                c = by_key.get((l.get("ad_id"), l.get("scope_id")))
                amount = _num(l.get("amount_usd"))
                if not c or amount > min(ad_room(c), c["scope_cap"] if c["scope_cap"] is not None else amount) + EPS:
                    ok = False
            table.append({"options": [o.get("name") for o in chosen], "cost": cost, "outcomes": out,
                          "secondary_pct": rate, "feasible": ok})
            if ok and (best is None or (out, -cost) > (best[0], -best[1])):
                best = (out, cost, lines)
        detail["option_sets"] = table
        if best:
            plan = [(l["ad_id"], l["scope_id"], _num(l["amount_usd"])) for l in best[2]]
    else:
        left = budget
        scope_left = {c["scope_id"]: (c["scope_cap"] if c["scope_cap"] is not None else float("inf")) for c in cands}
        shared = [[set(s.get("ad_ids", [])), _num(s.get("amount_usd"))] for s in policy.get("shared_caps") or []]
        ranked = sorted((c for c in cands if not reasons[(c["ad_id"], c["scope_id"])]),
                        key=lambda c: (-_value_per_dollar(req, c, policy), c["ad_id"], c["scope_id"]))
        for c in ranked:
            room = min(left, scope_left[c["scope_id"]], ad_room(c),
                       *[s[1] for s in shared if c["ad_id"] in s[0]])
            amount = _cents(max(0.0, room))
            if amount <= 0:
                continue
            plan.append((c["ad_id"], c["scope_id"], amount))
            left -= amount
            scope_left[c["scope_id"]] -= amount
            for s in shared:
                if c["ad_id"] in s[0]:
                    s[1] -= amount
    allocations = [{"ad_variant_id": a, "scope": {"scope_id": s}, "allocation_usd": _tidy(x)} for a, s, x in plan]
    unallocated = _tidy(round(budget - sum(x for _, _, x in plan), 2))
    detail["not_fundable"] = [{"ad_id": a, "scope_id": s, "reasons": r} for (a, s), r in reasons.items() if r]
    return allocations, unallocated, detail


def _tidy(x):
    return int(x) if float(x).is_integer() else round(float(x), 2)
