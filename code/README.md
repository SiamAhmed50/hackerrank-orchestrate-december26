# Campaign allocation agent

The agent reads each client request, finds the evidence that was visible at the request's cutoff date, splits the budget,
and explains the plan. It writes one record per request to `output.csv` at the repository root.

**Design in one line:** code makes every decision that can be computed, and a model does only what needs eyes or words
(looking at creatives, checking a signed placement requirement, suggesting an edit, writing the explanation).

## Run it

Needs Python 3.10 or newer. There is nothing to install: only the standard library is used.
Put this folder at `code/` in the challenge checkout, beside the supplied `dataset/` (unzip `code.zip` into `code/`).

1. Set `GEMINI_API_KEY` in your environment. The key is read from there and is never printed or saved.
2. From the repository root run:

```
python code/main.py
```

That one command writes `output.csv`, `code/traces/scored_traces.jsonl` and `code/evaluation/usage_report.md`.

| Command | What it does |
| --- | --- |
| `python code/main.py --samples` | Runs the 37 sample requests |
| `python code/main.py --no-model` | Rules only, no API calls, finishes in seconds. Creative checks and wording are missing |
| `python code/main.py --offline` | Uses only answers saved by an earlier run |
| `python code/evaluation/main.py` | Checks `output.csv` and writes `code/evaluation/evaluation.md` |
| `python code/evaluation/main.py --samples` | Compares our sample plans with the worked plans |
| `python code/evaluation/main.py --review` | Adds a second model pass over wording and creative ideas |

Models (all Google Gemini, set at the top of `main.py`):

| Job | Model | Why |
| --- | --- | --- |
| Describe each image and video, word plain cases | `gemini-3.5-flash-lite` | Cheap and fast. It only describes and re-words |
| Check signed placement requirements | `gemini-3-flash-preview`, then `gemini-3.8-flash`, then `gemini-4-hydrogen` | A wrong verdict moves money, and the small model made mistakes here |
| Creative edits and test designs | `gemini-4-hydrogen`, then `gemini-3.8-flash`, then `gemini-3.6-flash` | Needs to read the question and the creative together |

The stronger models are tried in order. If one has used its daily free quota, the next one is used, and the small model is the last fallback.
Calls are spaced out to stay inside free-tier rate limits, so a first run takes roughly 10 to 15 minutes. Use `--min-gap 0` with a paid key.

## How one request is processed

1. **Retrieve** (`agent/data.py`). Read the case's scopes, deliveries, outcome reports, secondary reports, spend limits and A/B records.
   Every lookup drops records published after `as_of`. For spend limits the record must also be in effect by then.
   If a count was restated, the newest report at the cutoff wins. Rows that describe themselves as dashboard exports,
   placeholders or planning attribution are never treated as the signed count.
2. **Read the request** (`agent/question.py`). Patterns turn special terms into explicit fields: minimum outcomes, shared caps,
   whole-block bookings, fixed booking options, test prices, deadlines, placement requirements.
3. **Look at creatives** (`agent/creative.py`). Each image or video is described once and reused. `video_segment_metrics` tells which
   part of a video was served, and only that part counts as seen.
4. **Check placement requirements** (`agent/writer.py`, `judge`). When a signed requirement applies, the served clip or image of each
   candidate is sent to the model with the requirement. An ad that does not meet it cannot receive money. If every candidate is rejected,
   the case gets a second look before the booking is stopped.
5. **Decide** (`agent/rules.py`). Remove options that are ineligible, unsettled, over the secondary limit or otherwise blocked. Rank the rest
   by cost per qualifying outcome, or by net value per dollar, and fill up to each cap. Money that cannot be placed safely stays unallocated.
6. **Build facts** (`agent/facts.py`). Write down, in code, every number and reason the explanation may use.
7. **Explain** (`agent/writer.py`, `write`). The model words the rationale and, only when the request calls for it, proposes one creative edit and one test.
   Code checks the wording against the facts. A wrong or missing answer is asked for once more. If it still contains a number that is not in the facts,
   or says a passing ad fails, it is thrown away and the deterministic wording is used. For a proposed test the model gives the idea only: the switch rule,
   the audience and placement held fixed, the cost and the timing are written by code.
8. **Write** (`agent/output.py`). Produce the CSV record. A full trace of steps 1 to 8 is saved per case.

## How comparison results are used

- A recorded A/B test is reported arm by arm with spend, outcomes, secondary counts and pending dates.
- Credit goes to one creative element only when it is the only recorded difference, both arms have settled and the assignment audit is clean.
- If an arm received deliveries from outside the randomized panel, those deliveries are named but not pooled, and no lift is claimed.
- A cheaper arm that misses the secondary limit is not funded.
- Reference extracts from past or peer campaigns are compared on event definition, window length, region, audience and placement. Even a comparable one
  is used for engagement only. It never sets an outcome target or supports spend.

## How the evaluator reviews decisions

`evaluation/main.py` reads the raw tables with its own code and does not import the agent's decision rules. For each case it checks:

- **Evidence:** cited records exist, none is dated after the cutoff, and every funded option cites its brief, scope, delivery, outcome, secondary and limit records.
- **Reasoning:** each metric is recomputed, A/B arms are complete, a proposed test changes one thing and prices correctly, timestamps fall inside the served window,
  and dollar figures in the rationale are traceable.
- **Decision:** the money adds up, caps and limits hold, and no cheaper passing option was skipped.

`--review` adds a model pass that looks for wording or creative claims a client would object to. Those verdicts are marked REVIEW.

## Cost and repeatability

`evaluation/usage_report.md` has real token counts for the run behind `output.csv`. Temperature is 0, but a hosted model can still change its wording between
runs. Allocations, metrics, caps and evidence come from code and do not change, except where a placement verdict decides which ad is allowed to run
(64 scored cases). Which strong model answers depends on the quota left that day. Saved model answers in `code/cache/` make a rerun free and identical on the same machine. They are not part of the submission archive.

## Known limits

- Special terms are read with patterns written for the supplied requests. A new phrasing of a rule would need a new pattern.
- Placement verdicts and creative ideas come from a small model. The evaluator can check that a verdict exists and was obeyed, not that the model saw correctly.
- No sample exercises `remaining_capacity`, so that rule follows the written definition and is not confirmed by a worked plan.
