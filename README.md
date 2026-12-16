# Campaign budget agent

## Setup (from the repository root, Python 3.10+)

    pip install -r code/requirements.txt

Copy `code/.env.example` to `.env` in the repository root and add an API key.

## Reproduce output.csv (one command, from the repository root)

    python code/main.py

If you extracted `code.zip` on its own, put `dataset/` beside the files (or set `DATASET_DIR`) and run
`python main.py`.

## Run

    python code/main.py                      # writes output.csv, code/traces/, evaluation/usage_report.md
    python code/evaluation/main.py           # writes code/evaluation/evaluation.md (no model calls)
    python code/evaluation/main.py --judge   # adds the model review (needs an API key)

Smoke test and sample validation:

    python code/main.py --requests dataset/sample_marketing_requests.csv --out sample_run.csv
    python code/evaluation/main.py --requests dataset/sample_marketing_requests.csv --output sample_run.csv --report sample_eval.md

Only a full run on the scored file writes `code/traces/` and `usage_report.md`; sample, `--limit` and
`--case` runs do not touch them, and `--limit`/`--case` write `partial_output.csv`.
`--offline` runs without any model call. It is for checking the plumbing, not for submission.

Package: `python code/package.py` (also builds `chat_transcript.zip` once `agent-trace/<tool>/` holds
your exported sessions).

## How it works

1. **Tools** (`agent/data.py`): brief, scopes, limits, deliveries, outcome and secondary reports, A/B
   tests and video segments, all filtered to `as_of`. Signed or final reviews outrank dashboard or
   provisional snapshots.
2. **Metrics** (`agent/metrics.py`): pooled spend, outcomes and secondary rate per ad and scope. A missing
   or unsettled report is never treated as zero.
3. **Planner** (`agent/policy.py`, `prompts/interpret.md`): a model reads the request, brief, signed
   limit reasons and report definitions. It may call `inspect_creative` (up to 2 rounds) and returns a
   structured policy: exclusions, shared caps, minimum outcomes, indivisible blocks, fixed options,
   contribution terms, test design, creative recommendation.
   A self-check then asks once more for a requested test or creative recommendation that is missing.
4. **Creative inspection** (`agent/creative.py`): a vision model sees the image, or frames sampled only
   inside the video windows that actually played.
5. **Solver** (`agent/solver.py`): deterministic allocation by efficiency under scope, ad and shared caps,
   capacity, budget and the secondary limit. Guardrails restore explicit numeric constraints if the model
   omits them.
6. **Rationale** (`agent/rationale.py`): model-written, rejected if it contains a number not in the
   retrieved facts; falls back to a template.

## Comparisons

Completed tests reported by `as_of` are recomputed arm by arm from the delivery and report tables. The
planner adds what the test can and cannot isolate. Proposed tests get cost, budget fit and result date
computed in code from the stated prices and durations.

## Evaluator

`evaluation/main.py` reads each trace and output row and checks evidence (retrieved, exists, before
cutoff), reasoning (recomputed with separate SQL) and decision (eligibility, caps, budget, secondary
limit, money left idle while a supported placement had room). `--judge` adds a claim-support review in a
separate model call. Verdicts are PASS, REVIEW or FAIL per case.

## Model cost

Default model for every step (planner, vision, rationale and judge): `claude-haiku-5-5`, at $0.10 / $0.50 per
million input / output tokens for prompts up to 100,000 tokens. Set `LLM_MODEL` or `LLM_SMALL_MODEL` to change
it; `LLM_EFFORT` applies to Sonnet and Opus only. The measured totals for the submitted run are in
`evaluation/usage_report.md`.

## Limits and nondeterminism

- Model output can vary between runs. Replies are cached in `code/.cache/`, so a rerun on the same
  machine reproduces the same CSV. The cache is not shipped in `code.zip`, so a run on another machine
  needs its own API key and may word rationales or recommendations differently.
- Allocations follow historical efficiency; there is no uncertainty model for small samples.
- The judge is a model and can miss unsupported claims. PASS does not prove a plan is optimal.
