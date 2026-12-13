"""Run the campaign agent.

  python code/main.py                 full scored run -> output.csv, traces, usage report
  python code/main.py --samples       the 37 samples  -> code/evaluation/sample_predictions.csv
  python code/main.py --no-model      rules only, no API calls
  python code/main.py --offline       reuse cached model answers, never call the API
"""
import argparse
import csv
import json
import sys
import time

from agent.data import CODE, DATASET, ROOT, Store, read_csv
from agent.llm import LLM, Chain
from agent.output import record
from agent.pipeline import HEADER, Agent
from agent.usage import write_usage

MODEL = "gemini-3.5-flash-lite"  # descriptions and plain wording
# Stronger models, tried in order. The free tier allows 20 calls a day for each, so cases are batched.
JUDGE_MODELS = ["gemini-3-flash-preview", "gemini-3.8-flash", "gemini-4-hydrogen"]  # placement checks: a wrong verdict moves money
IDEA_MODELS = ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.6-flash"]        # creative edits and test designs


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--no-model", action="store_true")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--min-gap", type=float, default=4.2, help="seconds between API calls (free tier allows about 15 a minute)")
    args = ap.parse_args()
    t0 = time.time()
    store = Store()
    llm = None if args.no_model else LLM(args.model, offline=args.offline, min_gap=args.min_gap)
    strong = dict(offline=args.offline, min_gap=args.min_gap * 1.6)
    judge = None if args.no_model else Chain([*JUDGE_MODELS, args.model], **strong)
    ideas = None if args.no_model else Chain([*IDEA_MODELS, args.model], **strong)
    agent = Agent(store, llm, judge, ideas)
    requests = read_csv(DATASET / ("sample_marketing_requests.csv" if args.samples else "marketing_requests.csv"))

    plans = [agent.retrieve(r) for r in requests]
    agent.check_placements(plans)
    for p in plans:
        agent.decide(p)
    agent.explain(plans)
    records = [record(store, p) for p in plans]

    out = CODE / "evaluation" / "sample_predictions.csv" if args.samples else ROOT / "output.csv"
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, HEADER, lineterminator="\n")
        w.writeheader()
        w.writerows(records)
    if not args.samples:
        write_traces(plans, records)
        if llm:
            write_usage([llm, judge, ideas], len(records), time.time() - t0)
    print(f"{len(records)} plans -> {out} in {time.time() - t0:.0f}s; model calls {sum(len(x.calls) for x in (llm, judge, ideas)) if llm else 0}")


REQUEST_KEYS = ("campaign_id", "question", "as_of", "decision_deadline", "budget", "objective", "success_event",
                "secondary_metric", "secondary_operator", "limit", "outcome_value", "incentive")
OPTION_KEYS = ("ad", "scope", "region", "eligible", "spend", "n", "n_status", "cpo", "rate", "sec_n", "sec_d", "sec_status", "meets",
               "scope_cap", "room", "blocks", "deliveries", "outcome_reports", "secondary_reports", "net", "value", "projected",
               "projected_net", "block_price", "bounds", "live_misroutes")


def write_traces(plans, records):
    (CODE / "traces").mkdir(exist_ok=True)
    with open(CODE / "traces" / "scored_traces.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for p, rec in zip(plans, records):
            req = p["req"]
            f.write(json.dumps({
                "case_id": req["case_id"],
                "1_request": {k: req[k] for k in REQUEST_KEYS},
                "2_terms_read_from_request": {k: v for k, v in p["terms"].items() if k != "contribution_from_note"},
                "3_options_retrieved": [{k: r[k] for k in OPTION_KEYS if r.get(k) is not None} |
                                        {"limit_id": r["limit_row"] and r["limit_row"]["limit_id"]} for r in p["rows"]],
                "4_placement_requirement": p["requirement"], "4_placement_verdicts": p["verdicts"],
                "5_comparisons": p["comps"], "5_benchmark": p["bench"], "5_test_slots": p["slots"],
                "6_allocation": [{"ad": r["ad"], "scope": r["scope"], "usd": u} for r, u in p["funded"]], "6_unallocated": p["left"],
                "7_facts_given_to_writer": p["facts"], "7_asked_for": {"creative": p["want_creative"], "test": p["want_test"]},
                "7_creatives_given_to_writer": p["pack"].get("CREATIVES", []),
                "8_writer_answer": p["text"], "8_wording_checks": p["wording_checks"], "9_output": rec}, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
