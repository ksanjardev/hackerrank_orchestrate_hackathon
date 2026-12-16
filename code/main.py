"""Entry point. Run from the repository root:  python code/main.py"""
import argparse
import csv
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from agent import config, data, pipeline, usage
from agent.llm import LLM


def main():
    ap = argparse.ArgumentParser(description="Campaign budget agent")
    ap.add_argument("--requests", default=str(config.DATASET / "marketing_requests.csv"))
    ap.add_argument("--out", default=str(config.ROOT / "output.csv"))
    ap.add_argument("--limit", type=int, help="process only the first N requests (smoke test)")
    ap.add_argument("--case", action="append", help="process specific case_id(s)")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--offline", action="store_true", help="no model calls (degraded, for plumbing checks)")
    args = ap.parse_args()
    if (args.case or args.limit) and args.out == str(config.ROOT / "output.csv"):
        args.out = str(config.ROOT / "partial_output.csv")

    llm = LLM()
    if args.offline:
        llm.provider = "none"
    elif not llm.available:
        sys.exit("No API key found. Set ANTHROPIC_API_KEY or OPENAI_API_KEY in .env, or pass --offline.")

    requests = data.load_requests(args.requests)
    if args.case:
        requests = [r for r in requests if r["case_id"] in args.case]
    if args.limit:
        requests = requests[:args.limit]
    config.use_traces_for(args.requests)
    scored = config.is_scored_run(args.requests) and not (args.case or args.limit)
    for name in data.DATABASES:  # load once before threads start
        data.table(name)

    rows, failed = {}, []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(pipeline.run_case, r, llm): r["case_id"] for r in requests}
        for i, fut in enumerate(as_completed(futures), 1):
            cid = futures[fut]
            try:
                rows[cid] = fut.result()
            except Exception as exc:  # report every failure; never write guessed rows
                failed.append((cid, f"{type(exc).__name__}: {exc}"))
            if i % 25 == 0 or i == len(futures):
                print(f"{i}/{len(futures)} done, {len(failed)} failed", flush=True)

    if failed:
        for cid, err in failed[:10]:
            print(f"FAILED {cid}: {err}", file=sys.stderr)
        sys.exit(f"{len(failed)} case(s) failed. Fix the cause and rerun; finished model calls are cached.")

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=pipeline.COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[r["case_id"]] for r in requests)
    if llm.calls:
        tin = sum(c["input_tokens"] for c in llm.calls)
        tout = sum(c["output_tokens"] for c in llm.calls)
        costs = [(c, config.price_for(c["model"])) for c in llm.calls]
        total = sum((c["input_tokens"] * p[0] + c["output_tokens"] * p[1]) / 1e6 for c, p in costs if p)
        print(f"Model calls: {len(llm.calls)}, {tin:,} input and {tout:,} output tokens"
              + (f", est. ${total:.4f}" if all(p for _, p in costs) else ""))
    if scored:
        usage.write_report(llm, len(requests), Path(args.out).name)
    else:
        print("Partial or sample run: usage_report.md left unchanged.")
    print(f"Wrote {args.out} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
