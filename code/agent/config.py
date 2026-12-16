"""Paths and environment configuration. Secrets come from the environment or a local .env file."""
import os
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parents[1]


def _find_dataset():
    """Works in the repository layout and when code.zip is extracted on its own."""
    if os.environ.get("DATASET_DIR"):
        return Path(os.environ["DATASET_DIR"]).resolve()
    for base in (CODE_DIR.parent, Path.cwd(), CODE_DIR):
        if (base / "dataset" / "marketing_requests.csv").is_file():
            return (base / "dataset").resolve()
    return CODE_DIR.parent / "dataset"


DATASET = _find_dataset()
ROOT = DATASET.parent
CACHE = CODE_DIR / ".cache"
TRACES = CODE_DIR / "traces"
PROMPTS = CODE_DIR / "prompts"
EVAL_DIR = CODE_DIR / "evaluation"


def is_scored_run(requests_path):
    return Path(requests_path).resolve() == (DATASET / "marketing_requests.csv").resolve()


def use_traces_for(requests_path):
    """Only the scored file writes to code/traces (which is zipped); other runs stay in the cache."""
    global TRACES
    TRACES = CODE_DIR / "traces" if is_scored_run(requests_path) else CACHE / "other_traces"


def load_env():
    """Read KEY=VALUE lines from .env (repo root or code/) without overriding real env vars."""
    for path in (ROOT / ".env", CODE_DIR / ".env"):
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


# USD per million tokens (input, output). Override with PRICE_IN_PER_MTOK / PRICE_OUT_PER_MTOK.
PRICES = {"claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}


def price_for(model):
    pin, pout = os.environ.get("PRICE_IN_PER_MTOK"), os.environ.get("PRICE_OUT_PER_MTOK")
    if pin and pout:
        return float(pin), float(pout)
    return PRICES.get(model)
