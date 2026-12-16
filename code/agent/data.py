"""Read-only retrieval tools over the challenge data. Every query respects the `as_of` cutoff."""
import csv
import sqlite3
from functools import lru_cache

from . import config

DATABASES = ["case_scopes", "ad_limits", "ads", "delivery_report", "outcome_reports",
             "secondary_reports", "ab_tests", "video_segment_metrics"]
TABLES = {"ads": "ads", "case_scopes": "case_scopes", "ad_limits": "ad_limits",
          "delivery_report": "delivery_report", "outcome_reports": "outcome_reports",
          "secondary_reports": "secondary_reports", "ab_tests": "ab_tests",
          "video_segment_metrics": "video_segment_metrics"}


@lru_cache(maxsize=None)
def table(name):
    """Load one table into memory once; safe to share between worker threads."""
    path = (config.DATASET / f"{name}.sqlite").resolve()
    con = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f'SELECT * FROM "{TABLES[name]}"')]
    con.close()
    return rows


@lru_cache(maxsize=None)
def index(name, key):
    out = {}
    for row in table(name):
        out.setdefault(row[key], []).append(row)
    return out


def load_requests(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ad(ad_id):
    rows = index("ads", "ad_id").get(ad_id)
    return rows[0] if rows else None


def get_brief(campaign_id):
    for path in sorted((config.DATASET / "campaign_briefs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if f"`{campaign_id}`" in text:
            return {"file": path.name, "text": text}
    return {"file": None, "text": ""}


def get_scopes(case_id):
    return index("case_scopes", "case_id").get(case_id, [])


def get_deliveries(scope_id, as_of):
    return [d for d in index("delivery_report", "scope_id").get(scope_id, []) if d["delivery_date"] <= as_of]


def get_limits(scope_id, as_of):
    """All limit records published by the cutoff, oldest first."""
    rows = [r for r in index("ad_limits", "scope_id").get(scope_id, []) if r["reported_on"] <= as_of]
    return sorted(rows, key=lambda r: (r["effective_on"], r["reported_on"], r["limit_id"]))


def current_limits(scope_id, as_of):
    """Latest limit per ad that is already in effect. Later ones supersede earlier ones."""
    return {r["ad_id"]: r for r in get_limits(scope_id, as_of) if r["effective_on"] <= as_of}


def _authority(row):
    """Signed or final reviews outrank provisional and operational dashboard snapshots."""
    text = (row.get("measurement_definition") or "").lower()
    if any(w in text for w in ("operational dashboard", "provisional", "placeholder", "planning deck",
                               "still open", "pending")):
        return 0
    if any(w in text for w in ("signed", "final", "reconcil")):
        return 2
    return 1


def get_outcome(delivery_id, event, as_of):
    rows = [r for r in index("outcome_reports", "delivery_id").get(delivery_id, [])
            if r["event"] == event and r["reported_on"] <= as_of]
    if not rows:
        return None
    return max(rows, key=lambda r: (_authority(r), r["reported_on"], r["report_id"]))


def get_funnel(delivery_id, as_of):
    latest = {}
    for r in sorted(index("outcome_reports", "delivery_id").get(delivery_id, []), key=lambda r: r["reported_on"]):
        if r["reported_on"] <= as_of and r["stage"] == "funnel":
            latest[r["event"]] = r
    return list(latest.values())


def get_secondary(delivery_id, metric, as_of):
    rows = [r for r in index("secondary_reports", "delivery_id").get(delivery_id, [])
            if r["metric"] == metric and r["reported_on"] <= as_of]
    return max(rows, key=lambda r: (r["reported_on"], r["report_id"])) if rows else None


def get_segments(delivery_id, as_of):
    rows = [r for r in index("video_segment_metrics", "delivery_id").get(delivery_id, [])
            if r["reported_on"] <= as_of]
    return sorted(rows, key=lambda r: (r["segment_start_ms"], r["segment_end_ms"]))


def get_ab_tests(delivery_ids, as_of):
    """Completed comparisons (reported by the cutoff) that include any of these deliveries."""
    wanted = set(delivery_ids)
    grouped = index("ab_tests", "comparison_id")
    return {cid: rows for cid, rows in grouped.items()
            if any(r["delivery_id"] in wanted for r in rows)
            and all(r["reported_on"] <= as_of for r in rows)}
