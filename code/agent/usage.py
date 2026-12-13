"""Token and cost report for the run that produced output.csv."""
import collections
import datetime as dt

from .data import CODE

# USD per million tokens (input, output), copied from the provider's price page. Missing = not verified.
PRICES = {"gemini-3.5-flash-lite": (0.30, 2.50), "gemini-4-hydrogen": (1.50, 7.50),
          "gemini-3-flash-preview": (0.50, 3.00), "gemini-3.8-flash": (0.75, 3.75), "gemini-3.6-flash": (0.75, 3.75)}  # ai.google.dev/gemini-api/docs/pricing, read 13 Dec 2026


def write_usage(llms, n_requests, seconds):
    by = collections.defaultdict(lambda: [0, 0, 0, 0])
    for llm in llms:
        for c in llm.calls:
            for key in ((c["model"], c["purpose"]), (c["model"], "")):
                for i, v in enumerate((1, c["from_cache"], c["input_tokens"], c["output_tokens"])):
                    by[key][i] += v
    models = sorted({m for m, _ in by})
    tot = [sum(by[m, ""][i] for m in models) for i in range(4)]

    def cost(m):
        price = PRICES.get(m)
        return None if price is None else by[m, ""][2] / 1e6 * price[0] + by[m, ""][3] / 1e6 * price[1]

    costs = {m: cost(m) for m in models}
    lines = ["# Token usage and cost", "",
             f"Run finished {dt.datetime.now():%Y-%m-%d %H:%M} local time, {n_requests} requests, {seconds:.0f} seconds"
             + (" (most answers were read from the saved cache; a first run with no cache takes roughly 10 to 15 minutes on the free tier)" if seconds < 120 and n_requests > 100 else "")
             + ". Provider: Google (Gemini API).", "",
             "| Model | Step | Calls | Answered from cache | Input tokens | Output tokens |", "|---|---|---:|---:|---:|---:|"]
    lines += [f"| {m} | {p} | {b[0]} | {b[1]} | {b[2]:,} | {b[3]:,} |" for (m, p), b in sorted(by.items()) if p]
    lines += ["", "## Per model", "", "| Model | Calls | Input tokens | Output tokens | Total tokens | List price in / out (USD per 1M) | Estimated cost (USD) |", "|---|---:|---:|---:|---:|---:|---:|"]
    for m in models:
        b, price = by[m, ""], PRICES.get(m)
        lines.append(f"| {m} | {b[0]} | {b[2]:,} | {b[3]:,} | {b[2] + b[3]:,} | " + (f"{price[0]:.2f} / {price[1]:.2f} | {costs[m]:.4f} |" if price else "not verified | not estimated |"))
    known = sum(c for c in costs.values() if c is not None)
    lines += [f"| **Total** | **{tot[0]}** | **{tot[2]:,}** | **{tot[3]:,}** | **{tot[2] + tot[3]:,}** | | **{known:.4f}** |", "",
              f"- Average per request: {(tot[2] + tot[3]) / n_requests:,.0f} tokens and ${known / n_requests:.6f}.",
              "- Output tokens include thinking tokens, as the price list does.",
              "- A cached answer keeps the token count of the API call that first produced it, so the table shows the full cost of creating this output.",
              "- The estimate uses list prices. The key is on the free tier, so it is not a bill.",
              "- Evaluator calls are not part of this run. They are listed in `evaluation.md`."]
    (CODE / "evaluation" / "usage_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
