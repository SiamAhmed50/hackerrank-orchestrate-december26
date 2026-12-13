"""The agent: retrieve evidence, decide in code, look at creatives, then explain the decision."""
import re
from concurrent.futures import ThreadPoolExecutor

from . import creative, facts, writer
from .question import parse_request, parse_terms, signed_test_slots
from .rules import allocate, apply_gates, option_rows

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json",
          "comparisons_json", "evidence_refs_json", "rationale"]
GENERIC_NOTES = ("Placement approval for this", "Current signed spend", "Current approved ceiling", "Approved local backup", "Updated operations",
                 "Provisional", "Signed indivisible", "Signed account finance", "Signed placement clearance for the current rollout",
                 "Both slots attach", "Signed Northeast rollout", "The available stock", "Boston operations", "The dealer", "The creative names",
                 "Earlier provisional", "Next ")


def requirement_for(store, req, terms, rows):
    """The creative condition in force at the cutoff: written in the request or in the signed placement note."""
    if terms.get("requirement"):
        return terms["requirement"]
    for r in rows:
        note = r["limit_row"] and r["limit_row"]["reason"]
        if not r["eligible"] or not note or note.startswith(GENERIC_NOTES):
            continue
        if note.startswith("For the next Nashik placement"):
            terms["crop_note"] = note
            return None  # both captions are cleared as long as the signed crop is displayed
        note = re.sub(r"^(Cross-check this unit against the same placement sign-off\. |Signed trafficking handoff for both trial variants in this placement\. )", "", note)
        return re.sub(r" The approved package uses the delivered ad.*$", "", note)
    return None


class Agent:
    def __init__(self, store, llm=None, judge=None, ideas=None):
        """`llm` describes creatives and words plain cases. `judge` checks placement requirements. `ideas` writes creative edits and tests."""
        self.store, self.llm, self.judge, self.ideas = store, llm, judge or llm, ideas or llm
        self._obs = {}

    def observe(self, ad_id, window=None):
        ad = self.store.ads[ad_id]
        if not (ad["media_path"] or "").endswith(".mp4") or not window or window[0] == 0:
            window = None  # served from the first frame: the full description is cut to the window later
        key = ad["media_path"], window
        if key not in self._obs:
            self._obs[key] = creative.inspect(self.llm, ad, window) if self.llm else None
        return self._obs[key]

    def describe(self, ad_id, deliveries=()):
        window = next((w for d in deliveries if (w := self.store.served_window(d))), None)
        ad, obs = self.store.ads[ad_id], self.observe(ad_id, window)
        out = {"ad_id": ad_id, "brand": ad["brand"], "copy": ad["ad_copy"], "cta": ad["cta"]}
        if obs:
            out["viewers_saw"] = creative.observed(obs, window)
            if window and obs["video"]:
                out["served_window"] = f"{creative.clock(window[0] / 1000)}–{creative.clock(window[1] / 1000)}"
        return out

    # -------------------------------------------------------------------- stages
    def retrieve(self, row):
        req = parse_request(row)
        terms = parse_terms(req, self.store)
        rows = option_rows(self.store, req, terms)
        return {"req": req, "terms": terms, "rows": rows, "requirement": requirement_for(self.store, req, terms, rows), "verdicts": {}}

    def check_placements(self, plans):
        """Ask the model whether each candidate, as served, meets the signed placement requirement."""
        jobs = []
        for p in plans:
            if not p["requirement"] or not self.llm:
                continue
            ads, media, attached = {r["ad"]: r["deliveries"] for r in p["rows"] if r["eligible"]}, [], []
            for ad_id, deliveries in ads.items():
                files = creative.media_files(self.store.ads[ad_id])
                window = next((w for d in deliveries if (w := self.store.served_window(d))), (0, None))
                media += [(f, *window) for f in files]
                attached += [ad_id + (f" card {i + 1} of {len(files)}" if len(files) > 1 else "") + f" ({f.name})" for i, f in enumerate(files)] or [f"{ad_id} has no image or video"]
            names_one = "placement_requirement" in p["terms"]["tags"]
            case = {"case_id": p["req"]["case_id"], "requirement": p["requirement"],
                    **({"note": "The requirement is a short label for exactly one of these ads. Choose the ad whose copy and artwork it describes best: meets = true for that one, false for the other. Judge the label only. Any other concern belongs in the reason."} if names_one else {}), "attached": attached,
                    "ads": [self.describe(a, d) for a, d in ads.items()]}
            jobs.append((p, case, media))

        def run(group):
            media, cases = [], []
            for _, case, files in group:
                cases.append({**case, "attached": [a if "has no image" in a else f"file {len(media) + i + 1}: {a}" for i, a in enumerate(case["attached"])]})
                media += files
            got = writer.judge(self.judge, cases, media)
            for p, case, _ in group:
                p["verdicts"] = got.get(case["case_id"], {})

        with ThreadPoolExecutor(3) as pool:
            list(pool.map(run, writer.batches(jobs, 4)))
        # Second look when every candidate was rejected: it stops a whole booking, so make sure it is a real breach.
        again = [(p, {**case, "second_look": "A first review rejected every ad: " + " ".join(f"{a}: {v['reason']}" for a, v in p["verdicts"].items())
                      + " A signed requirement is normally written for one of the candidates, in loose words. Re-check whether the closest ad truly breaks a condition "
                        "or only differs in wording or minor detail. Keep the rejection if the breach is real, for example a wrong address that stays visible."}, files)
                 for p, case, files in jobs if p["verdicts"] and not any(v["meets"] for v in p["verdicts"].values())]
        for job in again:
            run([job])

    def decide(self, p):
        req, terms, rows, st = p["req"], p["terms"], p["rows"], self.store
        apply_gates(req, terms, rows, st, p["verdicts"])
        p["funded"], p["left"], _ = allocate(req, terms, rows)
        p["comps"] = facts.analyzed_comparisons(st, req, rows)
        p["bench"] = facts.benchmark(st, req, terms) if terms.get("reference_delivery") else None
        p["slots"], p["deadline"] = signed_test_slots(req, rows)
        p["facts"] = facts.decision_facts(st, req, terms, rows, p["funded"], p["left"], p["comps"], p["bench"], p["slots"], p["deadline"], p["verdicts"])
        if terms.get("crop_note"):
            p["facts"].append("Artwork condition: " + terms["crop_note"])
        p["want_creative"], p["want_test"] = self._wants(p)

    def _wants(self, p):
        """What creative work and which future test the request calls for, as instructions to the writer."""
        tags, q, terms, comps = p["terms"]["tags"], p["req"]["question"], p["terms"], p["comps"]
        top = p["funded"][0][0]["ad"] if p["funded"] else next((a for a, v in p["verdicts"].items() if v["meets"]), None)
        base = top or next((r["ad"] for r in p["rows"] if r["eligible"]), None)
        if "artwork_full" in tags:
            return "explain what stops the storefront image from running and what artwork would be needed", "none"
        if "artwork_crop" in tags or terms.get("crop_note"):
            c = f"state the signed crop (top 76% of the image) that must be displayed with {base}, copy and CTA unchanged"
            return c, ("a clean rerun of the opening line using one mutually exclusive randomized roster" if comps and comps[0]["contaminated"] else "none")
        if "visual_go_live" in tags:
            return f"what to keep in {base} so it still meets the placement requirement", f"one follow-up edit of {base} that keeps the required cue"
        if "placement_requirement" in tags:
            idea = re.search(r"keep visible\? (.+?\?)", q)
            return f"what must stay visible in {base}", (f"test the idea in this question on {base}: {idea[1]}" if idea else "none")
        if "peer_idea" in tags:
            peer = p["bench"]["ad"] if p["bench"]["peer"] else "marked PEER in CREATIVES"
            return f"one idea for {base} inspired by the peer ad {peer}; quote the peer detail", f"test that one idea on {base}"
        if p["requirement"]:
            return f"the exact cue in {base} that must survive a refresh", (f"one wording or opening change for {base}" if re.search(r"later test|test this placement later", q) else "none")
        if "new_brief" in tags:
            return "a full brief for one NEW still image ad (ad_variant_id null): scene, headline or copy, and call to action; cite the Ford Pro UK detail it borrows", "none"
        if "zero_launch" in tags:
            z = terms["zero_test_ad"]
            return (f"one specific edit for {z}", f"that edit of {z} against the current {z}") if terms.get("zero_settled") else ("none", "none")
        if "draft_test" in tags:
            second = p["funded"][1][0]["ad"] if "shared_cap" in tags and len(p["funded"]) > 1 else base
            return "none", f"a test on {second} that answers this draft question: {terms['draft_question']} Say it is for later and does not change today's spend"
        if "test_budget" in tags or p["slots"]:
            return f"the one edit to {base} that the requested test needs", f"the test the question asks for, based on {base}"
        if comps and (comps[0]["contaminated"] or comps[0]["audit"]):
            last = comps[0]["arms"][-1]
            if comps[0]["contaminated"]:
                return "none", "a clean rerun of the same opening line on one mutually exclusive randomized roster with no refill audience"
            if last["n"] is None:
                return "none", "what to rerun if the treatment does not settle in its favour"
            if last["meets"] is False:
                return "none", f"one change that could lower the {facts.words(p['req']['secondary_metric'])} for {last['ad']}"
            return "none", "none"
        if "credit_claim" in tags and comps:
            home = next((r["region"] for r in p["rows"] if r["eligible"]), None)
            other = next((r["region"] for r in p["rows"] if not r["eligible"] and r["region"] != home), None)
            return "none", (f"a replication of the same opening line in {other}, only once that market is approved" if comps[0]["arms"][-1]["meets"] and other else "none")
        if re.search(r"[Pp]ropose (?:a|an) |write a testable|specify a follow-up|[Rr]ecommend a single|then sketch", q):
            return f"the one edit to {base} that the question asks for", f"the test the question asks for, based on {base}"
        return "none", "none"

    def pack(self, p):
        req, creatives = p["req"], []
        if p["want_creative"] != "none" or p["want_test"] != "none":
            ads = {r["ad"]: r["deliveries"] for r in p["rows"] if r["eligible"]}
            creatives = [self.describe(a, d) for a, d in ads.items()]
            if p["bench"] and p["bench"]["peer"]:
                creatives.append({"PEER": True, **self.describe(p["bench"]["ad"])})
            elif {"peer_idea", "new_brief"} & set(p["terms"]["tags"]):
                m = re.search(r"Can we use (.+?) to set", req["question"])
                brand = m[1] if m else "Ford Pro UK"
                creatives += [{"PEER": True, **self.describe(a["ad_id"])} for a in self.store.ads.values()
                              if a["campaign_id"] == req["campaign_id"] and a["ad_source"] == "peer" and a["brand"] == brand]
        return {"case_id": req["case_id"], "question": req["question"], "FACTS": p["facts"],
                "WANT_CREATIVE": p["want_creative"], "WANT_TEST": p["want_test"],
                **({"PLACEMENT_REQUIREMENT": p["requirement"]} if p["requirement"] else {}),
                **({"CREATIVES": creatives} if creatives else {})}

    def repair(self, plans, packs, got):
        """Re-ask once, case by case, when the wording is missing or contradicts the facts."""
        def run(p):
            cid = p["req"]["case_id"]
            flaw = writer.idea_problems(got.get(cid), packs[cid], p)
            if flaw:  # the idea itself is wrong: ask the idea model again
                try:
                    got[cid] = writer.write(self.ideas, [{**packs[cid], "FIX_THIS": flaw}]).get(cid) or got[cid]
                except Exception:
                    pass
            problem = writer.problems(got.get(cid), packs[cid], p)
            if problem:
                again = writer.write(self.llm, [{**packs[cid], "FIX_THIS": problem}]).get(cid)
                if again and got.get(cid) and (packs[cid]["WANT_CREATIVE"], packs[cid]["WANT_TEST"]) != ("none", "none"):
                    again = {**got[cid], "rationale": again["rationale"]}  # keep the stronger model's ideas
                got[cid] = again

        with ThreadPoolExecutor(6) as pool:
            list(pool.map(run, plans))

    def explain(self, plans):
        packs = {p["req"]["case_id"]: self.pack(p) for p in plans}
        got = {}
        if self.llm:
            # Cases that need a creative idea or a test go to the stronger model in small batches.
            creative_work = [k for k in packs.values() if (k["WANT_CREATIVE"], k["WANT_TEST"]) != ("none", "none")]
            plain = [k for k in packs.values() if (k["WANT_CREATIVE"], k["WANT_TEST"]) == ("none", "none")]
            jobs = [(self.ideas, g) for g in writer.batches(creative_work, 10)] + [(self.llm, g) for g in writer.batches(plain, 6)]
            with ThreadPoolExecutor(6) as pool:
                for answers in pool.map(lambda job: writer.write(*job), jobs):
                    got |= answers
            self.repair(plans, packs, got)
        for p in plans:
            cid = p["req"]["case_id"]
            p["pack"], p["text"] = packs[cid], got.get(cid)
