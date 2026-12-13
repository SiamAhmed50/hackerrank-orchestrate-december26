"""Evaluate finished plans.

  python code/evaluation/main.py            check output.csv, write evaluation.md (one verdict per scored case)
  python code/evaluation/main.py --samples  compare sample_predictions.csv with the 37 worked plans
  python code/evaluation/main.py --review   also ask a second model to review creative work and wording

The checks re-read the raw tables with their own SQL and their own rules. Nothing is imported from the agent's
decision code, so a mistake there is not repeated here.
"""
import argparse
import collections
import csv
import json
import math
import pathlib
import re
import sqlite3
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, HERE = ROOT / "dataset", pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))
JSON_COLUMNS = ["allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"]
TABLES = ["ads", "case_scopes", "delivery_report", "outcome_reports", "secondary_reports", "ad_limits", "ab_tests", "video_segment_metrics"]
PLACEHOLDER = re.compile(r"^(Operational dashboard|Provisional browser-session|Dashboard placeholder|planning attribution)")


def rows_of(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def f2(x):
    return None if x in (None, "") else float(x)


def close(a, b, tol=0.011):
    return (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= tol)


class Data:
    def __init__(self):
        self.t = {}
        for name in TABLES:
            con = sqlite3.connect(f"file:{(DATA / (name + '.sqlite')).as_posix()}?mode=ro", uri=True)
            con.row_factory = sqlite3.Row
            self.t[name] = [dict(r) for r in con.execute(f"select * from {name}")]
            con.close()
        self.published = {}  # record id -> publication date (None = undated record)
        for name, key, date in [("ads", "ad_id", None), ("case_scopes", "scope_id", None), ("delivery_report", "delivery_id", "delivery_date"),
                                ("outcome_reports", "report_id", "reported_on"), ("secondary_reports", "report_id", "reported_on"),
                                ("ad_limits", "limit_id", "reported_on"), ("ab_tests", "comparison_id", "reported_on"),
                                ("video_segment_metrics", "segment_report_id", "reported_on")]:
            for r in self.t[name]:
                self.published[r[key]] = r[date] if date else None
        for p in (DATA / "campaign_briefs").glob("*.md"):
            for cid in re.findall(r"`(campaign_\w+)`", p.read_text(encoding="utf-8")):
                self.published[cid] = None

    def options(self, req):
        """Recompute every eligible option for a request straight from the tables."""
        day, out = req["as_of"], {}
        scopes = {s["scope_id"]: s for s in self.t["case_scopes"] if s["case_id"] == req["case_id"]}
        for d in self.t["delivery_report"]:
            if d["scope_id"] not in scopes or d["delivery_date"] > day:
                continue
            o = [x for x in self.t["outcome_reports"] if x["delivery_id"] == d["delivery_id"] and x["event"] == req["success_event"]
                 and x["reported_on"] <= day and not PLACEHOLDER.match(x["measurement_definition"] or "")]
            s = [x for x in self.t["secondary_reports"] if x["delivery_id"] == d["delivery_id"] and x["metric"] == req["secondary_metric"] and x["reported_on"] <= day]
            o, s = (sorted(x, key=lambda r: r["reported_on"])[-1] if x else None for x in (o, s))
            k = out.setdefault((d["ad_id"], d["scope_id"]), {"spend": 0.0, "o": [], "s": [], "d": [], "scope": scopes[d["scope_id"]]})
            k["spend"] += d["spend_usd"]
            k["d"].append(d["delivery_id"])
            k["o"].append(o)
            k["s"].append(s)
        for (ad, sid), k in out.items():
            k["n"] = sum(x["count"] for x in k["o"]) if all(x and x["count"] is not None for x in k["o"]) else None
            good = all(x and x["numerator"] is not None and x["denominator"] for x in k["s"])
            k["rate"] = 100 * sum(x["numerator"] for x in k["s"]) / sum(x["denominator"] for x in k["s"]) if good else None
            lim = float(req["secondary_limit_pct"])
            k["ok"] = None if k["rate"] is None else (k["rate"] <= lim + 1e-9 if req["secondary_operator"] == "<=" else k["rate"] >= lim - 1e-9)
            live = [x for x in self.t["ad_limits"] if x["scope_id"] == sid and x["ad_id"] == ad and x["reported_on"] <= day and x["effective_on"] <= day]
            k["limit"] = max(live, key=lambda x: (x["effective_on"], x["reported_on"])) if live else None
        return out


# --------------------------------------------------------------------------- per-case checks
class Review:
    def __init__(self):
        self.steps = {"Evidence": [], "Reasoning": [], "Decision": []}
        self.fails = []

    def check(self, step, ok, good, bad):
        self.steps[step].append((ok, good if ok else bad))
        if not ok:
            self.fails.append(f"{step}: {bad}")


def review_case(db, req, row, trace):
    rv, day, q = Review(), req["as_of"], req["question"]
    try:
        cell = {c: json.loads(row[c]) for c in JSON_COLUMNS}
        assert all(isinstance(v, list) and all(isinstance(i, dict) for i in v) for v in cell.values())
    except (ValueError, AssertionError):
        rv.check("Decision", False, "", "a JSON column is not an array of objects")
        return rv
    opts = db.options(req)
    elig = {k: v for k, v in opts.items() if v["scope"]["eligible"]}
    alloc = [(a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"])) for a in cell["allocations_json"]]
    refs = [r["source_id"] for r in cell["evidence_refs_json"]]

    # ---- evidence
    unknown = [r for r in refs if r not in db.published and r != req["case_id"]]
    late = [r for r in refs if (db.published.get(r) or "") > day]
    rv.check("Evidence", not unknown, f"{len(refs)} cited records exist", "unknown source " + ", ".join(unknown))
    rv.check("Evidence", not late, f"nothing dated after {day}", "cites records after the cutoff: " + ", ".join(late))
    need = {req["campaign_id"]}
    for ad, sid, _ in alloc:
        k = opts.get((ad, sid))
        if k:
            need |= {sid, *k["d"], *(x["report_id"] for x in k["o"] + k["s"] if x)} | ({k["limit"]["limit_id"]} if k["limit"] else set())
    missing = need - set(refs)
    rv.check("Evidence", not missing, "brief, scope, delivery, outcome, secondary and limit records cited for every funded option", "missing " + ", ".join(sorted(missing)))

    # ---- reasoning: metrics
    bad, seen = [], set()
    for m in cell["decision_metrics_json"]:
        key = (m["ad_variant_id"], m["scope"]["scope_id"])
        seen.add(key)
        k = opts.get(key)
        if not k:
            bad.append(f"{key[0]} has no delivery in {key[1]}")
            continue
        p, s = m["primary"], m["secondary"]
        if p["status"] not in ("projected",):
            want = {"cost_per_outcome": k["spend"] / k["n"] if k["n"] else None, "max_confirmed_outcomes": k["n"]}.get(p["name"], "net")
            if want == "net":
                if k["n"] is not None and m.get("value_per_outcome_usd") is not None:
                    want = k["n"] * m["value_per_outcome_usd"] - k["spend"]
                    tol = 0.01 * k["n"] + 0.02  # value per outcome is itself rounded to cents
                else:
                    want, tol = None, 0.02
            else:
                tol = 0.011
            if not close(p["value"], None if want is None else want, tol):
                bad.append(f"{key[0]} primary {p['value']} but tables give {want}")
            if p["value"] is None and p["status"] == "confirmed":
                bad.append(f"{key[0]} primary is confirmed without a value")
        if not close(s["value"], k["rate"]):
            bad.append(f"{key[0]} secondary {s['value']} but tables give {k['rate']}")
        if s["meets_limit"] != k["ok"] and "worst_pct" not in s:
            bad.append(f"{key[0]} meets_limit {s['meets_limit']} but tables give {k['ok']}")
    rv.check("Reasoning", not bad, f"{len(seen)} metric rows recomputed from raw tables and equal", "; ".join(bad))
    lost = set(elig) - seen
    rv.check("Reasoning", not lost, "every eligible option reported", "no metrics for " + ", ".join(a for a, _ in lost))

    # ---- reasoning: comparisons
    tests = collections.defaultdict(lambda: collections.defaultdict(list))
    own = {d for k in opts.values() for d in k["d"]}
    for a in db.t["ab_tests"]:
        if a["delivery_id"] in own and a["reported_on"] <= day:
            tests[a["comparison_id"]][a["arm_id"]].append(a["delivery_id"])
    done = {c["comparison_id"]: c for c in cell["comparisons_json"] if c["status"] == "analyzed"}
    bad = []
    if set(done) != set(tests):
        bad.append(f"recorded tests {sorted(tests)} but plan analyzes {sorted(done)}")
    for cid, c in done.items():
        if sorted(c["arms"]) != sorted(tests.get(cid, {})):
            bad.append(f"{cid} arm IDs differ from the record")
        for arm, dels in tests.get(cid, {}).items():
            for d in dels:
                if d not in c["finding"]:
                    bad.append(f"{cid} {arm} does not name {d}")
        if not c["varied"] or not c["held_fixed"]:
            bad.append(f"{cid} does not say what varied and what was held")
        if len(c["varied"]) > 1 and "only recorded difference" in c["finding"]:
            bad.append(f"{cid} credits one element although several changed")
    rv.check("Reasoning", not bad, f"recorded A/B test {', '.join(done)} analyzed by arm" if done else "no recorded A/B test to analyze", "; ".join(bad))

    prop, bad = [c for c in cell["comparisons_json"] if c["status"] == "proposed"], []
    for c in prop:
        if c["comparison_id"] is not None or len(c["arms"]) != 2 or len(set(c["arms"])) != 2:
            bad.append("proposed test needs a null ID and two different arms")
        if len(c["varied"]) != 1 or len(c["held_fixed"]) < 3 or not c.get("decision_rule"):
            bad.append("proposed test must vary one thing, hold the rest and state a switch rule")
        if f"{float(req['secondary_limit_pct']):g}%" not in c.get("decision_rule", ""):
            bad.append("switch rule does not repeat the secondary limit")
        if "estimated_cost_usd" in c and c["fits_budget"] != (c["estimated_cost_usd"] <= float(row["unallocated_budget_usd"]) + 1e-9):
            bad.append("fits_budget does not follow from the money left")
        if "result_on" in c and c["fits_deadline"] is True and c.get("deadline") and c["result_on"] > c["deadline"]:
            bad.append("fits_deadline is wrong")
    asks = re.search(r"A/B (?:test|design|comparison).*\?|one testable creative idea|What would you test|Draft .*test|draft creative question|follow-up edit|clean (?:test|experiment)", q)
    if asks and not prop and not re.search(r"only if the current cohort has a settled count of zero", q) and not done:
        bad.append("the request asks for a test and none is proposed")
    priced = re.search(r"useful comparison requires at least \$(\d+) of media per arm", q)
    if priced and prop:
        fee = re.search(r"one-time \$(\d+) setup fee", q)
        cost = 2 * int(priced[1]) + (int(fee[1]) if fee else 0)
        if prop[0].get("estimated_cost_usd") != cost:
            bad.append(f"test should cost ${cost}")
    if any("one creative element" in c["varied"] for c in prop):
        bad.append("the proposed test does not name the element it changes")
    rv.check("Reasoning", not bad, "proposed test changes one thing and states cost, limit and switch rule" if prop else "no new test needed for this question", "; ".join(bad))

    # ---- reasoning: creative references stay inside what was served
    bad = []
    for c in cell["creative_recommendations_json"]:
        ad = c["ad_variant_id"]
        wins = [(s["segment_start_ms"] / 1000, s["segment_end_ms"] / 1000) for d in own for s in db.t["video_segment_metrics"]
                if s["delivery_id"] == d and any(x["delivery_id"] == d and x["ad_id"] == ad for x in db.t["delivery_report"])]
        for mm, ss in re.findall(r"\b(0\d):(\d\d(?:\.\d+)?)", c.get("reference", "")):  # 00:07.2 style; an on-screen clock such as 11:15 is not a timestamp
            t = int(mm) * 60 + float(ss)
            if wins and not min(a for a, _ in wins) - 0.6 <= t <= max(b for _, b in wins) + 0.6:
                bad.append(f"{ad} reference {mm}:{ss} was not in the served part of the video")
        if ad and ad not in refs:
            bad.append(f"{ad} is changed but its record is not cited")
    if cell["creative_recommendations_json"]:
        rv.check("Reasoning", not bad, "creative details cited and inside the served window", "; ".join(bad))

    # ---- reasoning: wording
    text, names = row["rationale"], {a for a, _, _ in alloc}
    silent = [a for a in names if a not in text]
    rv.check("Reasoning", bool(text) and not silent, "rationale names every funded ad", "rationale does not mention " + ", ".join(silent))
    if trace:
        left_over = [n for n in re.findall(r"\$(\d[\d,]*(?:\.\d+)?)", text) if not _known(n, json.dumps(trace, ensure_ascii=False))]
        rv.check("Reasoning", not left_over, "every dollar figure in the rationale is traceable", "untraceable figures: " + ", ".join(left_over))

    # ---- decision
    budget, left, spent = float(req["budget_usd"]), float(row["unallocated_budget_usd"]), sum(u for *_, u in alloc)
    rv.check("Decision", abs(spent + left - budget) < 0.011 and left >= 0, f"${spent:g} funded + ${left:g} unallocated = ${budget:g} budget", f"${spent:g} + ${left:g} is not ${budget:g}")
    bad, used = [], collections.Counter()
    floor = re.search(r"Require at least (\d+) confirmed outcomes", q)
    block = bool(re.search(r"Book at most one complete block|reservations are full-budget alternatives", q))
    for ad, sid, usd in alloc:
        k = elig.get((ad, sid))
        used[sid] += usd
        if not k:
            bad.append(f"{ad} in {sid} is not an eligible option")
            continue
        m = next((m for m in cell["decision_metrics_json"] if (m["ad_variant_id"], m["scope"]["scope_id"]) == (ad, sid)), {})
        if k["ok"] is not True and not (k["rate"] is None and m.get("secondary", {}).get("worst_pct", 1e9) <= float(req["secondary_limit_pct"])) and m.get("primary", {}).get("status") != "projected":
            bad.append(f"{ad} does not pass the secondary limit")
        if not k["n"]:
            bad.append(f"{ad} has no confirmed outcomes")
        if floor and (k["n"] or 0) < int(floor[1]):
            bad.append(f"{ad} is below the {floor[1]}-outcome minimum")
        if k["limit"] and k["limit"]["max_spend_usd"] is not None and usd > k["limit"]["max_spend_usd"] + 1e-9:
            bad.append(f"{ad} exceeds its ${k['limit']['max_spend_usd']:g} limit")
        if block and k["limit"] and usd != k["limit"]["max_spend_usd"]:
            bad.append(f"{ad} is not a complete block")
    for s in db.t["case_scopes"]:
        if used[s["scope_id"]] and s["max_spend_usd"] is not None and used[s["scope_id"]] > s["max_spend_usd"] + 1e-9:
            bad.append(f"{s['scope_id']} is over its cap")
    shared = [(d, float(v)) for d, v in re.findall(r"shared cap published and effective on (\S+) (?:was|is) \$(\d+(?:\.\d+)?)", q) if d <= day]
    if shared and spent > max(shared)[1] + 1e-9:
        bad.append("over the shared cap")
    if block and len(alloc) > 1:
        bad.append("more than one block booked")
    rv.check("Decision", not bad, "funded options are eligible, settled, inside the secondary limit and inside every cap", "; ".join(bad))

    # ---- decision: nothing better was left behind
    stopped = {}
    for o in (trace or {}).get("3_options_retrieved", []):
        creative = [b for b in o["blocks"] if "creative" in b or "live-mode" in b or "net" in b or "projected" in b or "full block" in b]
        if creative:
            stopped[o["ad"], o["scope"]] = creative[0]
    bad = []
    if not block and "three fixed booking options" not in q and req["objective"] != "net_value":
        good = {k: v for k, v in elig.items() if v["ok"] and v["n"] and not (floor and v["n"] < int(floor[1])) and k not in stopped}
        got = {(a, s): u for a, s, u in alloc}
        for k, v in good.items():
            room = [x for x in (v["scope"]["max_spend_usd"], v["limit"] and v["limit"]["max_spend_usd"]) if x is not None]
            if v["limit"] and v["limit"]["remaining_capacity"] is not None:
                room.append(math.floor(v["limit"]["remaining_capacity"] * v["spend"] / v["n"]))
            spare = min(room + [budget]) - got.get(k, 0)
            if v["scope"]["max_spend_usd"] is not None:
                spare = min(spare, v["scope"]["max_spend_usd"] - used[k[1]])
            worse = [j for j, u in got.items() if j in good and good[j]["spend"] / good[j]["n"] > v["spend"] / v["n"] + 1e-9 and j != k]
            same_scope_worse = [j for j in worse if j[1] == k[1]]
            cap_left = min(left, max(shared)[1] - spent) if shared else left
            if spare > 0.01 and worse or same_scope_worse and min(room + [budget]) - got.get(k, 0) > 0.01:
                bad.append(f"{k[0]} is cheaper than {worse[0][0]} and still has room")
            elif spare > 0.01 and cap_left > 0.01:
                bad.append(f"{k[0]} passes and has ${spare:g} of room while ${left:g} is idle")
    rv.check("Decision", not bad, "no passing option with a lower cost per outcome was skipped", "; ".join(bad))
    if trace and trace.get("4_placement_requirement"):
        v = trace["4_placement_verdicts"]
        wrong = [a for a in names if not (v.get(a) or {}).get("meets")]
        rv.check("Decision", bool(v) and not wrong, "funded creative meets the signed placement requirement", "placement requirement not shown to be met by " + (", ".join(wrong) or "any ad"))
    return rv


def _known(n, text):
    v = float(n.replace(",", ""))
    return any(abs(float(x.replace(",", "")) - v) < 0.006 for x in re.findall(r"\d[\d,]*(?:\.\d+)?", text) if x.replace(",", "").replace(".", "").isdigit())


# --------------------------------------------------------------------------- second-model review
REVIEW_SCHEMA = {"type": "ARRAY", "items": {"type": "OBJECT", "required": ["case_id", "problem", "ok"], "properties": {
    "case_id": {"type": "STRING"}, "problem": {"type": "STRING"}, "ok": {"type": "BOOLEAN"}}}}
REVIEW_PROMPT = """You review finished campaign plans. Budget and metric arithmetic is already checked. For each case judge only this:
1. Does the rationale answer every part of the question, and does it agree with FACTS?
2. Does each creative recommendation follow from the copy or footage in CREATIVES, and is the quoted reference really there?
3. Is the proposed test something that answers the client's question, changing one thing, without contradicting the placement requirement or the creative?
ok = false only for a real error a client would object to. State it in one sentence in `problem`, otherwise "".

CASES
"""


def second_review(reqs, rows, traces, model):
    from agent.llm import LLM
    llm, out, packs = LLM(model, min_gap=4.2), {}, []
    for r in reqs:
        t, row = traces[r["case_id"]], rows[r["case_id"]]
        packs.append({"case_id": r["case_id"], "question": r["question"], "FACTS": t["7_facts_given_to_writer"], "CREATIVES": t["7_creatives_given_to_writer"],
                      "PLACEMENT_REQUIREMENT": t["4_placement_requirement"], "rationale": row["rationale"],
                      "creative_recommendations": json.loads(row["creative_recommendations_json"]),
                      "proposed_tests": [c for c in json.loads(row["comparisons_json"]) if c["status"] == "proposed"]})
    for i in range(0, len(packs), 10):
        g = packs[i:i + 10]
        try:
            for v in llm.json("review", REVIEW_PROMPT + json.dumps(g, ensure_ascii=False), REVIEW_SCHEMA, cases=[p["case_id"] for p in g]):
                out[v["case_id"]] = v
        except Exception as e:  # a missing second opinion must not hide the deterministic verdicts
            print(f"  second review skipped for {g[0]['case_id']}..{g[-1]['case_id']}: {str(e)[:80]}", flush=True)
    return out, llm


# --------------------------------------------------------------------------- reports
def score_samples(db):
    reqs = rows_of(DATA / "sample_marketing_requests.csv")
    want = {r["case_id"]: r for r in rows_of(DATA / "sample_output.csv")}
    got = {r["case_id"]: r for r in rows_of(HERE / "sample_predictions.csv")}
    tally, wrong = collections.Counter(), []
    key = lambda x: (x["ad_variant_id"], x["scope"]["scope_id"])
    for r in reqs:
        c = r["case_id"]
        w, g = ({k: json.loads(s[k]) for k in JSON_COLUMNS} for s in (want[c], got[c]))
        res = {
            "allocation": {key(a): a["allocation_usd"] for a in w["allocations_json"]} == {key(a): a["allocation_usd"] for a in g["allocations_json"]},
            "unallocated": float(want[c]["unallocated_budget_usd"]) == float(got[c]["unallocated_budget_usd"]),
            "analyzed tests": {x["comparison_id"] for x in w["comparisons_json"] if x["status"] == "analyzed"} == {x["comparison_id"] for x in g["comparisons_json"] if x["status"] == "analyzed"},
            "proposed test present/absent": any(x["status"] == "proposed" for x in w["comparisons_json"]) == any(x["status"] == "proposed" for x in g["comparisons_json"]),
            "creative idea present/absent": bool(w["creative_recommendations_json"]) == bool(g["creative_recommendations_json"]),
        }
        mine = {key(m): m for m in g["decision_metrics_json"]}
        res["metrics"] = all(key(m) in mine and close(m["primary"]["value"], mine[key(m)]["primary"]["value"]) and close(m["secondary"]["value"], mine[key(m)]["secondary"]["value"])
                             and m["primary"]["status"] == mine[key(m)]["primary"]["status"] and m["secondary"]["status"] == mine[key(m)]["secondary"]["status"]
                             and m["secondary"]["meets_limit"] == mine[key(m)]["secondary"]["meets_limit"] for m in w["decision_metrics_json"])
        for k, ok in res.items():
            tally[k] += ok
            if not ok:
                wrong.append((c, k))
        rv = review_case(db, r, got[c], None)
        tally["own checks"] += not rv.fails
        wrong += [(c, f) for f in rv.fails]
        tally["checks on the worked plan itself"] += not [f for f in review_case(db, r, want[c], None).fails if f.startswith("Decision")]
    for k, v in tally.items():
        print(f"{k:36s} {v}/{len(reqs)}")
    for w in wrong:
        print("  ", *w)
    return tally, wrong


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--review", action="store_true")
    ap.add_argument("--review-model", default="gemini-3.5-flash-lite")
    args = ap.parse_args()
    db = Data()
    if args.samples:
        score_samples(db)
        return
    reqs = rows_of(DATA / "marketing_requests.csv")
    out = rows_of(ROOT / "output.csv")
    rows = {r["case_id"]: r for r in out}
    raw = (ROOT / "output.csv").read_bytes()
    header = "case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale"
    file_checks = [("header matches the contract", raw.split(b"\n")[0].decode() == header), ("LF line endings", b"\r" not in raw),
                   (f"one record per request ({len(out)} of {len(reqs)})", len(out) == len(reqs) and set(rows) == {r["case_id"] for r in reqs}),
                   ("single-line compact JSON", all("\n" not in r[c] and r[c] == json.dumps(json.loads(r[c]), ensure_ascii=False, separators=(",", ":")) for r in out for c in JSON_COLUMNS))]
    traces = {}
    tf = ROOT / "code" / "traces" / "scored_traces.jsonl"
    if tf.exists():
        traces = {t["case_id"]: t for t in map(json.loads, open(tf, encoding="utf-8"))}
    reviews = {r["case_id"]: review_case(db, r, rows[r["case_id"]], traces.get(r["case_id"])) for r in reqs}
    second, llm = second_review(reqs, rows, traces, args.review_model) if args.review else ({}, None)
    write_report(reqs, rows, reviews, second, file_checks, llm)
    bad = [c for c, v in reviews.items() if v.fails]
    print(f"deterministic checks: {len(reqs) - len(bad)}/{len(reqs)} pass; file checks: {[n for n, ok in file_checks if not ok] or 'all pass'}")
    for c in bad[:60]:
        print("  ", c, reviews[c].fails)
    flagged = [(c, v["problem"]) for c, v in second.items() if not v["ok"]]
    if args.review:
        print(f"second-model review: {len(second) - len(flagged)}/{len(second)} without objection")
        for f in flagged:
            print("  ", *f)


def write_report(reqs, rows, reviews, second, file_checks, llm):
    n_pass = sum(not v.fails for v in reviews.values())
    flagged = sum(not v["ok"] for v in second.values())
    L = ["# Evaluation of the scored run", "",
         f"{len(reqs)} requests. {n_pass} pass every deterministic check, {len(reqs) - n_pass} fail at least one."
         + (f" A second model pass raised an objection on {flagged} of {len(second)} plans; these are marked REVIEW." if second else ""), "",
         "How each case is reviewed:", "",
         "- **Evidence.** Cited records exist, none is dated after `as_of`, and each funded option cites its brief, scope, delivery, outcome, secondary and limit records.",
         "- **Reasoning.** Every metric is recomputed from the raw tables. Recorded A/B tests are analyzed arm by arm. Proposed tests change one thing, give a switch rule, and show cost and timing when the request prices them. Creative timestamps fall inside the part of the video that was served.",
         "- **Decision.** Money adds up to the budget. Funded options are eligible, settled, inside the secondary limit and every cap, and no cheaper passing option was skipped.", "",
         "The evaluator reads the tables with its own code and does not import the agent's decision rules. Placement verdicts and creative text come from a model, so they were also reviewed by sampling (see the solution README).", "",
         "## File checks", ""] + [f"- {'PASS' if ok else 'FAIL'}: {n}" for n, ok in file_checks] + ["", "## Verdict per case", ""]
    if llm:
        tin, tout = (sum(c[k] for c in llm.calls) for k in ("input_tokens", "output_tokens"))
        L.insert(4, f"Second review: {llm.model}, {len(llm.calls)} calls, {tin:,} input and {tout:,} output tokens (evaluation only, not part of the agent run).\n")
    for r in reqs:
        c, v = r["case_id"], reviews[r["case_id"]]
        s = second.get(c)
        verdict = "FAIL" if v.fails else "REVIEW" if s and not s["ok"] else "PASS"
        a = json.loads(rows[c]["allocations_json"])
        plan = ", ".join(f"{x['ad_variant_id']} {x['scope']['scope_id']} ${x['allocation_usd']:g}" for x in a) or "no spend"
        L += [f"### {c}: {verdict}", "", f"Plan: {plan}; ${float(rows[c]['unallocated_budget_usd']):g} unallocated.", ""]
        for step, checks in v.steps.items():
            fails = [t for ok, t in checks if not ok]
            L.append(f"- {step}: " + ("FAIL. " + "; ".join(fails) if fails else "; ".join(t for _, t in checks)) + ".")
        if s and not s["ok"]:
            L.append(f"- Second review: {s['problem']}")
        L.append("")
    (HERE / "evaluation.md").write_text("\n".join(L), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
