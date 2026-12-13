"""Turn a finished plan into one output.csv record."""
import json
import re

from . import creative, facts, writer


def _n(x):
    x = round(float(x), 2)
    return int(x) if x == int(x) else x


def record(st, p):
    req, text = p["req"], p["text"]
    rationale, problem = " ".join(p["facts"][:4]), writer.problems(text, p["pack"], p)
    numbers_ok = text and not writer.unsupported_numbers(text["rationale"], json.dumps(p["pack"], ensure_ascii=False)) and not re.search("passes it:|are settled:|not in the FACTS", problem)
    if numbers_ok:
        rationale = re.sub(r"\bAd_(\d+)", r"ad_\1", text["rationale"].strip())
    p["wording_checks"] = [{"problem": problem, "action": "kept, style only" if numbers_ok else "used the deterministic wording"}] if problem and text else []
    comps = [{"status": "analyzed", "comparison_id": c["id"], "arms": [a["arm"] for a in c["arms"]], "varied": c["varied"],
              "held_fixed": c["held_fixed"], "finding": facts.finding(req, c)} for c in p["comps"]]
    if p["want_test"] != "none":
        comps.append(proposed_test(st, p))
    row = {
        "case_id": req["case_id"],
        "allocations_json": [{"ad_variant_id": r["ad"], "scope": {"scope_id": r["scope"]}, "allocation_usd": _n(u)} for r, u in p["funded"]],
        "unallocated_budget_usd": _n(p["left"]),
        "decision_metrics_json": metrics(p),
        "creative_recommendations_json": creative_recs(st, p),
        "comparisons_json": comps,
        "evidence_refs_json": evidence(st, p),
        "rationale": rationale,
    }
    return {k: json.dumps(v, ensure_ascii=False, separators=(",", ":")) if k.endswith("_json") else v for k, v in row.items()}


def proposed_test(st, p):
    """The model supplies the idea. Code supplies the switch rule, what is held fixed, the cost and the timing."""
    req, t = p["req"], (p["text"] or {}).get("proposed_test")
    home = p["funded"][0][0] if p["funded"] else next(r for r in p["rows"] if r["eligible"])
    if not t or writer.idea_problems(p["text"], p["pack"], p):
        t = {"arm_a": f"Current {home['ad']}", "arm_b": f"{home['ad']} with one edit", "varied": "one creative element", "unchanged_parts": []}
    home = next((r for r in p["rows"] if r["eligible"] and r["ad"] in t["arm_a"]), home)
    scope = st.scopes[home["scope"]]
    better = {"net_value": "net value per ad dollar rises"}.get(req["objective"], f"cost per {facts.words(req['success_event'])} falls")
    rule = (f"Switch to the edit only if {better} and {facts.words(req['secondary_metric'])} stays {'at or below' if req['secondary_operator'] == '<=' else 'at or above'} "
            f"{facts.pct(req['limit'])} after both arms settle. Otherwise keep the current ad.")
    fixed = [f"{home['region']} audience: {scope['audience']}", f"placement: {scope['channel'].replace('_', ' ')} on {scope['os']}", "offer", "dates", "spend per arm"]
    fixed += [x for x in t["unchanged_parts"] if x.lower() not in " ".join(fixed).lower()]
    out = {"status": "proposed", "comparison_id": None, "arms": [t["arm_a"], t["arm_b"]], "varied": [t["varied"]],
           "held_fixed": fixed, "decision_rule": rule}
    price, left = p["terms"].get("test_price"), p["left"]
    if price:
        cost = 2 * price["media_per_arm"] + price["fee"]
        out |= {"estimated_cost_usd": _n(cost), "available_for_test_usd": _n(left), "fits_budget": cost <= left}
    if p["slots"]:
        good = [s for s in p["slots"] if s["fits_inventory"] and s["fits_deadline"] and s["cost_usd"] <= left]
        s = max(good, key=lambda s: s["needed_per_arm"]) if good else min(p["slots"], key=lambda s: s["cost_usd"])
        out |= {"estimated_cost_usd": s["cost_usd"], "available_for_test_usd": _n(left), "fits_budget": s["cost_usd"] <= left,
                "fits_deadline": s["fits_deadline"], "slot": s["name"], "needed_per_arm": s["needed_per_arm"],
                "available_per_arm": s["available_per_arm"], "fits_inventory": s["fits_inventory"],
                "starts_on": s["starts_on"], "result_on": s["result_on"]}
    return out


def creative_recs(st, p):
    if p["want_creative"] == "none" or not p["text"]:
        return []
    out = []
    for c in p["text"]["creative_recommendations"][:2]:
        ad = c["ad_variant_id"] if c["ad_variant_id"] in st.ads else None
        item = {k: c[k].strip() for k in ("element", "proposed_change", "reference", "reason") if c.get(k)}
        src = p["bench"]["ad"] if p["bench"] and p["bench"]["peer"] else ad
        out.append({"ad_variant_id": ad, **item, **({"source_id": src} if src else {})})
    return out


def metrics(p):
    req, out = p["req"], []
    for r in p["rows"]:
        if not r["eligible"]:
            continue
        name, value, status = req["objective"], r["cpo"], r["n_status"]
        extra = {"spend_usd": _n(r["spend"]), "qualifying_outcomes": r["n"]}
        if name == "max_confirmed_outcomes":
            value = r["n"]
        elif name == "net_value":
            value = r.get("net")
        if name == "cost_per_outcome" and status == "confirmed" and value is None:
            status = "unavailable"  # zero outcomes: the ratio has no value
        if r.get("plan_leg"):
            value, status = r["plan_leg"]["orders"], "projected"
        elif r.get("projected") is not None:
            value, status = (r["projected_net"] if name == "net_value" else r["projected"]), "projected"
            extra |= {"block_price_usd": _n(r["block_price"]), "projected_outcomes": r["projected"]}
        if name == "net_value" and r.get("value") is not None:
            extra["value_per_outcome_usd"] = round(r["value"], 2)
        sec = {"name": req["secondary_metric"], "value": None if r["rate"] is None else round(r["rate"], 2), "unit": "percent",
               "status": r["sec_status"], "operator": req["secondary_operator"], "limit": req["limit"], "meets_limit": r["meets"]}
        if r.get("bounds"):
            sec |= {k: round(v, 2) for k, v in r["bounds"].items()}
        if r["rate"] is not None:
            sec |= {"numerator": r["sec_n"], "denominator": r["sec_d"]}
        out.append({"ad_variant_id": r["ad"], "scope": {"scope_id": r["scope"]},
                    "primary": {"name": name, "value": None if value is None else round(value, 2), "unit": facts.PRIMARY_UNIT[name], "status": status},
                    "secondary": sec, **extra})
    return out


def evidence(st, p):
    req, refs, seen = p["req"], [], set()

    def add(source, detail):
        if source and source not in seen:
            seen.add(source)
            refs.append({"source_id": source, "detail": detail})

    add(req["case_id"], f"Request: {facts.money(req['budget'])} budget, {req['as_of']} cutoff, {facts.words(req['secondary_metric'])} {req['secondary_operator']} {facts.pct(req['limit'])}.")
    add(req["campaign_id"], "Campaign brief: primary metric and the definition of a qualifying outcome.")
    for r in p["rows"]:
        s = st.scopes[r["scope"]]
        if not r["eligible"]:
            if r["n"]:
                add(r["scope"], f"Ineligible scope in {r['region']} ({s['audience']}). Its results cannot support spend.")
                add(r["deliveries"][0], f"{r['ad']} in the ineligible {r['region']} scope.")
            continue
        cap = f"Spend cap {facts.money(s['max_spend_usd'])}." if s["max_spend_usd"] is not None else "No scope cap recorded."
        add(r["scope"], f"Eligible placement in {r['region']} ({s['channel']}, {s['os']}). {cap}")
        if r["limit_row"]:
            l = r["limit_row"]
            parts = [facts.money(l["max_spend_usd"])] if l["max_spend_usd"] is not None else []
            parts += [f"capacity for {l['remaining_capacity']} outcomes"] if l["remaining_capacity"] is not None else []
            add(l["limit_id"], f"Limit in force for {r['ad']} in {r['region']}: {', '.join(parts)}, effective {facts.day(l['effective_on'])}.")
        for d in r["deliveries"]:
            dd = st.deliveries[d]
            add(d, f"{r['ad']} ran in {r['region']} on {facts.day(dd['delivery_date'])} and spent {facts.money(dd['spend_usd'])}.")
            for o in st.outcomes[d]:
                if o["report_id"] in r["outcome_reports"]:
                    add(o["report_id"], f"{r['ad']} in {r['region']}: " + (f"{o['count']} {facts.words(o['event'])}." if o["count"] is not None else
                        "qualifying count pending" + (f", due {facts.day(o['settles_on'])}." if o["settles_on"] else ".")))
            for x in st.secondary[d]:
                if x["report_id"] in r["secondary_reports"]:
                    add(x["report_id"], f"{facts.words(x['metric']).capitalize()} for {r['ad']}: " + (f"{x['numerator']} of {x['denominator']} over {x['window_days']} days." if x["numerator"] is not None else
                        "pending" + (f", due {facts.day(x['settles_on'])}." if x["settles_on"] else ".")))
    for c in p["comps"]:
        add(c["id"], f"Completed comparison of {c['arms'][0]['ad']} and {c['arms'][-1]['ad']}; varied: {', '.join(c['varied'])}.")
        for a in c["arms"]:
            for x in a["dels"]:
                add(x["id"], f"{a['arm']} delivery of {a['ad']}.")
    if b := p["bench"]:
        add(b["delivery"], "Comparable engagement reference only." if b["usable_for_engagement"] else "Reference extract rejected as a benchmark: " + "; ".join(b["issues"]) + ".")
        for i in b["refs"]:
            add(i, "Figure used to check the reference extract.")
        for i in b["client_refs"]:
            add(i, "Client extract it was compared with.")
    for d in p["pack"].get("CREATIVES", []):
        if d["ad_id"] not in p["verdicts"]:
            add(d["ad_id"], f"{d['brand']} creative reviewed: “{(d['copy'] or d.get('viewers_saw') or '')[:90]}”")
    for ad, v in p["verdicts"].items():
        add(ad, f"Placement check: {v['reason']} ({v['reference']})")
    if p["requirement"] or p["want_creative"] != "none":
        for r in p["rows"]:
            for d in r["deliveries"] if r["eligible"] else []:
                for s in st.segments.get(d, []):
                    if s["reported_on"] <= req["as_of"]:
                        add(s["segment_report_id"], f"{r['ad']} {creative.clock(s['segment_start_ms'] / 1000)}–{creative.clock(s['segment_end_ms'] / 1000)}: {s['playbacks_at_start']} playbacks at the start, {s['playbacks_at_end']} at the end" +
                            (f", {s['cta_clicks']} CTA clicks." if s["cta_clicks"] is not None else "."))
    return refs
