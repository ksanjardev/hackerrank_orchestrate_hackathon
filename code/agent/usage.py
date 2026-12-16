"""Write evaluation/usage_report.md for the run that produced output.csv."""
from . import config


def write_report(llm, n_requests, output_name, extra=""):
    lines = ["# Token usage and cost", "", f"Run that produced `{output_name}`: {n_requests} requests.", ""]
    if not llm.calls:
        lines += ["No model calls were made (offline fallback mode). This is NOT a submission-quality run."]
    else:
        totals = {}
        for c in llm.calls:
            t = totals.setdefault((c["provider"], c["model"]), [0, 0, 0, 0])
            t[0] += 1
            t[1] += c["input_tokens"]
            t[2] += c["output_tokens"]
            t[3] += c["cached"]
        lines += ["| Provider | Model | Calls | Served from cache | Input tokens | Output tokens | Est. cost (USD) |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        cost_all, known = 0.0, True
        for (prov, model), (calls, tin, tout, hits) in sorted(totals.items()):
            price = config.price_for(model)
            cost = (tin * price[0] + tout * price[1]) / 1e6 if price else None
            known &= cost is not None
            cost_all += cost or 0
            lines.append(f"| {prov} | {model} | {calls} | {hits} | {tin:,} | {tout:,} | "
                         f"{'set PRICE_* env vars' if cost is None else f'{cost:.4f}'} |")
        tin = sum(t[1] for t in totals.values())
        tout = sum(t[2] for t in totals.values())
        n = max(n_requests, 1)
        lines += ["", f"- Total calls: {len(llm.calls):,}",
                  f"- Total tokens: {tin + tout:,} ({tin:,} input, {tout:,} output)",
                  f"- Average tokens per request: {(tin + tout) / n:,.0f}",
                  f"- Estimated total cost: {f'${cost_all:.4f}' if known else 'incomplete, set PRICE_* env vars'}",
                  f"- Estimated cost per request: {f'${cost_all / n:.5f}' if known else 'n/a'}", "",
                  "Cached calls are counted with the tokens of the original request, so totals show what the run "
                  "costs from an empty cache. Prices are list prices per million tokens and ignore discounts."]
    if extra:
        lines += ["", extra]
    config.EVAL_DIR.mkdir(exist_ok=True)
    (config.EVAL_DIR / "usage_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
