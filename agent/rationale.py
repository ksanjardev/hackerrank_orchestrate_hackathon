"""Model-written rationale with a numeric grounding check and a template fallback."""
import json
import re

from . import config, data, derived, metrics

NUMBER = re.compile(r"(?<![A-Za-z_\d.-])\d+(?:,\d{3})*(?:\.\d+)?")


def numbers(text):
    return {float(n.replace(",", "")) for n in NUMBER.findall(text)}


def ungrounded(text, facts_text):
    """Numbers in the text that do not appear (within rounding) in the facts."""
    known = numbers(facts_text)
    return sorted(n for n in numbers(text)
                  if not any(abs(n - k) < 0.006 or n == round(k) or n == round(k, 1) for k in known))


def template(req, allocations, unallocated, cands, detail):
    by = {(c["ad_id"], c["scope_id"]): c for c in cands}
    parts = []
    for a in allocations:
        c = by.get((a["ad_variant_id"], a["scope"]["scope_id"]))
        if c and c["rate"] is not None and c["primary_value"] is not None:
            parts.append(f"${a['allocation_usd']} to {c['ad_id']} in {c['region']} "
                         f"({req['objective']} {c['primary_value']:.2f}, {req['secondary_metric']} {c['rate']:.2f}%)")
    text = "Fund " + "; ".join(parts) + ". " if parts else "Hold the spend: no placement is supported at cutoff. "
    if float(unallocated):
        why = sorted({r for n in detail["not_fundable"] for r in n["reasons"]})
        text += f"Leave ${unallocated} unallocated (caps or unsupported options"
        text += f": {', '.join(why[:3])}). " if why else "). "
    return text + "Revisit when pending reports settle or a new limit is signed."


def report_status(cands):
    """What is settled and what is not at cutoff, taken straight from the reports."""
    return [{"ad_id": c["ad_id"], "region": c["region"],
             "outcome_count": c["primary_status"], "secondary_metric": c["secondary_status"],
             "unsettled_reports": [{"report_id": r["id"], "kind": r["kind"], "settles_on": r["settles_on"]}
                                   for r in c["refs"] if r["settles_on"]]}
            for c in cands]


def why_not_funded(cands, figures, allocations, req):
    """The real reason each placement gets no money, worked out in code so the writer cannot guess one."""
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in allocations}
    used = {}
    for a in allocations:
        used[a["scope"]["scope_id"]] = used.get(a["scope"]["scope_id"], 0) + a["allocation_usd"]
    out = []
    for c, p in zip(cands, figures["placements"]):
        if (c["ad_id"], c["scope_id"]) in funded:
            continue
        passed = metrics.passes(c["rate"], req["secondary_operator"], float(req["secondary_limit_pct"]))
        if passed is False:
            why = "fails the limit"
        elif passed is None or c["primary_status"] != "confirmed":
            why = "a result is not settled or not available"
        elif c["scope_cap"] is not None and c["scope_cap"] - used.get(c["scope_id"], 0) <= 1e-9:
            why = "passes, but its placement cap is zero or already used by the funded ads"
        else:
            why = "passes, but ranked below the funded ads or blocked by another signed limit"
        out.append({"ad_id": c["ad_id"], "region": c["region"], "reason": why,
                    "cost_per_outcome_usd": p.get("cost_per_outcome_usd")})
    return out


def why_unallocated(req, unallocated, allocations):
    if float(unallocated) <= 0:
        return None
    used = {}
    for a in allocations:
        used[a["scope"]["scope_id"]] = used.get(a["scope"]["scope_id"], 0) + a["allocation_usd"]
    full = all((s["max_spend_usd"] or 0) - used.get(s["scope_id"], 0) <= 1e-9
               for s in data.get_scopes(req["case_id"]) if s["eligible"])
    return ("every eligible placement is at its cap, so even passing ads have no room" if full
            else "signed limits and results at cutoff leave no other supported booking")


def closed_placement_history(req):
    """Past results in placements this request cannot book, for questions about an archive or another market."""
    out = []
    for s in data.get_scopes(req["case_id"]):
        if s["eligible"]:
            continue
        for d in data.get_deliveries(s["scope_id"], req["as_of"]):
            o = data.get_outcome(d["delivery_id"], req["success_event"], req["as_of"])
            out.append({"ad_id": d["ad_id"], "region": s["region"], "spend_usd": d["spend_usd"],
                        "outcomes": o["count"] if o else None})
    return out[:40]


def test_room(comparisons):
    out = []
    for c in comparisons:
        if "estimated_cost_usd" not in c:
            continue
        cost, have, arms = c["estimated_cost_usd"], float(c["available_for_test_usd"]), max(len(c["arms"]), 1)
        out.append({"cost_usd": cost, "available_usd": have, "arms": arms,
                    "cost_per_arm_usd": round(cost / arms, 2), "available_per_arm_usd": round(have / arms, 2),
                    "spare_usd": max(0.0, round(have - cost, 2)), "shortfall_usd": max(0.0, round(cost - have, 2)),
                    "shortfall_per_arm_usd": max(0.0, round((cost - have) / arms, 2))})
    return out


def write(llm, req, allocations, unallocated, cands, detail, comparisons, policy, trace):
    fallback = template(req, allocations, unallocated, cands, detail)
    if not llm.available:
        return fallback
    figures = derived.facts(req, cands, policy, allocations)
    facts = json.dumps({"request": req, "allocations": allocations, "unallocated_usd": unallocated,
                        **figures, "not_fundable": detail["not_fundable"], "blocks": detail.get("blocks"),
                        "option_sets": detail.get("option_sets"), "comparisons": comparisons,
                        "notes": policy.get("notes"), "reference_note": policy.get("reference_note"),
                        "report_status": report_status(cands),
                        "why_not_funded": why_not_funded(cands, figures, allocations, req),
                        "why_unallocated": why_unallocated(req, unallocated, allocations),
                        "closed_placement_history": closed_placement_history(req),
                        "test_room": test_room(comparisons)},
                       default=str, ensure_ascii=False)
    trace.log("facts", facts=json.loads(facts))
    system = (config.PROMPTS / "rationale.md").read_text(encoding="utf-8")
    extra = ""
    for attempt in range(2):
        try:
            text = str(llm.json(system, "FACTS:\n" + facts + extra, tag="rationale", max_tokens=16000)["rationale"])
        except (KeyError, ValueError):
            break
        bad = ungrounded(text, facts)
        trace.log("rationale_check", attempt=attempt, ungrounded_numbers=bad)
        if not bad:
            return text
        extra = f"\n\nYour previous draft used numbers not in FACTS: {bad}. Rewrite without them."
    return fallback
