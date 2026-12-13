# Token usage and cost

Run finished 2026-12-13 14:08 local time, 500 requests, 1 seconds (most answers were read from the saved cache; a first run with no cache takes roughly 10 to 15 minutes on the free tier). Provider: Google (Gemini API).

| Model | Step | Calls | Answered from cache | Input tokens | Output tokens |
|---|---|---:|---:|---:|---:|
| gemini-3-flash-preview | judge | 10 | 10 | 154,917 | 34,553 |
| gemini-3.5-flash-lite | inspect | 79 | 79 | 211,596 | 32,947 |
| gemini-3.5-flash-lite | judge | 1 | 1 | 3,156 | 254 |
| gemini-3.5-flash-lite | write | 73 | 73 | 199,212 | 41,215 |
| gemini-3.6-flash | write | 19 | 19 | 226,189 | 207,136 |
| gemini-3.8-flash | judge | 7 | 7 | 86,033 | 12,463 |
| gemini-4-hydrogen | write | 20 | 20 | 52,113 | 91,189 |

## Per model

| Model | Calls | Input tokens | Output tokens | Total tokens | List price in / out (USD per 1M) | Estimated cost (USD) |
|---|---:|---:|---:|---:|---:|---:|
| gemini-3-flash-preview | 10 | 154,917 | 34,553 | 189,470 | 0.50 / 3.00 | 0.1811 |
| gemini-3.5-flash-lite | 153 | 413,964 | 74,416 | 488,380 | 0.30 / 2.50 | 0.3102 |
| gemini-3.6-flash | 19 | 226,189 | 207,136 | 433,325 | 0.75 / 3.75 | 0.9464 |
| gemini-3.8-flash | 7 | 86,033 | 12,463 | 98,496 | 0.75 / 3.75 | 0.1113 |
| gemini-4-hydrogen | 20 | 52,113 | 91,189 | 143,302 | 1.50 / 7.50 | 0.7621 |
| **Total** | **209** | **933,216** | **419,757** | **1,352,973** | | **2.3111** |

- Average per request: 2,706 tokens and $0.004622.
- Output tokens include thinking tokens, as the price list does.
- A cached answer keeps the token count of the API call that first produced it, so the table shows the full cost of creating this output.
- The estimate uses list prices. The key is on the free tier, so it is not a bill.
- Evaluator calls are not part of this run. They are listed in `evaluation.md`.
