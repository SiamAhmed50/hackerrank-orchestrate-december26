"""Read-only access to the dataset. Every lookup is limited to what was visible at `as_of`."""
import collections
import csv
import json
import pathlib
import sqlite3

CODE = pathlib.Path(__file__).resolve().parents[1]  # this folder, whatever it is called
ROOT = CODE.parent                                  # the checkout that holds dataset/
DATASET = ROOT / "dataset"


def _rows(name):
    con = sqlite3.connect(f"file:{(DATASET / (name + '.sqlite')).as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    out = [dict(r) for r in con.execute(f"SELECT * FROM {name}")]
    con.close()
    return out


def _group(rows, *keys):
    out = collections.defaultdict(list)
    for r in rows:
        out[r[keys[0]] if len(keys) == 1 else tuple(r[k] for k in keys)].append(r)
    return out


def num(x):
    """'' -> None, '10.0' -> 10, '0.55' -> 0.55"""
    if x in (None, ""):
        return None
    f = float(x)
    return int(f) if f == int(f) else f


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# These outcome rows are explained in the table itself as NOT the signed qualifying result.
NOT_SIGNED = ("Operational dashboard", "Provisional browser-session", "Dashboard placeholder", "planning attribution")


class Store:
    def __init__(self):
        self.scopes = {s["scope_id"]: s for s in _rows("case_scopes")}
        self.case_scopes = _group([s for s in self.scopes.values() if s["case_id"]], "case_id")
        self.ads = {a["ad_id"]: a for a in _rows("ads")}
        self.deliveries = {d["delivery_id"]: d for d in _rows("delivery_report")}
        self.by_scope = _group(self.deliveries.values(), "scope_id")
        self.outcomes = _group(_rows("outcome_reports"), "delivery_id")
        self.secondary = _group(_rows("secondary_reports"), "delivery_id")
        self.limits = _group(_rows("ad_limits"), "scope_id", "ad_id")
        self.segments = _group(_rows("video_segment_metrics"), "delivery_id")
        ab = _rows("ab_tests")
        self.ab_by_delivery = _group(ab, "delivery_id")
        self.ab_by_test = _group(ab, "comparison_id")
        self.briefs = {}
        for p in sorted((DATASET / "campaign_briefs").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            cid = text.split("**Campaign ID** `")[1].split("`")[0]
            self.briefs[cid] = text

    # ---- cutoff-aware lookups -------------------------------------------------
    def scope_deliveries(self, scope_id, as_of):
        return [d for d in self.by_scope.get(scope_id, []) if d["delivery_date"] <= as_of]

    def outcome(self, delivery_id, event, as_of):
        rows = [r for r in self.outcomes.get(delivery_id, [])
                if r["event"] == event and r["reported_on"] <= as_of
                and not (r["measurement_definition"] or "").startswith(NOT_SIGNED)]
        return max(rows, key=lambda r: r["reported_on"]) if rows else None

    def secondary_report(self, delivery_id, metric, as_of):
        rows = [r for r in self.secondary.get(delivery_id, [])
                if r["metric"] == metric and r["reported_on"] <= as_of]
        return max(rows, key=lambda r: r["reported_on"]) if rows else None

    def limit(self, scope_id, ad_id, as_of):
        """The newest limit that was both published and in effect at the cutoff."""
        rows = [r for r in self.limits.get((scope_id, ad_id), [])
                if r["reported_on"] <= as_of and r["effective_on"] <= as_of]
        return max(rows, key=lambda r: (r["effective_on"], r["reported_on"])) if rows else None

    def served_window(self, delivery_id):
        seg = self.segments.get(delivery_id)
        if not seg:
            return None
        return min(s["segment_start_ms"] for s in seg), max(s["segment_end_ms"] for s in seg)


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
