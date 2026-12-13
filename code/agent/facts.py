"""Build the facts for one request: what was found, what was computed, and what each number means.

Everything here is deterministic. The writer model may only re-word these facts.
"""
import datetime as dt
import re

from .creative import clock, media_files

PRIMARY_UNIT = {"cost_per_outcome": "USD", "max_confirmed_outcomes": "count", "net_value": "USD"}


NAMES = [("ai factory", "AI Factory"), ("kangoo e tech", "Kangoo E-Tech"), ("air monarch iv", "Air Monarch IV"), ("coastal collection", "Coastal Collection"),
         ("creme bar", "Creme Bar"), ("soundgear clips", "Soundgear Clips"), ("apple", "Apple"), ("fold8", "Fold8"), ("stack case", "Stack case"),
         ("test mode", "test-mode"), ("live mode", "live-mode"), ("in store", "in-store"), ("no show", "no-show"), ("seven day", "seven-day"), ("qr", "QR"),
         ("trade in", "trade-in"), ("first order", "first-order"), ("post publish", "post-publish"), ("stock related", "stock-related"), ("first attempt", "first-attempt")]


def money(x):
    return f"${x:,.2f}".replace(".00", "")


def pct(x):
    return f"{x:.2f}".rstrip("0").rstrip(".") + "%"


def words(event):
    text = " " + event.replace("_", " ") + " "
    for a, b in NAMES:
        text = text.replace(f" {a} ", f" {b} ")
    return text.strip()


def day(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d:%b} {d.day}"


def rate_text(r):
    if r["rate"] is None:
        return f"secondary result {r['sec_status']}"
    return f"{pct(r['rate'])} ({r['sec_n']} of {r['sec_d']})"


def primary_text(req, r):
    if r["n"] is None:
        return f"no confirmed outcome count yet on {money(r['spend'])} of spend"
    if not r["n"]:
        return f"zero settled outcomes on {money(r['spend'])}"
    base = f"{money(r['cpo'])} per outcome ({money(r['spend'])} for {r['n']})"
    if req["objective"] == "net_value" and r.get("net") is not None:
        base += f" and {money(r['net'])} historical net value" if r["net"] >= 0 else f" and a {money(-r['net'])} historical net loss"
    return base


# ---------------------------------------------------------------- completed comparisons
def analyzed_comparisons(store, req, rows):
    out = []
    tests = {}
    for s in store.case_scopes[req["case_id"]]:
        for d in store.scope_deliveries(s["scope_id"], req["as_of"]):
            for a in store.ab_by_delivery.get(d["delivery_id"], []):
                if a["reported_on"] <= req["as_of"]:
                    tests.setdefault(a["comparison_id"], []).append((a, d, s))
    for cid, items in sorted(tests.items()):
        arms = {}
        for a, d, s in items:
            arm = arms.setdefault(a["arm_id"], {"arm": a["arm_id"], "ad": d["ad_id"], "dels": [], "audit": a["assignment_method"], "change": a["changed_element"], "held": a["held_fixed"]})
            o = store.outcome(d["delivery_id"], req["success_event"], req["as_of"])
            x = store.secondary_report(d["delivery_id"], req["secondary_metric"], req["as_of"])
            arm["dels"].append({"id": d["delivery_id"], "spend": d["spend_usd"], "n": o and o["count"],
                                "o_id": o and o["report_id"], "s_id": x and x["report_id"],
                                "sn": x and x["numerator"], "sd": x and x["denominator"], "main": bool(s["eligible"]),
                                "settles": (o and o["settles_on"]) or (x and x["settles_on"]),
                                "window": store.served_window(d["delivery_id"])})
        arms = [arms[k] for k in sorted(arms)]
        contaminated = any(not x["main"] for a in arms for x in a["dels"])
        for a in arms:
            use = a["dels"] if not contaminated else [x for x in a["dels"] if x["main"]]
            a["spend"] = round(sum(x["spend"] for x in use), 2)
            a["n"] = None if any(x["n"] is None for x in use) else sum(x["n"] for x in use)
            ok = all(x["sn"] is not None and x["sd"] for x in use)
            a["sn"], a["sd"] = (sum(x["sn"] for x in use), sum(x["sd"] for x in use)) if ok else (None, None)
            a["rate"] = 100 * a["sn"] / a["sd"] if ok else None
            a["cpo"] = a["spend"] / a["n"] if a["n"] else None
            a["meets"] = None if a["rate"] is None else (a["rate"] <= req["limit"] + 1e-9 if req["secondary_operator"] == "<=" else a["rate"] >= req["limit"] - 1e-9)
        varied = _varied(store, arms)
        out.append({"id": cid, "arms": arms, "varied": varied, "contaminated": contaminated,
                    "isolated": len(varied) == 1 and not contaminated, "held_fixed": _held(arms, varied),
                    "audit": re.sub(r"^.*?delivery\. (Scope recorded separately from the main panel\. )?", "", arms[0]["audit"]) if "delivery. " in arms[0]["audit"] else "",
                    "opening_line": next((m[1] for a in arms[1:] if (m := re.search(r"adds “(.+?)”", a["change"]))), None)})
    return out


def _varied(store, arms):
    """Compare the delivered units themselves, then fall back on the recorded change."""
    a, b = store.ads[arms[0]["ad"]], store.ads[arms[-1]["ad"]]
    v = []
    note = " ".join(x["change"] for x in arms)
    if "language from" in note:
        v.append("language of the ad copy (" + re.search(r"language from (\w+ to \w+)", note)[1] + ")")
    elif a["ad_copy"] != b["ad_copy"]:
        v.append("added opening line in the ad copy" if (b["ad_copy"] or "").endswith(a["ad_copy"] or "-") else "ad copy")
    if (a["cta"] or "") != (b["cta"] or ""):
        v.append(f"CTA label ({a['cta'] or 'none'} versus {b['cta'] or 'none'})")
    if [f.name for f in media_files(a)] != [f.name for f in media_files(b)]:
        v.append("image or video asset")
    elif arms[0]["dels"][0]["window"] != arms[-1]["dels"][0]["window"]:
        v.append("served portion of the same video")
    return v or ["recorded creative change"]


def _held(arms, varied):
    text = arms[0]["held"].lower()
    items = [("audience", "audience"), ("placement", "placement"), ("channel", "placement"), ("delivery dates", "delivery dates"), ("offer", "offer"),
             ("destination", "destination"), ("media asset", "media asset"), ("same media", "media asset"), ("original body copy", "original body copy"), ("cta", "CTA label"), ("arm spend", "arm spend")]
    out = []
    for key, label in items:
        if key in text and label not in out and not any(label.split()[0].lower() in v.lower() for v in varied):
            out.append(label)
    return out or ["audience", "placement"]


def finding(req, c):
    ev, bits = words(req["success_event"]), []
    for a in c["arms"]:
        rate = f"{pct(a['rate'])} ({a['sn']} of {a['sd']})" if a["rate"] is not None else "secondary result pending until " + day(max(x["settles"] for x in a["dels"] if x["settles"])) if any(x["settles"] for x in a["dels"]) else "no secondary result"
        verdict = {True: "passes", False: "misses", None: "is unresolved against"}[a["meets"]]
        if a["n"] is None:
            due = max((x["settles"] for x in a["dels"] if x["settles"]), default=None)
            core = f"{money(a['spend'])} spent, qualifying count pending" + (f" until {day(due)}" if due else "")
        else:
            core = f"{money(a['spend'])} for {a['n']}" + (f", {money(a['cpo'])} each" if a["cpo"] else "")
        ids = ", ".join(x["id"] for x in a["dels"] if x["main"] or not c["contaminated"])
        bits.append(f"{a['arm']} ({a['ad']}; {ids}): {core}; {rate} {verdict} the {pct(req['limit'])} limit.")
    tail = f" Outcomes are {ev}."
    if c["contaminated"]:
        extra = [x for a in c["arms"] for x in a["dels"] if not x["main"]]
        tail += " " + "; ".join(f"{x['id']} ({money(x['spend'])}, {x['n']} outcomes)" for x in extra) + " came from outside the randomized panel and is not pooled. The assignment audit failed, so the test does not show that the edit caused a lift."
    elif any(a["n"] is None or a["rate"] is None for a in c["arms"]):
        tail += " One arm is unsettled, so no winner can be called at the cutoff."
    else:
        a, b = c["arms"][0], c["arms"][-1]
        if a["cpo"] and b["cpo"]:
            win = b if b["cpo"] < a["cpo"] else a
            tail += f" {win['ad']} had the lower cost per outcome."
        tail += f" The {c['varied'][0]} is the only recorded difference, so the result can be credited to it for this audience and placement." if c["isolated"] else " Several things changed together (" + ", ".join(c["varied"]) + "), so the result belongs to the full ads, not to one element."
    return " ".join(bits) + tail


# ---------------------------------------------------------------- reference extracts
def benchmark(store, req, terms):
    """Is the reference extract comparable with the client's own eligible delivery?"""
    ref = store.deliveries[terms["reference_delivery"]]
    rs, rad = store.scopes[ref["scope_id"]], store.ads[ref["ad_id"]]
    strip = lambda t: re.sub(r"\s*Reporting window.*", "", t or "")
    win = lambda t: [dt.date.fromisoformat(x) for x in re.findall(r"\d{4}-\d\d-\d\d", t or "")]
    ref_rows = [o for o in store.outcomes[ref["delivery_id"]] if o["reported_on"] <= req["as_of"]]
    eng = next(o for o in ref_rows if o["stage"] == "funnel" and "window" in (o["measurement_definition"] or ""))
    issues, client = [], None
    for s in store.case_scopes[req["case_id"]]:
        if not s["eligible"]:
            continue
        for d in store.scope_deliveries(s["scope_id"], req["as_of"]):
            for o in store.outcomes[d["delivery_id"]]:
                if o["reported_on"] <= req["as_of"] and "Reporting window" in (o["measurement_definition"] or ""):
                    client = (s, d, o)
    same_event = False
    if client:
        s, d, o = client
        same_event = o["event"] == eng["event"]
        if not same_event:
            issues.append(f"it reports {words(eng['event'])}s while the client reports {words(o['event'])}s")
        elif strip(o["measurement_definition"]) != strip(eng["measurement_definition"]):
            issues.append("its count is defined differently: " + strip(eng["measurement_definition"]).rstrip("."))
        a, b = win(eng["measurement_definition"]), win(o["measurement_definition"])
        la, lb = (a[1] - a[0]).days + 1, (b[1] - b[0]).days + 1
        if la != lb:
            issues.append(f"it covers {la} days against the client's {lb}")
        for k, label in (("region", "region"), ("audience", "audience"), ("channel", "placement"), ("os", "device environment"), ("language", "language")):
            if s[k] != rs[k]:
                issues.append(f"its {label} differs ({rs[k]} versus {s[k]})")
    if "partial" in (eng["measurement_definition"] or "") or "incomplete" in (eng["measurement_definition"] or ""):
        issues.append("its final day is a partial export")
    den = next((o for o in ref_rows if o["event"] == "landing_page_session"), None)
    rate = 100 * eng["count"] / (den["count"] if den else ref["impressions"])
    peer = rad["ad_source"] == "peer"
    outcome = next((o for o in ref_rows if o["stage"] == "outcome"), None)
    same_outcome = bool(outcome and outcome["event"] == req["success_event"])
    what = f"{eng['count']:,} of {(den['count'] if den else ref['impressions']):,} {'sessions' if den else 'impressions'}"
    usable = not issues
    if usable:
        text = f"{ref['delivery_id']} ({rad['brand']} {rad['ad_id']}) can serve as an engagement reference only: {pct(rate)} {words(eng['event'])} rate ({what}), measured with the same definition, window length, audience and placement as the client's extract."
        if client:
            text += f" The client's {client[1]['ad_id']} ran at {pct(100 * client[2]['count'] / client[1]['impressions'])}."
    else:
        text = f"Do not use {ref['delivery_id']} ({rad['brand']} {rad['ad_id']}) as a benchmark: " + "; ".join(issues) + f". Its raw figure is {what}."
    if outcome and not same_outcome:
        text += f" Its outcome ({words(outcome['event'])}) is a different goal, so it says nothing about cost per {words(req['success_event'])}."
    elif outcome:
        text += f" Its {outcome['count']} {words(outcome['event'])} belong to {rad['brand']}'s own offer and buyers, so they do not set the client's cost target."
    else:
        text += f" It carries no {words(req['success_event'])} count and cannot set an outcome target or support spend."
    return {"usable_for_engagement": usable, "issues": issues, "text": text, "delivery": ref["delivery_id"], "ad": rad["ad_id"], "peer": peer,
            "refs": [eng["report_id"]] + ([den["report_id"]] if den else []) + ([outcome["report_id"]] if outcome else []),
            "client_refs": [client[2]["report_id"]] if client else [], "ref_scope": rs["scope_id"]}


# ---------------------------------------------------------------- facts for the rationale
def decision_facts(store, req, terms, rows, funded, left, comps, bench, slots, deadline, verdicts):
    f, fid = [], {(r["ad"], r["scope"]) for r, _ in funded}
    sec = words(req["secondary_metric"])
    for r, usd in funded:
        s = f"Put {money(usd)} on {r['ad']} in {r['region']}"
        if r.get("plan_leg"):
            l = r["plan_leg"]
            s += f": the signed plan projects {l['orders']} qualifying orders, {l['installs']} installs and {l['uninstalls']} uninstalls"
        else:
            s += f": {primary_text(req, r)}"
            if r.get("projected") is not None:
                s += f"; the {money(r['block_price'])} block projects {r['projected']} whole outcomes"
                if r.get("projected_net") is not None:
                    s += f" and {money(r['projected_net'])} net after media"
            if r.get("bounds"):
                b = r["bounds"]
                s += f"; the {sec} is still open but is bounded between {pct(b['best_pct'])} and {pct(b['worst_pct'])}, so even the worst case meets the {pct(req['limit'])} limit. It can tolerate {b['tolerated_extra']} more misroutes"
            else:
                s += f"; {sec} {rate_text(r)} against the {req['secondary_operator']} {pct(req['limit'])} limit" + (f", {abs(req['limit'] - r['rate']):.2f} points inside it" if abs(req["limit"] - r["rate"]) >= 0.005 else ", exactly at the limit, which still passes")
        f.append(s + ".")
    if not funded:
        f.append("Fund nothing today: " + ("both bookable options are stopped for the reasons below." if len([r for r in rows if r["eligible"]]) == 2 else "every bookable option is stopped for the reason given below."))
    for r in rows:
        if (r["ad"], r["scope"]) in fid or not r["eligible"]:
            continue
        s = f"{r['ad']} in {r['region']} is not funded: {primary_text(req, r)}, {rate_text(r)}"
        if r.get("projected") is not None:
            s += f", block projects {r['projected']} outcomes" + (f" and {money(r['projected_net'])} net" if r.get("projected_net", 0) >= 0 and "projected_net" in r else f" and a {money(-r['projected_net'])} loss" if "projected_net" in r else "")
        if r.get("bounds"):
            b = r["bounds"]
            s += f" (bounded between {pct(b['best_pct'])} and {pct(b['worst_pct'])})"
        if r["blocks"]:
            s += "; " + "; ".join("its worst case would miss the limit" if b.startswith("misses the") and r.get("bounds") else b for b in r["blocks"])
            if r["settles"]:
                due = max(r["settles"])
                s += f" (result due {day(due)}" + (f", after the {day(req['decision_deadline'])} decision deadline)" if due > req["decision_deadline"] else f", before the {day(req['decision_deadline'])} decision deadline, so re-check then)")
        elif terms.get("whole_block"):
            s += "; the other block is better and only one can be booked"
        elif terms.get("fixed_options"):
            s += "; not part of the chosen signed booking option"
        else:
            top = next((x for x, _ in funded if x["scope"] == r["scope"]), funded[0][0])
            if req["objective"] == "net_value":
                s += f"; {top['ad']} earns more net value per ad dollar ({money(top['net'] / top['spend'])} against {money(r['net'] / r['spend']) if r['net'] >= 0 else 'a loss'}) and takes the available money"
            elif top["cpo"] <= r["cpo"]:
                s += f"; it costs more per outcome than {top['ad']} ({money(top['cpo'])}), which takes the available money"
            else:
                s += "; the money available in its scope is already used"
        f.append(s + ".")
    skip = [r for r in rows if not r["eligible"] and r["n"]]
    if skip:
        f.append("Not bookable whatever the result: " + "; ".join(f"{r['ad']} in {r['region']} ({r['n']} outcomes)" for r in skip) + ". The scope is marked ineligible.")
    if left > 0 and funded:
        caps = []
        for r, usd in funded:
            if r["room"] is not None and usd >= r["room"] - 1e-9:
                caps.append(f"{r['ad']} in {r['region']} is at its {money(r['room'])} limit")
        f.append(f"{money(left)} stays unallocated" + (": " + "; ".join(caps) if caps and not terms.get("shared_cap") else "") + ".")
    if terms.get("shared_cap") is not None:
        f.append(f"The shared cap in force is {money(terms['shared_cap'])} (effective {day(terms['shared_cap_date'])}); it limits both ads together.")
    if terms.get("min_outcomes"):
        f.append(f"The client requires at least {terms['min_outcomes']} confirmed outcomes before funding an option.")
    for r in rows:
        if not r["eligible"]:
            continue
        for d in r["deliveries"]:
            snaps = sorted((o for o in store.outcomes[d] if o["event"] == req["success_event"] and o["reported_on"] <= req["as_of"] and o["count"] is not None), key=lambda o: o["reported_on"])
            used = store.outcome(d, req["success_event"], req["as_of"])
            if len(snaps) > 1 and used and used["count"] is not None:
                old = [o for o in snaps if o is not used]
                f.append(f"For {r['ad']}, use the signed count of {used['count']} reported {day(used['reported_on'])}; the {old[-1]['count']} reported {day(old[-1]['reported_on'])} is " + ("an operational export, not the signed reconciliation" if (old[-1]["measurement_definition"] or "").startswith("Operational") else "an earlier snapshot it replaces") + ".")
    if "deck" in terms["tags"]:
        for s in store.case_scopes[req["case_id"]]:
            for d in store.scope_deliveries(s["scope_id"], req["as_of"]):
                for o in store.outcomes[d["delivery_id"]]:
                    if o["event"] == "planning_deck_credited_outcomes" and o["reported_on"] <= req["as_of"]:
                        named = re.search(r"as (ad_\d+)", o["measurement_definition"])[1]
                        own = store.outcome(d["delivery_id"], req["success_event"], req["as_of"])
                        src = [r["ad"] for r in rows if r["n"] == o["count"] and r["ad"] != named]
                        f.append(f"The deck credits {named} with {o['count']} outcomes, but its delivery record shows {own['count']}." + (f" The {o['count']} belong to {src[0]}." if src else ""))
    if "funnel_gap" in terms["tags"] or "credit_claim" in terms["tags"]:
        for r in rows:
            if r["eligible"] and r["n"]:
                fn = [o for d in r["deliveries"] for o in store.outcomes[d] if o["stage"] == "funnel" and o["reported_on"] <= req["as_of"] and not o["measurement_definition"]]
                if fn:
                    f.append(f"{r['ad']}: {sum(o['count'] for o in fn):,} {words(fn[0]['event'])} became {r['n']} {words(req['success_event'])}. The first is an early step, the second is what the client pays for.")
    if req["question"].startswith("Where would the next spend"):
        view = [store.scopes[k] for k in dict.fromkeys(r["scope"] for r in rows)]
        f.append("The breakdown that matters is market plus device environment: " + "; ".join(f"{s['region']} on {s['os']} is {'open for this booking' if s['eligible'] else 'not eligible'}" for s in view) + ".")
    if re.search(r"CTA clicks|segment report", req["question"]):
        f += segment_facts(store, req, rows)
    if terms.get("zero_test_ad"):
        r = next((r for r in rows if r["ad"] == terms["zero_test_ad"] and r["eligible"]), None)
        if r:
            terms["zero_settled"] = r["n"] == 0
            f.append(f"{r['ad']} has a settled count of zero, so the follow-up creative test is justified." if r["n"] == 0 else
                     f"{r['ad']} does not have a settled zero: the qualifying count is {r['n_status'] if r['n'] is None else r['n']}" + (f", due {day(max(r['settles']))}" if r["settles"] else "") + ". The dashboard zero is a placeholder. Do not revise or test the creative yet.")
    if terms.get("fixed_options"):
        for o in terms["options_tried"]:
            f.append(f"Option {o['option']}: {money(o['cost_usd'])}, {o['orders']} orders, combined uninstall rate {pct(o['rate_pct'])}" + (" - fails: " + ", ".join(o["fails"]) if o["fails"] else " - passes") + ".")
    if bench:
        f.append(bench["text"])
    for ad, v in verdicts.items():
        f.append(f"Placement check for {ad}: " + {True: "meets", False: "does not meet", None: "cannot be confirmed against"}[v["meets"]] + f" the current requirement. {v['reason']}")
    for c in comps:
        f.append(f"{c['id']}: " + finding(req, c))
        if c["audit"]:
            f.append("Assignment audit: " + c["audit"])
    price = terms.get("test_price")
    if price:
        cost = 2 * price["media_per_arm"] + price["fee"]
        f.append(f"The proposed test costs {money(cost)} ({money(price['media_per_arm'])} per arm" + (f" plus a {money(price['fee'])} fee" if price["fee"] else "") + f"). {money(left)} is left after rollout, so it " + ("fits" + (f" with {money(left - cost)} to spare" if left > cost else "") if cost <= left else f"is short by {money(cost - left)}") + ".")
    for s in slots:
        f.append(f"{s['name']} test: {money(s['cost_usd'])} for both arms and fees, needs {s['needed_per_arm']} people per arm with {s['available_per_arm']} available, starts {day(s['starts_on'])}, result {day(s['result_on'])}" + (f" against the {day(deadline)} deadline" if deadline else "") + ". " +
                 ("It fits inventory, budget and timing." if s["fits_inventory"] and s["fits_deadline"] and s["cost_usd"] <= left else "It does not fit: " + ", ".join(x for x in ["not enough people per arm" if not s["fits_inventory"] else "", "the result lands after the deadline" if not s["fits_deadline"] else "", "not enough budget left" if s["cost_usd"] > left else ""] if x) + "."))
    return f


def segment_facts(store, req, rows):
    """CTA clicks per 100 playbacks at the start of each served segment."""
    out = []
    for r in rows:
        for d in r["deliveries"] if r["eligible"] else []:
            bits = []
            for g in sorted(store.segments.get(d, []), key=lambda g: g["segment_start_ms"]):
                if g["reported_on"] <= req["as_of"] and g["playbacks_at_start"]:
                    at = f"{clock(g['segment_start_ms'] / 1000)}–{clock(g['segment_end_ms'] / 1000)}"
                    c = g["cta_clicks"]
                    bits.append(f"{at} held {g['playbacks_at_end']} of {g['playbacks_at_start']} playbacks" + (f" and drew {c} CTA clicks ({100 * c / g['playbacks_at_start']:.2f} per 100 starts)" if c is not None else ""))
            if bits:
                out.append(f"Video segments for {r['ad']} ({d}): " + "; ".join(bits) + ". These show attention and clicks, not qualifying outcomes.")
    return out
