"""Model steps that work on text: placement checks, creative ideas, test designs and the final wording."""
import json
import re

JUDGE_SCHEMA = {"type": "ARRAY", "items": {"type": "OBJECT", "required": ["case_id", "ad_id", "reason", "reference", "meets"], "properties": {
    "case_id": {"type": "STRING"}, "ad_id": {"type": "STRING"}, "reason": {"type": "STRING"},
    "reference": {"type": "STRING"}, "meets": {"type": "BOOLEAN"}}}}

JUDGE_PROMPT = """You check whether ad creatives meet a signed placement requirement.
The attached files are the ads, in the order of the numbered list in each case's "attached". Videos are cut to the part that was served, so judge only what you can see in them.
For every ad in every case, compare the requirement with the attached creative, the written observations, the copy and the CTA.
- meets = true only when every condition in the requirement is satisfied by this ad. Copy cannot stand in for something that must be visible in the artwork.
- The requirement describes the creative in the client's own words, not as a quote. Accept a paraphrase of what the copy says or what the artwork shows. Reject only when the ad carries a different message, subject, label, finish, offer or CTA.
- Judge each ad on its own. If the requirement excludes a kind of creative, an ad of that kind does not meet it.
- A condition about how the creative must be trafficked (unchanged caption, offer stays as served) is met unless the evidence contradicts it.
- reason: one plain sentence naming the deciding detail.
- reference: the exact timestamp range (as written in the observations), image detail, or line of copy that decides it. Quote it. Never write a field name such as "copy" or "viewers_saw".
Return one object per ad per case.

CASES
"""

WRITE_SCHEMA = {"type": "ARRAY", "items": {"type": "OBJECT", "required": ["case_id", "rationale", "creative_recommendations"], "properties": {
    "case_id": {"type": "STRING"},
    "rationale": {"type": "STRING"},
    "creative_recommendations": {"type": "ARRAY", "items": {"type": "OBJECT", "required": ["ad_variant_id", "element", "proposed_change", "reference", "reason"], "properties": {
        "ad_variant_id": {"type": "STRING"}, "element": {"type": "STRING"}, "proposed_change": {"type": "STRING"},
        "reference": {"type": "STRING"}, "reason": {"type": "STRING"}}}},
    "proposed_test": {"type": "OBJECT", "nullable": True, "required": ["arm_a", "arm_b", "varied", "unchanged_parts"], "properties": {
        "arm_a": {"type": "STRING"}, "arm_b": {"type": "STRING"}, "varied": {"type": "STRING"},
        "unchanged_parts": {"type": "ARRAY", "items": {"type": "STRING"}}}}}}}

WRITE_PROMPT = """You are the campaign planner at a marketing agency, writing to a client. The decision is already made. The FACTS are correct and complete. You explain them and, when asked, suggest creative work.

For each case return:
1. rationale: 2 to 5 short, concrete sentences, at most 90 words. Answer the client's actual question, every part of it, in the order that matters to them. Say which ad gets how much money in which market, and the one number that decides it. Then name the option a client would ask about (usually the cheaper one that fails, or the next best) and the exact reason it lost. If a result is pending, give its due date. If money is left over, say why.
   - Use only numbers that appear in the FACTS. Never do your own arithmetic.
   - Name the metric in words ("its 17.39% late-order rate misses the 6% limit"), never "the secondary limit" or "passed every check".
   - No filler and no generic ending such as "the plan would change if results change". Mention what would change the plan only if the client asked or a dated result is due.
   - Write naturally. Do not copy FACTS wording, and avoid stock phrases such as "runner-up", "ranks behind", "gets the money" or "no room is left". Give the mismatch itself when you reject a benchmark (different event, window, placement or definition).
   - If the question is yes or no, answer yes or no first. Say "pending" only about the ad whose result is pending.
   - A pending result is neither good nor bad. Credit one creative element only if the FACTS say it is the only recorded difference.
2. creative_recommendations: if WANT_CREATIVE is "none" return []. Otherwise return exactly one item (two only if the question asks for two things), doing what WANT_CREATIVE says.
   - proposed_change is an instruction a designer can act on today. For a copy edit, write the new line in full inside quotation marks. For a video edit, name the shot and its timestamp.
   - reference quotes the line of copy, image detail or timestamp in CREATIVES that the idea is based on.
   - ad_variant_id is the real ad ID, or "null" for a brand-new ad.
3. proposed_test: if WANT_TEST is "none" return null. Otherwise one clean A/B test of the same edit. arm_a is the current ad with its ID. arm_b is the same ad with exactly ONE change, described specifically (include the new line or the shot). varied names that one thing. unchanged_parts lists the creative parts that stay the same, such as body copy, video, image, CTA. Do not list the part that changes.

Creative rules: do what the question asks, not an unrelated idea. Only use things the client's own copy or footage supports. Never invent an offer, price, discount, feature or scene. Keep the placement requirement satisfied. For an idea taken from a peer ad, borrow the approach, not the peer's offer or claim. Do not use em dashes.

EXAMPLES of the expected quality (other clients):
- rationale: "Keep the Seattle ad. Its cheaper rival costs $3.64 per verified workflow, but its 8.33% failure rate misses the 6% limit. The signed cap leaves enough for two $25 test arms and $10 to spare."
- rationale: "Use the one-cup oolong still at $2 per fulfilled pickup and 2% cancellations. The test also changed flavor, so cup count needs its own test."
- creative: element "second sentence of the copy", proposed_change "Replace the second sentence with “In your practice organization, compare the generated release notes with the expected output.”", reference "Run the assigned steps and check the result in your practice organization.", reason "Name the exact check users need to complete."
- creative: element "video opening", proposed_change "Open with the phone shot and the on-screen line “Order ahead in the app.”", reference "00:03–00:04", reason "The phone shot gives viewers a clear next step."
- test: arm_a "ad_139 with its current verification instruction", arm_b "ad_139 with the second sentence spelling out the expected-output check", varied "Wording of the verification instruction in the second sentence".

CASES
"""


def batches(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


def judge(llm, cases, media):
    """Check one batch of cases with the served creatives attached. Returns {case_id: {ad: verdict}}."""
    out = {}
    for v in llm.json("judge", JUDGE_PROMPT + json.dumps(cases, ensure_ascii=False, indent=1), JUDGE_SCHEMA, media, cases=[c["case_id"] for c in cases]):
        out.setdefault(v["case_id"], {})[v["ad_id"]] = {k: v[k] for k in ("meets", "reason", "reference")}
    return out


def write(llm, group):
    """Word one batch of cases. Returns {case_id: answer}."""
    ids = [p["case_id"] for p in group]
    got = llm.json("write", WRITE_PROMPT + json.dumps(group, ensure_ascii=False, indent=1), WRITE_SCHEMA, cases=ids)
    return {v["case_id"]: v for v in got if v["case_id"] in ids}


def numbers(text):
    text = re.sub(r"\b(?:ad|scope|delivery|arm|case|campaign|outcome-report|secondary-report|ad-limit|ab-test)_\d+", " ", text, flags=re.I)
    return {x.replace(",", "").rstrip(".") for x in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}


def unsupported_numbers(text, facts):
    """Numbers in the wording that the facts do not contain. Rounded forms of a fact are accepted."""
    have = numbers(facts)
    vals = [float(h) for h in have]
    bad = []
    for n in sorted(numbers(text)):  # sorted: the same text must always give the same message, and so the same saved answer
        if n in have or float(n) in (0, 1, 2, 3, 4) or float(n) in vals:
            continue
        places = len(n.split(".")[1]) if "." in n else 0
        if any(round(v, places) == float(n) for v in vals):
            continue
        bad.append(n)
    return bad


def unknown_ids(text, pack):
    """Record and ad IDs in the text that this case never mentions (a mistyped or invented ID)."""
    known = json.dumps(pack, ensure_ascii=False).lower()
    return sorted({i for i in re.findall(r"\b[a-z][a-z-]*_\d+\b", text.lower()) if i not in known})


def idea_problems(answer, pack, plan):
    """What is wrong with the creative edit or the test design. Empty string = nothing found."""
    if not answer:
        return ""
    out, test = [], answer.get("proposed_test")
    ideas = json.dumps({k: v for k, v in answer.items() if k != "rationale"}, ensure_ascii=False)
    bad = unknown_ids(ideas, pack)
    if bad:
        out.append("These IDs do not belong to this case: " + ", ".join(bad) + ". Use only ads listed in FACTS.")
    if test:
        open_regions = {r["region"] for r in plan["rows"] if r["eligible"]}
        closed = sorted({r["region"] for r in plan["rows"]} - open_regions)
        named = [x for x in closed if x.lower() in (test["arm_a"] + " " + test["arm_b"]).lower()]
        if named:
            out.append(f"The test is placed in {', '.join(named)}, which is not eligible. Run it in {' or '.join(sorted(open_regions))}.")
    return " ".join(out)


def problems(answer, pack, plan):
    """What is wrong with the rationale, in words the model can act on. Empty string = nothing found."""
    if not answer:
        return "The earlier answer was missing."
    text, out = answer["rationale"], []
    bad = unsupported_numbers(text, json.dumps(pack, ensure_ascii=False))
    if bad:
        out.append("These numbers are not in the FACTS: " + ", ".join(bad) + ".")
    wrong = unknown_ids(text, pack)
    if wrong:
        out.append("These IDs are not in the FACTS: " + ", ".join(wrong) + ". Copy record IDs exactly.")
    silent = {r["ad"] for r, _ in plan["funded"]} - set(re.findall(r"ad_\d+", text.lower()))
    if silent:
        out.append("Name the funded ads " + ", ".join(sorted(silent)) + " by ID.")
    for sentence in re.split(r"(?<=[.;])\s+", text):
        plain = sentence.lower().replace(plan["req"]["secondary_metric"].replace("_", " "), "rate")
        ads = set(re.findall(r"ad_\d+", plain))
        rows = [r for r in plan["rows"] if r["ad"] in ads and r["eligible"]]
        if re.search(r"\b(pending|unsettled|unresolved)\b", plain) and rows and all(r["n_status"] == r["sec_status"] == "confirmed" for r in rows):
            out.append(f"This sentence calls a result pending, but the results of {', '.join(sorted(ads))} are settled: {sentence}")
        if re.search(r"\b(miss(es|ed)?|fails the|failed the|exceed(s|ed)?|over the limit)\b", plain):
            shown = {float(x) for x in re.findall(r"(\d+(?:\.\d+)?)%", sentence)} - {float(plan["req"]["limit"])}
            hit = [r for r in plan["rows"] if r["rate"] is not None and round(r["rate"], 2) in shown]
            if hit and not any(r["meets"] is False for r in hit):
                out.append(f"This sentence says a result misses the limit, but {hit[0]['ad']} passes it: {sentence}")
    if re.search(r"secondary limit|passes? every check|all checks", text):
        out.append("Name the metric and its limit instead of 'secondary limit' or 'every check'.")
    if len(text.split()) > 115:
        out.append("Too long. Use at most 90 words.")
    return " ".join(out)
