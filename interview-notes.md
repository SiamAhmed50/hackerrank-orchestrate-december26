# Interview notes: "Are the Campaigns Working?"

Private study notes. Not part of any submission file.

## The one-minute story

Code makes every decision that can be computed. A model is used only where a person would need eyes or words:
describing creatives, checking a signed placement requirement, suggesting an edit, and wording the explanation.
So the budget split is repeatable and checkable, and the model cannot change a number.

## Final numbers (run of 13 Dec 2026)

| What | Result |
| --- | --- |
| Sample plans: allocation, unallocated, metrics, A/B tests found | 37 of 37 each |
| Sample plans: test proposed and creative idea given exactly where the worked plan has one | 37 of 37 each |
| Scored plans passing every deterministic evaluator check | 500 of 500 |
| Scored cases with a signed placement requirement (model verdict decides which ad may run) | 64 |
| Scored plans with a creative recommendation / a proposed test | 116 / 171 |
| Rationales where the model text was rejected and the deterministic text used | 1 (case_323, a number not in the facts) |
| Second-model review of all 500 plans (evaluator, `--review`) | 499 without objection, 1 flagged (case_397, read by hand: the plan is right) |
| Model calls, tokens | 209 calls, about 1.35 million tokens |
| Estimated cost at list price | about $2.31 in total, $0.0046 per request (free tier, so not billed) |

The sample score compares structure and numbers. Nobody outside can tell us how the hidden grader scores wording, so text quality is **not verified** by a score.

## Decisions

### 1. Hybrid design in Python
- **Chosen by the participant:** option B, "Hybrid, Python".
- **Participant's reason (picked by the participant on 13 Dec 2026 from offered options; say it in your own words in the interview):** Budget and numbers are computed in code, so the same result comes every time and I can check it. The model only looks at images and video and writes.
- **Confirmed by the participant:** deadline 6:30 PM Bangladesh time, 13 Dec 2026. Gemini stays on the free tier.
- **Rejected:** A, rules only (cannot look at images or videos, stiff text). C, model decides everything (500 chances of a wrong number, hard to check, more tokens).
- **Evidence:** the rules alone reproduce 37 of 37 sample allocations and all 270 sample metric rows.

### 2. The allocation rule
Keep options that are eligible, settled at `as_of`, and inside the secondary limit. Rank by cost per qualifying outcome (or net value per ad dollar). Fill up to the scope cap, ad cap and budget. Leave the rest unallocated.
We switched parts off one at a time on the samples to see that each is needed.

| Rule switched off | Sample plans that break (of 37) |
| --- | ---: |
| Eligibility | 30 |
| Scope cap | 30 |
| Secondary limit | 29 |
| Pending treated as a pass | 7 |
| Ad limits | 6 |
| Cutoff date | 6 |
| Only the best ad per scope | 3 |
| `remaining_capacity` | 0 (samples do not test it) |

### 3. The model never does arithmetic
Code writes a list of facts. The model words them. Code then checks the wording: numbers must be in the facts, funded ads must be named, a passing ad must not be called failing, a settled ad must not be called pending. A bad answer is asked for once more, then replaced by the deterministic text.

### 4. Only the served part of a video counts
`video_segment_metrics` shows which seconds were played. Example: the same Samsung video is served as 0 to 5.2 s in one ad and 7.8 to 12 s in another, so one shows "SAMSUNG presents" and the other shows the Quick Share screen.

### 5. Placement checks: three attempts, and what each taught
1. Small model, text descriptions only: in the first 17 cases it rejected both ads twice (case_61, case_162) because the requirement is a paraphrase, not a quote.
2. Small model with the real clip attached: better, but in case_61 its reason contradicted its own verdict, and it missed the JBL side-on framing.
3. Stronger model, real clip, plus a second look when every ad is rejected: 62 of 64 cases end with exactly one ad allowed. The two others are intended: case_638 (the crop removes the wrong address, both captions allowed) and case_639 (full image shows the wrong address, nothing can run).
- **Why it matters:** a wrong verdict moves the whole budget to the wrong ad.

### 6. For a test, the model gives the idea and code writes the rule
The first version let the model write the decision rule. It produced vague rules. Now the model proposes one change, and code writes the switch rule (primary metric and exact secondary limit), the audience and placement held fixed, the cost, the budget fit and the result date.

### 7. Contaminated A/B tests
If one arm also received deliveries from an ineligible audience, we name those deliveries, do not pool them and do not credit the edit. We propose a clean rerun (cases 52, 219, 541, 596).

### 8. Benchmarks
Past and peer extracts are compared on event, window length, region, audience and placement. Even a clean match only supports an engagement reference, never spend.

### 9. Free-tier quota shaped the design
Each stronger model allows about 20 calls a day on the free tier. So cases are batched (4 placement cases or 10 creative cases per call), models are tried in order, and every answer is saved on disk. During development the quota of three models ran out. The final creative ideas were written mostly by `gemini-3.6-flash`, with 20 repairs by `gemini-4-hydrogen`.

### 10. A second model reviews the finished plans
The evaluator's `--review` pass found three real wording errors that the number checks could not see: a mistyped delivery ID (case_133), a test arm naming an ad from another campaign (case_386), and a test placed in a market that is not eligible (case_427). We did not patch those rows. We added three code checks (unknown IDs, ineligible market in a test) and reran, and the errors went away.

### 11. Same input, same file
Two runs gave different text for two cases. Cause: a Python `set` was looped over when building the "fix this" message, so the message order changed between runs and a different saved answer was picked. Sorting fixed it. Three runs with different hash seeds now give the same `output.csv`.

## Likely questions

- **Why leave money unallocated?** When every passing option is at its cap, or no option passes, more spend would break a client rule. Four scored cases get no spend: case_429 (both ads miss the audited routing floor), case_470 (both bookings lose money), case_513 (one ad misses the 8% limit, the other shows the wrong drink for the placement) and case_639 (the uncropped image shows another store's address).
- **How do you avoid using the future?** Every lookup filters on `reported_on <= as_of`. Limits also need `effective_on <= as_of`. The evaluator checks cited dates again with separate code.
- **How do you handle pending results?** Pending is neither good nor bad. It blocks spend unless the request gives a fixed cohort, so that even the worst case can be computed (case_642 passes at 2%, case_643 fails at 3%).
- **How do you know the evaluator is not just agreeing with the agent?** It reads the tables with its own SQL and rules and imports nothing from the agent's decision code. It also checks the worked sample plans, and all 37 pass its decision checks.
- **What is not deterministic?** Wording, creative ideas and the 64 placement verdicts. Everything else is the same on every run.

## Known limits

- Special terms are read by patterns written for these requests. A new phrasing would need a new pattern.
- `remaining_capacity` is not confirmed by any sample.
- Placement verdicts come from a model. Nine creatives were checked by eye (below), the rest were read as text only.
- Creative ideas were read for a sample of about 25 cases, not all 171.
- Which strong model answers depends on that day's quota, so a rerun on another day can word things differently.

## Checked by eye against real frames (Verified)

Samsung ad_195, JBL ad_200 and ad_201, Stripe ad_204 and ad_205, Cursor ad_206 and ad_207, Amazon ad_220, and the Amul storefront image (the wrong address is below the signed 76% crop line).
