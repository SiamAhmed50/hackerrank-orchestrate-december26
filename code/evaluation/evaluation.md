# Evaluation of the scored run

500 requests. 500 pass every deterministic check, 0 fail at least one. A second model pass raised an objection on 1 of 500 plans; these are marked REVIEW.

Second review: gemini-3.5-flash-lite, 50 calls, 393,258 input and 16,132 output tokens (evaluation only, not part of the agent run).

How each case is reviewed:

- **Evidence.** Cited records exist, none is dated after `as_of`, and each funded option cites its brief, scope, delivery, outcome, secondary and limit records.
- **Reasoning.** Every metric is recomputed from the raw tables. Recorded A/B tests are analyzed arm by arm. Proposed tests change one thing, give a switch rule, and show cost and timing when the request prices them. Creative timestamps fall inside the part of the video that was served.
- **Decision.** Money adds up to the budget. Funded options are eligible, settled, inside the secondary limit and every cap, and no cheaper passing option was skipped.

The evaluator reads the tables with its own code and does not import the agent's decision rules. Placement verdicts and creative text come from a model, so they were also reviewed by sampling (see the solution README).

## File checks

- PASS: header matches the contract
- PASS: LF line endings
- PASS: one record per request (500 of 500)
- PASS: single-line compact JSON

## Verdict per case

### case_36: PASS

Plan: ad_09 scope_1379 $125; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_37: PASS

Plan: ad_98 scope_655 $65, ad_98 scope_656 $35; $30 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $100 funded + $30 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_38: PASS

Plan: ad_67 scope_329 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_41: PASS

Plan: ad_147 scope_140 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-12-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_41 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_43: PASS

Plan: ad_41 scope_333 $160; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-03-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_44: PASS

Plan: ad_50 scope_1380 $125; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_46: PASS

Plan: ad_58 scope_1082 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_47: PASS

Plan: ad_162 scope_177 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_47 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_48: PASS

Plan: ad_160 scope_173 $130; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_48 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_49: PASS

Plan: ad_72 scope_666 $150; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_50: PASS

Plan: ad_01 scope_287 $47, ad_05 scope_288 $68; $51 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $115 funded + $51 unallocated = $166 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_52: PASS

Plan: ad_71 scope_191 $150; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_52 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_54: PASS

Plan: ad_41 scope_336 $150; $10 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-03-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $10 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_55: PASS

Plan: ad_47 scope_338 $60; $60 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_57: PASS

Plan: ad_28 scope_1085 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-03-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_58: PASS

Plan: ad_131 scope_241 $120; $0 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-08-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_58 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_59: PASS

Plan: ad_101 scope_340 $135; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-07-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_60: PASS

Plan: ad_71 scope_343 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_61: PASS

Plan: ad_64 scope_1087 $140; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-09-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_62: PASS

Plan: ad_136 scope_675 $62; $63 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_63: PASS

Plan: ad_28 scope_345 $131; $14 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-03-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $131 funded + $14 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_64: PASS

Plan: ad_132 scope_1089 $120; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_65: PASS

Plan: ad_58 scope_347 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-04-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_67: PASS

Plan: ad_124 scope_349 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-06-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_68: PASS

Plan: ad_92 scope_1092 $125; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-09-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_70: PASS

Plan: ad_92 scope_351 $125; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-09-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_71: PASS

Plan: ad_200 scope_1094 $150; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-07-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_71 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_72: PASS

Plan: ad_85 scope_1097 $120; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-11-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_73: PASS

Plan: ad_135 scope_1100 $125; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_74: PASS

Plan: ad_127 scope_352 $160; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-05-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_75: PASS

Plan: ad_54 scope_1102 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_76: PASS

Plan: ad_23 scope_353 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_77: PASS

Plan: ad_158 scope_167 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_77 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_78: PASS

Plan: ad_219 scope_1104 $125; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-09-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_78 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_80: PASS

Plan: ad_178 scope_221 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_80 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_81: PASS

Plan: ad_123 scope_355 $155; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-06-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_82: PASS

Plan: ad_135 scope_1381 $72, ad_136 scope_1382 $38; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $15 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_83: PASS

Plan: ad_76 scope_356 $77; $78 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_85: PASS

Plan: ad_97 scope_213 $130; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_85 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_86: PASS

Plan: ad_208 scope_1106 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-05-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_86 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_87: PASS

Plan: ad_12 scope_360 $65; $65 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-06-02; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_88: PASS

Plan: ad_01 scope_289 $81, ad_05 scope_290 $68; $17 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $149 funded + $17 unallocated = $166 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_89: PASS

Plan: ad_33 scope_154 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_89 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_90: PASS

Plan: ad_09 scope_683 $125; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_91: PASS

Plan: ad_58 scope_313 $83, ad_61 scope_314 $64; $27 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-04-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $147 funded + $27 unallocated = $174 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_93: PASS

Plan: ad_214 scope_1108 $155; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-11-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_93 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_94: PASS

Plan: ad_71 scope_692 $150; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_99: PASS

Plan: ad_67 scope_1111 $145; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_100: PASS

Plan: ad_127 scope_1383 $95, ad_128 scope_1384 $65; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-05-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_101: PASS

Plan: ad_102 scope_1113 $135; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_102: PASS

Plan: ad_13 scope_361 $130; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-06-02; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_103: PASS

Plan: ad_55 scope_1115 $108; $22 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $108 funded + $22 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_106: PASS

Plan: ad_117 scope_1118 $150; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_107: PASS

Plan: ad_156 scope_160 $160; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_107 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_109: PASS

Plan: ad_61 scope_366 $67; $68 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_111: PASS

Plan: ad_140 scope_370 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_112: PASS

Plan: ad_172 scope_204 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_112 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_113: PASS

Plan: ad_58 scope_311 $45, ad_61 scope_312 $64; $65 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-04-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $109 funded + $65 unallocated = $174 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_114: PASS

Plan: ad_81 scope_372 $160; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-07-01; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_115: PASS

Plan: ad_09 scope_704 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_116: PASS

Plan: ad_72 scope_373 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_117: PASS

Plan: ad_21 scope_706 $135; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-12-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_118: PASS

Plan: ad_38 scope_376 $77; $78 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_119: PASS

Plan: ad_55 scope_377 $65; $65 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_121: PASS

Plan: ad_92 scope_319 $52, ad_93 scope_320 $70; $62 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-09-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $122 funded + $62 unallocated = $184 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_122: PASS

Plan: ad_102 scope_325 $68, ad_101 scope_326 $71; $37 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-07-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $139 funded + $37 unallocated = $176 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_123: PASS

Plan: ad_176 scope_217 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-07-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_123 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_124: PASS

Plan: ad_114 scope_381 $72; $73 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_126: PASS

Plan: ad_199 scope_1120 $145; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-02-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_126 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_127: PASS

Plan: ad_196 scope_1122 $145; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-03-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_127 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_128: PASS

Plan: ad_09 scope_133 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_128 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_129: PASS

Plan: ad_25 scope_383 $70; $70 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-02-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $70 funded + $70 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_131: PASS

Plan: ad_09 scope_1125 $125; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_132: PASS

Plan: ad_09 scope_1127 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_133: PASS

Plan: ad_54 scope_1130 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_134: PASS

Plan: ad_148 scope_142 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-12-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_134 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_135: PASS

Plan: ad_61 scope_384 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-04-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_138: PASS

Plan: ad_21 scope_295 $58, ad_23 scope_296 $77; $46 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-12-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $46 unallocated = $181 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_139: PASS

Plan: ad_42 scope_386 $80; $80 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-03-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $80 funded + $80 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_140: PASS

Plan: ad_113 scope_1133 $145; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-02-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_141: PASS

Plan: ad_101 scope_387 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-07-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_142: PASS

Plan: ad_127 scope_1136 $160; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_143: PASS

Plan: ad_113 scope_1385 $82, ad_114 scope_1386 $63; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_145: PASS

Plan: ad_92 scope_389 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-09-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_147: PASS

Plan: ad_55 scope_391 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_148: PASS

Plan: ad_47 scope_722 $60; $60 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-08-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_149: PASS

Plan: ad_131 scope_393 $120; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-08-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_150: PASS

Plan: ad_50 scope_723 $62, ad_51 scope_724 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_151: PASS

Plan: ad_124 scope_394 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-06-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_152: PASS

Plan: ad_33 scope_1139 $150; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_153: PASS

Plan: ad_54 scope_309 $80, ad_55 scope_310 $73; $43 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $153 funded + $43 unallocated = $196 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_155: PASS

Plan: ad_123 scope_398 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-06-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_156: PASS

Plan: ad_09 scope_725 $62, ad_11 scope_726 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_157: PASS

Plan: ad_98 scope_1141 $130; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-10-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_158: PASS

Plan: ad_123 scope_1387 $155; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-06-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_160: PASS

Plan: ad_21 scope_1144 $135; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_161: PASS

Plan: ad_92 scope_208 $125; $0 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-09-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_161 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_162: PASS

Plan: ad_75 scope_1146 $155; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_164: PASS

Plan: ad_01 scope_400 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_165: PASS

Plan: ad_135 scope_1388 $72, ad_136 scope_1389 $53; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_166: PASS

Plan: ad_179 scope_223 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_166 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_168: PASS

Plan: ad_29 scope_404 $72; $73 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-03-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_169: PASS

Plan: ad_47 scope_733 $120; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-08-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_170: PASS

Plan: ad_107 scope_1149 $140; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-10-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_171: PASS

Plan: ad_68 scope_1151 $145; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_172: PASS

Plan: ad_76 scope_406 $77; $78 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_173: PASS

Plan: ad_68 scope_736 $145; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_175: PASS

Plan: ad_140 scope_742 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_176: PASS

Plan: ad_41 scope_1154 $160; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-03-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_177: PASS

Plan: ad_50 scope_408 $125; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_178: PASS

Plan: ad_46 scope_744 $120; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-08-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_179: PASS

Plan: ad_09 scope_409 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_180: PASS

Plan: ad_50 scope_411 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_182: PASS

Plan: ad_54 scope_307 $60, ad_55 scope_308 $73; $63 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $133 funded + $63 unallocated = $196 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_183: PASS

Plan: ad_50 scope_749 $125; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_184: PASS

Plan: ad_169 scope_196 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_184 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_188: PASS

Plan: ad_34 scope_1156 $118; $32 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $118 funded + $32 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_189: PASS

Plan: ad_139 scope_415 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_190: PASS

Plan: ad_102 scope_1159 $135; $0 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-07-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_191: PASS

Plan: ad_118 scope_757 $75; $75 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $75 funded + $75 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_192: PASS

Plan: ad_201 scope_1161 $150; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-07-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_192 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_193: PASS

Plan: ad_102 scope_1164 $135; $0 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-07-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_195: PASS

Plan: ad_127 scope_1390 $60, ad_128 scope_1391 $90; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-05-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $10 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_196: PASS

Plan: ad_170 scope_198 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_196 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_197: PASS

Plan: ad_76 scope_417 $142; $13 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-04-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $142 funded + $13 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_198: PASS

Plan: ad_81 scope_1167 $160; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_199: PASS

Plan: ad_51 scope_419 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_200: PASS

Plan: ad_81 scope_200 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_200 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_201: PASS

Plan: ad_41 scope_760 $80, ad_42 scope_761 $35; $45 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $115 funded + $45 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_202: PASS

Plan: ad_09 scope_421 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_205: PASS

Plan: ad_63 scope_1392 $85, ad_64 scope_1393 $55; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-09-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_207: PASS

Plan: ad_131 scope_1394 $70, ad_132 scope_1395 $35; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $15 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_208: PASS

Plan: ad_28 scope_766 $145; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-03-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_209: PASS

Plan: ad_55 scope_425 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_210: PASS

Plan: ad_136 scope_427 $62; $63 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_211: PASS

Plan: ad_51 scope_770 $125; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_212: PASS

Plan: ad_123 scope_772 $77, ad_124 scope_773 $35; $43 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-06-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $112 funded + $43 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_213: PASS

Plan: ad_58 scope_774 $135; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_214: PASS

Plan: ad_86 scope_778 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_215: PASS

Plan: ad_82 scope_781 $160; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_216: PASS

Plan: ad_195 scope_1169 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-03-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_216 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_217: PASS

Plan: ad_131 scope_1172 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_218: PASS

Plan: ad_81 scope_429 $160; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-07-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_219: PASS

Plan: ad_13 scope_137 $130; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-06-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_219 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_221: PASS

Plan: ad_139 scope_1396 $75, ad_140 scope_1397 $40; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $115 funded + $15 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_222: PASS

Plan: ad_50 scope_171 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_222 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_224: PASS

Plan: ad_97 scope_1398 $45, ad_98 scope_1399 $75; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-10-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $10 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_225: PASS

Plan: ad_71 scope_432 $75; $75 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-05-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $75 funded + $75 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_226: PASS

Plan: ad_76 scope_433 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-04-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_227: PASS

Plan: ad_124 scope_435 $77; $78 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-06-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_228: PASS

Plan: ad_198 scope_1174 $145; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-02-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_228 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_229: PASS

Plan: ad_21 scope_1177 $135; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_231: PASS

Plan: ad_25 scope_438 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_232: PASS

Plan: ad_101 scope_440 $67; $68 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_233: PASS

Plan: ad_28 scope_301 $96, ad_29 scope_302 $75; $44 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-03-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $171 funded + $44 unallocated = $215 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_234: PASS

Plan: ad_114 scope_788 $145; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-02-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_235: PASS

Plan: ad_55 scope_442 $65; $65 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-01-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_236: PASS

Plan: ad_13 scope_1179 $105; $25 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-06-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $25 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_237: PASS

Plan: ad_23 scope_1181 $135; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-12-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_238: PASS

Plan: ad_97 scope_444 $130; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-10-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_240: PASS

Plan: ad_135 scope_1184 $125; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_241: PASS

Plan: ad_211 scope_1186 $140; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-02-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_241 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_242: PASS

Plan: ad_97 scope_1188 $130; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-10-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_243: PASS

Plan: ad_123 scope_447 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-06-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_244: PASS

Plan: ad_150 scope_146 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_244 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_245: PASS

Plan: ad_33 scope_449 $150; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-05-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_246: PASS

Plan: ad_206 scope_1190 $125; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-10-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_246 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_247: PASS

Plan: ad_132 scope_451 $107; $13 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $107 funded + $13 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_249: PASS

Plan: ad_192 scope_792 $130; $0 unallocated.

- Evidence: 26 cited records exist; nothing dated after 2026-06-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_249 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_250: PASS

Plan: ad_161 scope_175 $130; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_250 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_251: PASS

Plan: ad_183 scope_235 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_251 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_253: PASS

Plan: ad_67 scope_453 $145; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_254: PASS

Plan: ad_128 scope_454 $80; $80 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-05-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $80 funded + $80 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_255: PASS

Plan: ad_61 scope_798 $135; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_256: PASS

Plan: ad_86 scope_800 $60, ad_86 scope_801 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_257: PASS

Plan: ad_63 scope_1192 $140; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-09-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_258: PASS

Plan: ad_108 scope_802 $70, ad_108 scope_803 $35; $35 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $35 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_260: PASS

Plan: ad_47 scope_457 $60; $60 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-08-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_261: PASS

Plan: ad_05 scope_804 $60, ad_05 scope_805 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_263: PASS

Plan: ad_61 scope_459 $67; $68 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_264: PASS

Plan: ad_24 scope_1400 $80, ad_25 scope_1401 $60; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_265: PASS

Plan: ad_33 scope_808 $75, ad_34 scope_809 $35; $40 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $40 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_266: PASS

Plan: ad_54 scope_810 $65, ad_55 scope_811 $35; $30 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $100 funded + $30 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_267: PASS

Plan: ad_47 scope_1194 $120; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_268: PASS

Plan: ad_202 scope_1196 $130; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-11-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_268 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_270: PASS

Plan: ad_102 scope_812 $135; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-07-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_272: PASS

Plan: ad_11 scope_463 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_273: PASS

Plan: ad_50 scope_1199 $125; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_274: PASS

Plan: ad_01 scope_1202 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-31; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_275: PASS

Plan: ad_76 scope_257 $130; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $25 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_276: PASS

Plan: ad_46 scope_1204 $120; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_277: PASS

Plan: ad_139 scope_1207 $130; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_281: PASS

Plan: ad_136 scope_469 $62; $63 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_282: PASS

Plan: ad_34 scope_471 $150; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-05-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_283: PASS

Plan: ad_41 scope_1210 $160; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-03-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_285: PASS

Plan: ad_123 scope_1213 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-06-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_287: PASS

Plan: ad_72 scope_1216 $150; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-05-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_288: PASS

Plan: ad_28 scope_1220 $145; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_289: PASS

Plan: ad_136 scope_822 $125; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-10-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_290: PASS

Plan: ad_128 scope_825 $80; $80 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $80 funded + $80 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_291: PASS

Plan: ad_128 scope_475 $160; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-05-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_293: PASS

Plan: ad_13 scope_291 $60, ad_12 scope_292 $60; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-06-02; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_294: PASS

Plan: ad_152 scope_150 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-03-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_294 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_295: PASS

Plan: ad_01 scope_828 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-30; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_296: PASS

Plan: ad_124 scope_1402 $155; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-06-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_297: PASS

Plan: ad_127 scope_831 $160; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-05-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_298: PASS

Plan: ad_34 scope_477 $75; $75 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-05-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $75 funded + $75 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_299: PASS

Plan: ad_135 scope_478 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_300: PASS

Plan: ad_107 scope_1223 $140; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-10-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_302: PASS

Plan: ad_117 scope_229 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_302 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_303: PASS

Plan: ad_33 scope_1225 $150; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_304: PASS

Plan: ad_124 scope_1227 $155; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-06-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_305: PASS

Plan: ad_213 scope_1229 $120; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_305 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_306: PASS

Plan: ad_63 scope_1232 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-09-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_307: PASS

Plan: ad_42 scope_480 $151; $9 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-03-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $151 funded + $9 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_308: PASS

Plan: ad_131 scope_482 $112; $8 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $112 funded + $8 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_309: PASS

Plan: ad_38 scope_484 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_311: PASS

Plan: ad_132 scope_486 $60; $60 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-08-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_312: PASS

Plan: ad_67 scope_838 $145; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_313: PASS

Plan: ad_81 scope_1403 $95, ad_82 scope_1404 $65; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-01; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_314: PASS

Plan: ad_139 scope_1235 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_315: PASS

Plan: ad_117 scope_487 $150; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-07-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_316: PASS

Plan: ad_25 scope_843 $140; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-02-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_317: PASS

Plan: ad_151 scope_148 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-03-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_317 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_318: PASS

Plan: ad_154 scope_156 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_318 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_319: PASS

Plan: ad_37 scope_1405 $92, ad_38 scope_1406 $63; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-11-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_320: PASS

Plan: ad_117 scope_1407 $55, ad_118 scope_1408 $85; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $10 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_322: PASS

Plan: ad_102 scope_488 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-07-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_323: PASS

Plan: ad_05 scope_490 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_325: PASS

Plan: ad_46 scope_1238 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_326: PASS

Plan: ad_61 scope_1240 $135; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-04-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_327: PASS

Plan: ad_86 scope_492 $60; $60 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_328: PASS

Plan: ad_117 scope_1409 $90, ad_118 scope_1410 $60; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_329: PASS

Plan: ad_72 scope_493 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_330: PASS

Plan: ad_21 scope_848 $67, ad_23 scope_849 $35; $33 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $102 funded + $33 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_331: PASS

Plan: ad_85 scope_1243 $120; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-11-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_332: PASS

Plan: ad_46 scope_1411 $70, ad_47 scope_1412 $35; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $15 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_333: PASS

Plan: ad_72 scope_1413 $85, ad_71 scope_1414 $50; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $15 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_334: PASS

Plan: ad_23 scope_850 $67, ad_23 scope_851 $35; $33 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $102 funded + $33 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_335: PASS

Plan: ad_34 scope_853 $75; $75 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $75 funded + $75 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_336: PASS

Plan: ad_63 scope_1246 $140; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_337: PASS

Plan: ad_149 scope_144 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_337 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_339: PASS

Plan: ad_50 scope_498 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_340: PASS

Plan: ad_113 scope_854 $145; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-02-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_342: PASS

Plan: ad_101 scope_860 $135; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-07-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_343: PASS

Plan: ad_82 scope_500 $160; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-07-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_346: PASS

Plan: ad_93 scope_504 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-09-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_347: PASS

Plan: ad_155 scope_158 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_347 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_348: PASS

Plan: ad_33 scope_506 $150; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-05-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_349: PASS

Plan: ad_25 scope_507 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_350: PASS

Plan: ad_81 scope_1249 $160; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-07-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_351: PASS

Plan: ad_38 scope_865 $155; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_352: PASS

Plan: ad_28 scope_299 $69, ad_29 scope_300 $75; $71 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-03-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $144 funded + $71 unallocated = $215 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_353: PASS

Plan: ad_107 scope_867 $70, ad_108 scope_868 $35; $35 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $35 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_354: PASS

Plan: ad_54 scope_1252 $130; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_355: PASS

Plan: ad_187 scope_248 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_355 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_358: PASS

Plan: ad_140 scope_509 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_359: PASS

Plan: ad_117 scope_1255 $150; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_360: PASS

Plan: ad_68 scope_511 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_361: PASS

Plan: ad_85 scope_513 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_362: PASS

Plan: ad_37 scope_874 $155; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_364: PASS

Plan: ad_123 scope_1258 $155; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-06-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_365: PASS

Plan: ad_127 scope_877 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_366: PASS

Plan: ad_29 scope_517 $72; $73 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-03-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_367: PASS

Plan: ad_12 scope_880 $65; $65 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_370: PASS

Plan: ad_42 scope_884 $80; $80 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-03-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $80 funded + $80 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_371: PASS

Plan: ad_75 scope_1261 $155; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-04-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_372: PASS

Plan: ad_118 scope_886 $150; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_374: PASS

Plan: ad_33 scope_305 $88, ad_34 scope_306 $82; $37 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-05-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $170 funded + $37 unallocated = $207 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_375: PASS

Plan: ad_113 scope_1415 $82, ad_114 scope_1416 $48; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $15 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_376: PASS

Plan: ad_205 scope_1263 $140; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-10-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_376 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_377: PASS

Plan: ad_13 scope_1266 $130; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-06-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_378: PASS

Plan: ad_175 scope_215 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-07-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_378 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_379: PASS

Plan: ad_207 scope_1268 $125; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-10-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_379 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_380: PASS

Plan: ad_21 scope_521 $135; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_382: PASS

Plan: ad_107 scope_525 $140; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-10-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_383: PASS

Plan: ad_85 scope_1417 $70, ad_86 scope_1418 $50; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_384: PASS

Plan: ad_92 scope_1271 $125; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-09-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_385: PASS

Plan: ad_98 scope_891 $65; $65 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_386: PASS

Plan: ad_107 scope_1419 $80, ad_108 scope_1420 $60; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_387: PASS

Plan: ad_81 scope_892 $160; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_388: PASS

Plan: ad_216 scope_1273 $120; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-11-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_388 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_389: PASS

Plan: ad_54 scope_527 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_390: PASS

Plan: ad_118 scope_529 $75; $75 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-07-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $75 funded + $75 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_391: PASS

Plan: ad_221 scope_1275 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-07-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_391 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_392: PASS

Plan: ad_24 scope_1421 $80, ad_25 scope_1422 $45; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $15 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_393: PASS

Plan: ad_144 scope_129 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-30; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_393 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_394: PASS

Plan: ad_193 scope_896 $130; $0 unallocated.

- Evidence: 26 cited records exist; nothing dated after 2026-06-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_394 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_395: PASS

Plan: ad_86 scope_530 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_396: PASS

Plan: ad_46 scope_898 $60, ad_47 scope_899 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_397: REVIEW

Plan: ad_209 scope_1277 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-05-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_397 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.
- Second review: The rationale incorrectly credits the lower cost per outcome to ad_208's asset while recommending ad_209 to satisfy placement clearance.

### case_398: PASS

Plan: ad_135 scope_900 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_399: PASS

Plan: ad_123 scope_233 $155; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_399 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_400: PASS

Plan: ad_46 scope_902 $120; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-08-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_401: PASS

Plan: ad_46 scope_1423 $70, ad_47 scope_1424 $50; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_402: PASS

Plan: ad_67 scope_1425 $52, ad_68 scope_1426 $83; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $10 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_404: PASS

Plan: ad_67 scope_1427 $87, ad_68 scope_1428 $58; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_406: PASS

Plan: ad_114 scope_534 $72; $73 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-02-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_407: PASS

Plan: ad_51 scope_1279 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_408: PASS

Plan: ad_114 scope_536 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_409: PASS

Plan: ad_212 scope_1281 $120; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-01-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_409 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_411: PASS

Plan: ad_171 scope_202 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_411 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_412: PASS

Plan: ad_146 scope_135 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-06-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_412 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_413: PASS

Plan: ad_127 scope_1284 $160; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_414: PASS

Plan: ad_92 scope_321 $73, ad_93 scope_322 $70; $41 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-09-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $143 funded + $41 unallocated = $184 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_415: PASS

Plan: ad_166 scope_185 $145; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_415 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_416: PASS

Plan: ad_107 scope_1429 $80, ad_108 scope_1430 $45; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $15 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_417: PASS

Plan: ad_24 scope_540 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_418: PASS

Plan: ad_72 scope_542 $150; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-05-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_419: PASS

Plan: ad_01 scope_906 $60, ad_05 scope_907 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_421: PASS

Plan: ad_24 scope_546 $140; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-02-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_422: PASS

Plan: ad_01 scope_547 $120; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-01-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_423: PASS

Plan: ad_64 scope_909 $70; $70 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-09-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $70 funded + $70 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_424: PASS

Plan: ad_157 scope_165 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_424 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_425: PASS

Plan: ad_97 scope_1287 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_426: PASS

Plan: ad_21 scope_297 $58, ad_23 scope_298 $77; $46 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-12-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $46 unallocated = $181 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_427: PASS

Plan: ad_185 scope_244 $125; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_427 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_429: PASS

Plan: no spend; $140 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-10-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $0 funded + $140 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_430: PASS

Plan: ad_67 scope_913 $72, ad_68 scope_914 $35; $38 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $107 funded + $38 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_431: PASS

Plan: ad_24 scope_550 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_432: PASS

Plan: ad_23 scope_552 $67; $68 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_433: PASS

Plan: ad_24 scope_253 $110; $30 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-02-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 1 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $30 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_434: PASS

Plan: ad_64 scope_918 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-09-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_435: PASS

Plan: ad_220 scope_1289 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-07-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_435 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_436: PASS

Plan: ad_68 scope_920 $72; $73 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_437: PASS

Plan: ad_127 scope_237 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_437 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_438: PASS

Plan: ad_163 scope_179 $135; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_438 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_440: PASS

Plan: ad_29 scope_556 $138; $7 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-03-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $138 funded + $7 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_441: PASS

Plan: ad_47 scope_921 $60, ad_47 scope_922 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_442: PASS

Plan: ad_13 scope_293 $42, ad_12 scope_294 $58; $20 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-06-02; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $100 funded + $20 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_443: PASS

Plan: ad_63 scope_923 $140; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-09-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_444: PASS

Plan: ad_85 scope_925 $60, ad_86 scope_926 $35; $25 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $95 funded + $25 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_446: PASS

Plan: ad_102 scope_323 $51, ad_101 scope_324 $71; $54 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-07-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $122 funded + $54 unallocated = $176 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_447: PASS

Plan: ad_05 scope_930 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-30; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_448: PASS

Plan: ad_97 scope_1292 $130; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_449: PASS

Plan: ad_173 scope_206 $125; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_449 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_450: PASS

Plan: ad_128 scope_933 $160; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-05-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_451: PASS

Plan: ad_50 scope_1294 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_452: PASS

Plan: ad_72 scope_1297 $150; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_453: PASS

Plan: ad_98 scope_558 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_454: PASS

Plan: ad_215 scope_1299 $155; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-11-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_454 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_455: PASS

Plan: ad_217 scope_1301 $120; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-11-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_455 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_456: PASS

Plan: ad_194 scope_1303 $160; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-03-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_456 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_457: PASS

Plan: ad_167 scope_189 $150; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_457 analyzed by arm; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_458: PASS

Plan: ad_159 scope_169 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_458 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_459: PASS

Plan: ad_24 scope_1306 $110; $30 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $30 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_460: PASS

Plan: ad_123 scope_935 $155; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-06-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_461: PASS

Plan: ad_97 scope_560 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_462: PASS

Plan: ad_11 scope_939 $62; $63 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_463: PASS

Plan: ad_92 scope_940 $62, ad_93 scope_941 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_464: PASS

Plan: ad_11 scope_943 $125; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_465: PASS

Plan: ad_37 scope_1431 $57, ad_38 scope_1432 $88; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-11-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $10 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_466: PASS

Plan: ad_11 scope_562 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_467: PASS

Plan: ad_13 scope_945 $130; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_468: PASS

Plan: ad_123 scope_947 $155; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_469: PASS

Plan: ad_37 scope_1309 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_470: PASS

Plan: no spend; $135 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-07-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $0 funded + $135 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_471: PASS

Plan: ad_153 scope_152 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_471 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_472: PASS

Plan: ad_51 scope_949 $62, ad_51 scope_950 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_473: PASS

Plan: ad_38 scope_952 $77; $78 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-11-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_474: PASS

Plan: ad_182 scope_231 $155; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_474 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_477: PASS

Plan: ad_12 scope_568 $116; $14 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-06-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $116 funded + $14 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_479: PASS

Plan: ad_181 scope_227 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_479 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_480: PASS

Plan: ad_58 scope_955 $135; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_481: PASS

Plan: ad_107 scope_572 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_482: PASS

Plan: ad_101 scope_574 $67; $68 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-07-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_483: PASS

Plan: ad_67 scope_1312 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_484: PASS

Plan: ad_63 scope_957 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-09-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_485: PASS

Plan: ad_46 scope_1315 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_486: PASS

Plan: ad_165 scope_183 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-09-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_486 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_487: PASS

Plan: ad_05 scope_576 $60; $60 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-01-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $60 funded + $60 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_488: PASS

Plan: ad_75 scope_961 $155; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_490: PASS

Plan: ad_75 scope_317 $85, ad_76 scope_318 $78; $41 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-04-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $163 funded + $41 unallocated = $204 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_491: PASS

Plan: ad_132 scope_964 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_492: PASS

Plan: ad_124 scope_967 $77; $78 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-06-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_494: PASS

Plan: ad_09 scope_1318 $125; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_495: PASS

Plan: ad_131 scope_1433 $70, ad_132 scope_1434 $50; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-08-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_497: PASS

Plan: ad_113 scope_581 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_498: PASS

Plan: ad_68 scope_583 $72; $73 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $72 funded + $73 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_499: PASS

Plan: ad_41 scope_970 $160; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-03-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_500: PASS

Plan: ad_139 scope_1435 $75, ad_140 scope_1436 $55; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_501: PASS

Plan: ad_164 scope_181 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-09-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_501 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_502: PASS

Plan: ad_01 scope_1321 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-31; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_503: PASS

Plan: ad_186 scope_246 $125; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_503 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_505: PASS

Plan: ad_117 scope_975 $75, ad_118 scope_976 $35; $40 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $40 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_507: PASS

Plan: ad_37 scope_586 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_510: PASS

Plan: ad_132 scope_590 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-08-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_512: PASS

Plan: ad_11 scope_980 $62, ad_11 scope_981 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_513: PASS

Plan: no spend; $135 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $0 funded + $135 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_514: PASS

Plan: ad_93 scope_983 $62; $63 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-09-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_515: PASS

Plan: ad_72 scope_1437 $85, ad_71 scope_1438 $65; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_516: PASS

Plan: ad_11 scope_1325 $125; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_517: PASS

Plan: ad_33 scope_1328 $150; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_518: PASS

Plan: ad_127 scope_594 $160; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-05-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_519: PASS

Plan: ad_24 scope_984 $140; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-02-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_520: PASS

Plan: ad_13 scope_596 $123; $7 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-06-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $123 funded + $7 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_521: PASS

Plan: ad_75 scope_598 $155; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-04-26; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_522: PASS

Plan: ad_93 scope_600 $62; $63 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-09-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_523: PASS

Plan: ad_85 scope_1439 $70, ad_86 scope_1440 $35; $15 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-11-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $15 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_525: PASS

Plan: ad_108 scope_601 $70; $70 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $70 funded + $70 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_526: PASS

Plan: ad_97 scope_990 $65, ad_98 scope_991 $35; $30 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-10-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $100 funded + $30 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_528: PASS

Plan: ad_174 scope_211 $130; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_528 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_529: PASS

Plan: ad_93 scope_994 $62, ad_93 scope_995 $35; $28 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $97 funded + $28 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_531: PASS

Plan: ad_177 scope_219 $140; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_531 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_532: PASS

Plan: ad_11 scope_1441 $125; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_533: PASS

Plan: ad_41 scope_1442 $60, ad_42 scope_1443 $90; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-03-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $10 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_534: PASS

Plan: ad_131 scope_1331 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_535: PASS

Plan: ad_63 scope_605 $140; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-09-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_536: PASS

Plan: ad_204 scope_1333 $140; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-10-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_536 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_537: PASS

Plan: ad_55 scope_996 $65, ad_55 scope_997 $35; $30 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-01-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $100 funded + $30 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_538: PASS

Plan: ad_23 scope_999 $135; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-12-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_539: PASS

Plan: ad_143 scope_127 $120; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-01-30; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_539 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_541: PASS

Plan: ad_139 scope_250 $130; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-11-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_541 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_542: PASS

Plan: ad_108 scope_606 $140; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_543: PASS

Plan: ad_85 scope_1003 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_544: PASS

Plan: ad_117 scope_1006 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-07-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_545: PASS

Plan: ad_98 scope_608 $65; $65 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-10-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_546: PASS

Plan: ad_29 scope_1008 $72, ad_29 scope_1009 $35; $38 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $107 funded + $38 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_547: PASS

Plan: ad_124 scope_1011 $155; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-06-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_548: PASS

Plan: ad_113 scope_609 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_550: PASS

Plan: ad_145 scope_131 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_550 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_551: PASS

Plan: ad_136 scope_613 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-10-10; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_552: PASS

Plan: ad_63 scope_1013 $70, ad_64 scope_1014 $35; $35 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $35 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_553: PASS

Plan: ad_139 scope_615 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-11-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_554: PASS

Plan: ad_114 scope_617 $145; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-02-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_555: PASS

Plan: ad_64 scope_619 $70; $70 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-09-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $70 funded + $70 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_556: PASS

Plan: ad_28 scope_1015 $72, ad_29 scope_1016 $35; $38 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-12; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $107 funded + $38 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_557: PASS

Plan: ad_51 scope_1018 $62; $63 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_559: PASS

Plan: ad_51 scope_622 $62; $63 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_561: PASS

Plan: ad_67 scope_187 $145; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_561 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_562: PASS

Plan: ad_54 scope_623 $130; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-01-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_565: PASS

Plan: ad_184 scope_239 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_565 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_567: PASS

Plan: ad_37 scope_1025 $155; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-11-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_568: PASS

Plan: ad_09 scope_627 $125; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_569: PASS

Plan: ad_51 scope_1444 $125; $0 unallocated.

- Evidence: 9 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_570: PASS

Plan: ad_12 scope_1335 $130; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-06-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_571: PASS

Plan: ad_23 scope_628 $67; $68 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-12-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_572: PASS

Plan: ad_131 scope_1337 $120; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-08-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_573: PASS

Plan: ad_113 scope_1340 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_574: PASS

Plan: ad_33 scope_1027 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_575: PASS

Plan: ad_34 scope_1029 $75, ad_34 scope_1030 $35; $40 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $40 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_576: PASS

Plan: ad_61 scope_1032 $67; $68 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $67 funded + $68 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_577: PASS

Plan: ad_51 scope_630 $125; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_578: PASS

Plan: ad_108 scope_632 $70; $70 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-10-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $70 funded + $70 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_579: PASS

Plan: ad_210 scope_1342 $140; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-02-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_579 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_580: PASS

Plan: ad_82 scope_634 $160; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-07-05; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_581: PASS

Plan: ad_67 scope_1344 $145; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-12-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_582: PASS

Plan: ad_72 scope_1347 $150; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-05-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_584: PASS

Plan: ad_42 scope_1033 $80, ad_42 scope_1034 $35; $45 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-03-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $115 funded + $45 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_585: PASS

Plan: ad_118 scope_1035 $75, ad_118 scope_1036 $35; $40 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $110 funded + $40 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_586: PASS

Plan: ad_75 scope_638 $139; $16 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-04-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $139 funded + $16 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_587: PASS

Plan: ad_58 scope_1351 $135; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_588: PASS

Plan: ad_218 scope_1353 $125; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-09-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_588 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_589: PASS

Plan: ad_50 scope_1037 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_590: PASS

Plan: ad_131 scope_640 $120; $0 unallocated.

- Evidence: 11 cited records exist; nothing dated after 2026-08-29; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_591: PASS

Plan: ad_124 scope_1039 $77, ad_124 scope_1040 $35; $43 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-06-18; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $112 funded + $43 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_592: PASS

Plan: ad_75 scope_315 $69, ad_76 scope_316 $78; $57 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-04-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $147 funded + $57 unallocated = $204 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_593: PASS

Plan: ad_139 scope_1041 $130; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_595: PASS

Plan: ad_71 scope_1355 $150; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-05-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_596: PASS

Plan: ad_41 scope_162 $160; $0 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-03-27; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_596 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_597: PASS

Plan: ad_11 scope_642 $62; $63 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-12-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $62 funded + $63 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_598: PASS

Plan: ad_33 scope_303 $60, ad_34 scope_304 $82; $65 unallocated.

- Evidence: 16 cited records exist; nothing dated after 2026-05-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $142 funded + $65 unallocated = $207 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_599: PASS

Plan: ad_58 scope_1358 $135; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-04-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $135 funded + $0 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_600: PASS

Plan: ad_63 scope_1445 $50, ad_64 scope_1446 $80; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-09-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $10 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_601: PASS

Plan: ad_13 scope_1361 $130; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-06-06; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_602: PASS

Plan: ad_131 scope_1047 $120; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-08-28; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_603: PASS

Plan: ad_67 scope_1050 $145; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_604: PASS

Plan: ad_71 scope_644 $150; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-05-21; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_605: PASS

Plan: ad_68 scope_1053 $72, ad_68 scope_1054 $35; $38 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-12-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $107 funded + $38 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_606: PASS

Plan: ad_50 scope_1364 $125; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-12-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_607: PASS

Plan: ad_37 scope_1367 $155; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-11-08; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_608: PASS

Plan: ad_29 scope_1056 $145; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-03-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_609: PASS

Plan: ad_140 scope_646 $65; $65 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $65 funded + $65 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_610: PASS

Plan: ad_123 scope_1369 $155; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-06-19; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_611: PASS

Plan: ad_135 scope_1058 $125; $0 unallocated.

- Evidence: 19 cited records exist; nothing dated after 2026-10-09; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 4 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_612: PASS

Plan: ad_197 scope_1371 $145; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-03-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_612 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_613: PASS

Plan: ad_180 scope_225 $145; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-02-07; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_613 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $145 funded + $0 unallocated = $145 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_614: PASS

Plan: ad_21 scope_1373 $116; $19 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-12-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $116 funded + $19 unallocated = $135 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_617: PASS

Plan: ad_92 scope_1066 $125; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-09-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $125 funded + $0 unallocated = $125 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_618: PASS

Plan: ad_41 scope_1447 $95, ad_42 scope_1448 $65; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-03-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_619: PASS

Plan: ad_82 scope_647 $80; $80 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-07-01; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $80 funded + $80 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_620: PASS

Plan: ad_64 scope_1068 $70, ad_64 scope_1069 $35; $35 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-09-16; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $105 funded + $35 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_621: PASS

Plan: ad_85 scope_648 $120; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_622: PASS

Plan: ad_97 scope_1070 $130; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-15; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_624: PASS

Plan: ad_117 scope_1074 $150; $0 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-07-17; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_625: PASS

Plan: ad_76 scope_1375 $128; $27 unallocated.

- Evidence: 15 cited records exist; nothing dated after 2026-04-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $128 funded + $27 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_626: PASS

Plan: ad_81 scope_649 $160; $0 unallocated.

- Evidence: 13 cited records exist; nothing dated after 2026-07-03; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $160 funded + $0 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_627: PASS

Plan: ad_203 scope_1377 $130; $0 unallocated.

- Evidence: 22 cited records exist; nothing dated after 2026-11-13; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_627 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_628: PASS

Plan: ad_81 scope_1449 $60, ad_82 scope_1450 $90; $10 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-07-01; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $10 unallocated = $160 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_629: PASS

Plan: ad_76 scope_1078 $77; $78 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-04-23; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $77 funded + $78 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_631: PASS

Plan: ad_97 scope_1451 $80, ad_98 scope_1452 $50; $0 unallocated.

- Evidence: 18 cited records exist; nothing dated after 2026-10-14; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 3 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_632: PASS

Plan: ad_168 scope_194 $155; $0 unallocated.

- Evidence: 14 cited records exist; nothing dated after 2026-04-25; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_632 analyzed by arm; proposed test changes one thing and states cost, limit and switch rule; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_634: PASS

Plan: ad_37 scope_653 $155; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-04; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $155 funded + $0 unallocated = $155 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_635: PASS

Plan: ad_139 scope_654 $130; $0 unallocated.

- Evidence: 10 cited records exist; nothing dated after 2026-11-11; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; no recorded A/B test to analyze; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $130 funded + $0 unallocated = $130 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_638: PASS

Plan: ad_188 scope_1453 $150; $0 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_638 analyzed by arm; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $150 funded + $0 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_639: PASS

Plan: no spend; $150 unallocated.

- Evidence: 17 cited records exist; nothing dated after 2026-05-22; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_639 analyzed by arm; no new test needed for this question; creative details cited and inside the served window; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $0 funded + $150 unallocated = $150 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped; funded creative meets the signed placement requirement.

### case_640: PASS

Plan: ad_189 scope_1458 $120; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_640 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_641: PASS

Plan: ad_190 scope_1460 $120; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-11-20; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_641 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $120 funded + $0 unallocated = $120 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_642: PASS

Plan: ad_191 scope_1462 $140; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_642 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.

### case_643: PASS

Plan: ad_107 scope_1464 $140; $0 unallocated.

- Evidence: 12 cited records exist; nothing dated after 2026-10-24; brief, scope, delivery, outcome, secondary and limit records cited for every funded option.
- Reasoning: 2 metric rows recomputed from raw tables and equal; every eligible option reported; recorded A/B test ab-test_643 analyzed by arm; no new test needed for this question; rationale names every funded ad; every dollar figure in the rationale is traceable.
- Decision: $140 funded + $0 unallocated = $140 budget; funded options are eligible, settled, inside the secondary limit and inside every cap; no passing option with a lower cost per outcome was skipped.
