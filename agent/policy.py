"""Turn a free-text request plus retrieved evidence into a validated decision policy."""
import json
import re

from . import config, creative, data, derived

MAX_STEPS = 3


def evidence_pack(req, cands, brief, ab):
    """Compact view of everything retrieved, so the model never sees unrelated or post-cutoff rows."""
    scopes, limits = [], []
    for s in data.get_scopes(req["case_id"]):
        scopes.append({k: s[k] for k in ("scope_id", "region", "platform", "channel", "os", "language",
                                         "audience", "eligible", "max_spend_usd")})
        for r in data.get_limits(s["scope_id"], req["as_of"]):
            limits.append({k: r[k] for k in ("limit_id", "scope_id", "ad_id", "max_spend_usd",
                                             "remaining_capacity", "effective_on", "reported_on", "reason")})
    ads = {}
    for ad_id in sorted({c["ad_id"] for c in cands} | {r["ad_id"] for r in limits}):
        meta = data.ad(ad_id)
        if meta:
            ads[ad_id] = {"copy": meta["ad_copy"], "cta": meta["cta"], "media": meta["media_path"]}
    rows = []
    for c in cands:
        rows.append({k: c[k] for k in ("ad_id", "scope_id", "spend", "outcomes", "primary_value",
                                       "primary_status", "num", "den", "rate", "meets_limit")}
                    | {"derived": derived.placement(req, c, {}),
                       "deliveries": [derived.delivery_stats(d, req) for d in c["deliveries"]]})
    tests = {cid: [{k: r[k] for k in ("arm_id", "delivery_id", "assignment_method", "changed_element", "held_fixed")}
                   for r in v] for cid, v in ab.items()}
    referenced = []
    for did in re.findall(r"delivery_\d+", req["question"]):
        for d in data.index("delivery_report", "delivery_id").get(did, []):
            if d["delivery_date"] <= req["as_of"]:
                scope = data.index("case_scopes", "scope_id")[d["scope_id"]][0]
                meta = data.ad(d["ad_id"])
                referenced.append({"delivery_id": did, "ad_id": d["ad_id"], "brand": meta["brand"],
                                   "source": meta["ad_source"], "copy": meta["ad_copy"], "date": d["delivery_date"],
                                   "case_id": scope["case_id"], "audience": scope["audience"], "region": scope["region"]})
    return {"request": req, "campaign_brief": brief["text"], "scopes": scopes, "limits": limits,
            "ads": ads, "performance": rows, "completed_ab_tests": tests,
            "referenced_records": referenced, "peer_records": derived.peer_records(req)}


def missing_parts(question, policy):
    """Deliverables the request asks for that the first plan left out."""
    q = question.lower()
    has_test = isinstance(policy.get("test"), dict) and bool(policy["test"].get("arms"))
    missing = []
    if not has_test and "only if" not in q and any(w in q for w in (
            "propose", "design a", "a/b test", "follow-up test", "how would you test", "testable",
            "recommend a comparison")):
        missing.append("test")
    if not has_test and not policy.get("creative_recommendations") and any(
            w in q for w in ("timestamp", "creative edit", "what should we keep")):
        missing.append("creative_recommendations")
    return missing


def complete_plan(llm, system, user, req, policy, trace):
    """Self-check: ask once more for anything requested but absent, and merge only those parts."""
    missing = missing_parts(req["question"], policy)
    if not missing:
        return policy
    ask = (user + "\n\nYour earlier policy left out something the request asks for: " + ", ".join(missing)
           + ". Do not inspect more creatives. Return the policy JSON with those keys filled from the evidence."
           + "\nEarlier policy: " + json.dumps(policy, ensure_ascii=False, default=str))
    try:
        reply = llm.json(system, ask, tag="interpret", max_tokens=16000)
    except ValueError:
        return policy
    extra = reply.get("policy") or reply
    added = {k: extra[k] for k in missing if extra.get(k)}
    trace.log("self_check", missing=missing, added=added)
    return policy | added


def interpret(llm, req, cands, brief, ab, trace):
    pack = evidence_pack(req, cands, brief, ab)
    if not llm.available:
        policy = fallback_policy(req, pack)
        trace.log("interpret", mode="offline-fallback", policy=policy)
        return policy, []
    system = (config.PROMPTS / "interpret.md").read_text(encoding="utf-8")
    inspected = {}
    for step in range(MAX_STEPS):
        user = json.dumps(pack | {"inspected_creatives": list(inspected.values()),
                                  "steps_left": MAX_STEPS - step - 1}, ensure_ascii=False, default=str)
        reply = llm.json(system, user, tag="interpret", max_tokens=16000)
        if reply.get("action") == "inspect_creative" and step < MAX_STEPS - 1:
            for ad_id in [a for a in reply.get("ad_ids", []) if a not in inspected][:8]:
                if not data.ad(ad_id):
                    continue
                dids = [d for c in cands if c["ad_id"] == ad_id for d in c["deliveries"]]
                inspected[ad_id] = creative.inspect_creative(llm, ad_id, dids, req["as_of"])
                trace.log("tool:inspect_creative", ad_id=ad_id, result=inspected[ad_id])
            continue
        policy = reply.get("policy") or ({} if reply.get("action") else reply)
        policy = complete_plan(llm, system, user, req, policy, trace)
        policy = apply_guardrails(policy, fallback_policy(req, pack), trace)
        policy = scope_limits(policy, req["question"], trace)
        trace.log("interpret", mode="llm", policy=policy)
        return policy, list(inspected.values())
    return {}, list(inspected.values())


def apply_guardrails(policy, stated, trace):
    """Explicit numeric constraints in the request must survive even if the model omits them."""
    test = policy.get("test")
    if isinstance(test, dict):
        for key, value in (stated.get("test_prices") or {}).items():
            if not test.get(key):
                test[key] = value
    for key in ("min_outcomes", "shared_caps", "contribution_by_ad", "selection_mode", "blocks"):
        if stated.get(key) and not policy.get(key):
            policy[key] = stated[key]
            trace.log("guardrail", added=key, value=stated[key])
    return policy


def scope_limits(policy, question, trace):
    """A signed limit binds only its own placement; a cap across ads exists only when one is stated."""
    if policy.get("shared_caps") and not re.search(r"shared|combined|together|jointly", question, re.I):
        trace.log("guardrail", removed="shared_caps", value=policy.pop("shared_caps"))
    records = data.index("ad_limits", "limit_id")
    for item in policy.get("exclude") or []:
        record = records.get(item.get("source_id")) if isinstance(item, dict) else None
        if record and (item.get("scope_id") != record[0]["scope_id"]):
            item.update(scope_id=record[0]["scope_id"], ad_id=record[0]["ad_id"])
            trace.log("guardrail", narrowed_exclusion=item)
    return policy


def fallback_policy(req, pack):
    """Degraded mode without an API key: only common numeric constraints are recognised."""
    q = req["question"]
    policy = {}
    m = re.search(r"at least (\d+) confirmed outcomes", q, re.I)
    if m:
        policy["min_outcomes"] = int(m.group(1))
    m = re.search(r"shared cap covers (ad_\d+) and (ad_\d+)", q, re.I)
    if m:
        published = [(d, float(a)) for d, a in
                     re.findall(r"published and effective on (\d{4}-\d\d-\d\d) (?:was|is) \$(\d+(?:\.\d+)?)", q)
                     if d <= req["as_of"]]
        if published:
            policy["shared_caps"] = [{"ad_ids": list(m.groups()), "amount_usd": max(published)[1]}]
    terms = re.findall(r"\$(\d+(?:\.\d+)?)(?: per qualifying \w+)? for (ad_\d+)", q)
    if terms and "contribution" in q.lower():
        policy["contribution_by_ad"] = {a: float(v) for v, a in terms}
    price = re.search(r"at least \$(\d+(?:\.\d+)?) of media per arm(?: plus a one-time \$(\d+(?:\.\d+)?))?", q, re.I)
    if price:
        policy["test_prices"] = {"arm_media_usd": float(price[1]), "setup_fee_usd": float(price[2] or 0)}
    if "test_prices" not in policy:
        each = re.search(r"\$(\d+(?:\.\d+)?)(?: of media)?[ -](?:per[ -]arm|for each arm)", q, re.I)
        if each:
            policy["test_prices"] = {"arm_media_usd": float(each[1]), "setup_fee_usd": 0.0}
    signed = {}
    for lim in pack["limits"]:  # oldest first, so later signed terms replace earlier ones
        found = re.search(r"contribution is \$(\d+(?:\.\d+)?)", lim["reason"], re.I)
        if found and lim["effective_on"] <= req["as_of"]:
            signed[lim["ad_id"]] = float(found.group(1))
    if signed:
        policy["contribution_by_ad"] = signed
    if re.search(r"one complete block|full-budget alternatives", q, re.I):
        blocks = []
        for lim in pack["limits"]:
            text = lim["reason"].lower()
            if lim["effective_on"] <= req["as_of"] and ("indivisible" in text or "reservation" in text):
                blocks = [b for b in blocks if (b["ad_id"], b["scope_id"]) != (lim["ad_id"], lim["scope_id"])]
                blocks.append({"ad_id": lim["ad_id"], "scope_id": lim["scope_id"], "price_usd": lim["max_spend_usd"]})
        if blocks:
            policy.update(selection_mode="single_block", blocks=blocks)
    return policy
