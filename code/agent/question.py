"""Turn the request text into explicit, checkable terms. Patterns only: the same text always gives the same terms."""
import datetime as dt
import math
import re

from .data import num

MONTHS = {m: i + 1 for i, m in enumerate(
    "January February March April May June July August September October November December".split())}


def parse_request(row):
    r = dict(row)
    r["budget"], r["limit"] = num(row["budget_usd"]), num(row["secondary_limit_pct"])
    r["outcome_value"], r["incentive"] = num(row["outcome_value_usd"]), num(row["incentive_cost_usd"])
    return r


def contribution_from_note(text):
    m = re.search(r"Contribution is \$([\d.]+) per qualifying order", text or "")
    return float(m[1]) if m else None


def parse_terms(req, store):
    q, as_of = req["question"], req["as_of"]
    t = {"contribution_from_note": contribution_from_note, "tags": []}
    tag = t["tags"].append

    if m := re.search(r"Require at least (\d+) confirmed outcomes", q):
        t["min_outcomes"] = int(m[1]); tag("minimum_outcomes")
    caps = re.findall(r"shared cap published and effective on (\d{4}-\d\d-\d\d) (?:was|is) \$(\d+(?:\.\d+)?)", q)
    if caps:
        live = [c for c in caps if c[0] <= as_of]
        t["shared_cap"], t["shared_cap_date"] = num(max(live)[1]), max(live)[0]; tag("shared_cap")
    if "signed contribution terms published" in q:
        d = re.search(r"published and effective on (\d{4}-\d\d-\d\d)", q)[1]
        if d <= as_of:
            t["contribution"] = {a: float(v) for v, a in re.findall(r"\$([\d.]+)(?: per qualifying unit)? for (ad_\d+)", q)}
        tag("contribution_terms")
        t["single_ad"] = True
    if "Book at most one complete block" in q or "reservations are full-budget alternatives" in q:
        t["whole_block"] = True; tag("whole_block")
    if "three fixed booking options" in q:
        t["fixed_options"] = _fixed_options(q); tag("fixed_options")
        if m := re.search(r"(\d+)% uninstall cap in every funded market", q):
            t["per_market_cap"] = int(m[1])
    if "audited rate must be at least" in q or "first-attempt routing" in q:
        tag("audit")
    if "zero live-mode misroutes" in q:
        t["zero_live_misroutes"] = True
    if m := re.search(r"records (\d+) misroutes among the (\d+) adjudicated", q):
        cohort = int(re.search(r"fixed (\d+)-checkout cohort", q)[1])
        t["worst_case"] = {"found": int(m[1]), "cohort": cohort, "unresolved": cohort - int(m[2])}; tag("worst_case")
    if m := re.search(r"Placement approval requires the shipped creative to use ([^.]*)\.", q):
        t["requirement"] = "The shipped creative must use the " + m[1] + "."; tag("placement_requirement")
    if m := re.search(r"as the reference extract", q):
        t["reference_delivery"] = re.search(r"Use (delivery_\d+) as", q)[1]
        tag("peer_idea" if "engagement target" in q else "past_benchmark")
    if m := re.search(r"follow-up creative test for (ad_\d+) only if the current cohort has a settled count of zero", q):
        t["zero_test_ad"] = m[1]; tag("zero_launch")
    if m := re.search(r"draft creative question is [‘'\"](.+?)[’'\"](?= The test)", q):
        t["draft_question"] = m[1]; tag("draft_test")
    if "useful comparison requires at least" in q:
        media = num(re.search(r"at least \$(\d+) of media per arm", q)[1])
        fee = re.search(r"one-time \$(\d+) setup fee", q)
        t["test_price"] = {"media_per_arm": media, "fee": num(fee[1]) if fee else 0}; tag("test_budget")
    if m := re.search(r"\$(\d+)(?: of media for each arm|-per-arm minimum)", q):
        t["test_price"] = {"media_per_arm": num(m[1]), "fee": 0}; tag("test_budget")
    if "planning deck" in q or "performance deck" in q:
        tag("deck")
    if "credits a single creative edit" in q:
        tag("credit_claim")
    if "Decide what can go live today and cite" in q:
        tag("visual_go_live")
    if "display only the top 76%" in q:
        t["requirement"] = ("The ad may run only if the image as displayed shows the correct Panchvati, Nashik location or no other store address. "
                            "A signed crop is applied: only the top 76% of the image height is displayed, copy and CTA unchanged. "
                            "Anything printed in the bottom 24% is cut off and cannot be seen, so first work out how far down each address sits."); tag("artwork_crop")
    if "must run in full because production is locked" in q:
        t["requirement"] = ("The ad may run only if the image shows the correct Panchvati, Nashik location or no other store address. "
                            "The storefront image must run in full and uncropped. No crop, alternate artwork or text-only version is allowed."); tag("artwork_full")
    if "result disagree" in q:
        tag("funnel_gap")
    if "brief for one new still-image ad" in q:
        tag("new_brief")
    return t


def _fixed_options(q):
    single = r"spend \$(\d+) on (ad_\d+) in (\w+) for (\d+) qualifying orders from (\d+) installs with (\d+) expected uninstall"
    opts = [{"name": f"{reg} {ad}", "bundle": False,
             "legs": [dict(ad=ad, region=reg, usd=int(usd), orders=int(o), installs=int(i), uninstalls=int(u))]}
            for usd, ad, reg, o, i, u in re.findall(single, q)]
    b = re.search(r"spend \$(\d+) on (\w+) (ad_\d+) for (\d+) qualifying orders and \$(\d+) on (\w+) (ad_\d+) for (\d+)\.", q)
    c = re.search(r"projects (\d+) uninstall from (\d+) (\w+) installs and (\d+) from (\d+) (\w+) installs", q)
    un = {c[3]: (int(c[1]), int(c[2])), c[6]: (int(c[4]), int(c[5]))}
    opts.append({"name": "two-market bundle", "bundle": True, "legs": [
        dict(ad=b[3], region=b[2], usd=int(b[1]), orders=int(b[4]), uninstalls=un[b[2]][0], installs=un[b[2]][1]),
        dict(ad=b[7], region=b[6], usd=int(b[5]), orders=int(b[8]), uninstalls=un[b[6]][0], installs=un[b[6]][1])]})
    return opts


def _date(text, year):
    if m := re.search(r"(\d{4})-(\d\d)-(\d\d)", text):
        return dt.date(int(m[1]), int(m[2]), int(m[3]))
    m = re.search(r"(" + "|".join(MONTHS) + r") (\d+)", text)
    return dt.date(year, MONTHS[m[1]], int(m[2]))


def signed_test_slots(req, rows):
    """Read the signed test quote inside the current limit note, if there is one. Returns (slots, deadline)."""
    note = next((r["limit_row"]["reason"] for r in rows
                 if r["eligible"] and r["limit_row"] and "per arm" in r["limit_row"]["reason"]), None)
    due = re.search(r"(?:by|review is on) ((?:" + "|".join(MONTHS) + r") \d+|the February 25)", req["question"])
    if not note:
        return [], None
    year = int(req["as_of"][:4])
    deadline = _date(due[1], year) if due else None
    g = lambda p: re.search(p, note)
    slots = []
    if "Standard costs" in note:
        start = _date(g(r"Start (\w+ \d+)")[1], year)
        s = g(r"Standard costs \$(\d+) total, needs (\d+) assigned users per arm, has (\d+) available per arm in total, and delivers (\d+)")
        a = g(r"Accelerated costs \$(\d+) total, needs (\d+) per arm, can deliver (\d+) per arm per day, and has (\d+) approved")
        slots = [("Standard", int(s[1]), int(s[2]), int(s[3]), int(s[4]), start),
                 ("Accelerated", int(a[1]), int(a[2]), int(a[4]), int(a[3]), start)]
    elif m := g(r"media floor is \$(\d+) for each arm and the experiment readout setup is \$(\d+) once\. Each arm must book (\d+) .*?with (\d+) available per arm in total and (\d+) assigned per arm per day"):
        slots = [("New York slot", 2 * int(m[1]) + int(m[2]), int(m[3]), int(m[4]), int(m[5]), _date(g(r"test slot is (\w+ \d+)")[1], year))]
    elif m := g(r"Media is \$(\d+) per arm with no setup charge\. The slot takes (\d+) .*?with (\d+) available per arm and room to assign (\d+)"):
        slots = [("London slot", 2 * int(m[1]), int(m[2]), int(m[3]), int(m[4]), _date(g(r"overlay begins (\S+)")[1], year))]
    out = []
    for name, cost, need, avail, per_day, start in slots:
        ready = start + dt.timedelta(days=math.ceil(need / per_day) + 2)  # every quote allows two review days
        out.append({"name": name, "cost_usd": cost, "needed_per_arm": need, "available_per_arm": avail, "per_arm_per_day": per_day,
                    "starts_on": start.isoformat(), "result_on": ready.isoformat(),
                    "fits_inventory": need <= avail, "fits_deadline": deadline is None or ready <= deadline})
    return out, deadline.isoformat() if deadline else None
