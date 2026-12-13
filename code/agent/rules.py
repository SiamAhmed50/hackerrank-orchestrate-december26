"""Deterministic decision rules: evidence -> eligibility -> budget split.

No model is used here. `question.py` turns the request wording into the `terms` dict used below.
"""
import math

EPS = 1e-9


def option_rows(store, req, terms):
    """One row per eligible-scope ad (and, separately, per ineligible-scope ad) with pooled results."""
    as_of, event, metric = req["as_of"], req["success_event"], req["secondary_metric"]
    limit, op = req["limit"], req["secondary_operator"]
    rows = []
    for scope in store.case_scopes[req["case_id"]]:
        groups = {}
        for d in store.scope_deliveries(scope["scope_id"], as_of):
            groups.setdefault(d["ad_id"], []).append(d)
        for ad_id, ds in groups.items():
            outs = [store.outcome(d["delivery_id"], event, as_of) for d in ds]
            secs = [store.secondary_report(d["delivery_id"], metric, as_of) for d in ds]
            spend = round(sum(d["spend_usd"] for d in ds), 2)
            n_status = _status(outs, "count")
            s_status = _status(secs, "numerator")
            n = sum(o["count"] for o in outs) if n_status == "confirmed" else None
            sn = sum(s["numerator"] for s in secs) if s_status == "confirmed" else None
            sd = sum(s["denominator"] for s in secs) if s_status == "confirmed" else None
            if s_status == "confirmed" and not sd:
                s_status = "unavailable"
            rate = 100 * sn / sd if s_status == "confirmed" else None
            meets = None if rate is None else (rate <= limit + EPS if op == "<=" else rate >= limit - EPS)
            row = {
                "ad": ad_id, "scope": scope["scope_id"], "region": scope["region"],
                "eligible": bool(scope["eligible"]), "scope_cap": scope["max_spend_usd"],
                "spend": spend, "n": n, "n_status": n_status,
                "cpo": spend / n if n else None,
                "rate": rate, "sec_n": sn, "sec_d": sd, "sec_status": s_status, "meets": meets,
                "deliveries": [d["delivery_id"] for d in ds],
                "outcome_reports": [o["report_id"] for o in outs if o],
                "secondary_reports": [s["report_id"] for s in secs if s],
                "settles": [x["settles_on"] for x in outs + secs if x and x["settles_on"]],
                "window_days": next((s["window_days"] for s in secs if s), None),
                "limit_row": store.limit(scope["scope_id"], ad_id, as_of), "blocks": [],
            }
            _worst_case(row, terms, limit)
            rows.append(row)
    return rows


def _status(reports, field):
    if any(r is None for r in reports):
        return "unavailable"
    return "pending" if any(r[field] is None for r in reports) else "confirmed"


def _worst_case(row, terms, limit):
    """Bound a pending audit when the request fixes the cohort and the unresolved count."""
    w = terms.get("worst_case")
    if w and row["eligible"] and row["sec_status"] == "pending":
        best, worst = w["found"], w["found"] + w["unresolved"]
        row["bounds"] = {"best_pct": 100 * best / w["cohort"], "worst_pct": 100 * worst / w["cohort"],
                         "tolerated_extra": max(0, math.floor(limit * w["cohort"] / 100 + EPS) - best)}
        row["meets"] = row["bounds"]["worst_pct"] <= limit + EPS


def value_per_outcome(req, terms, row):
    """Signed contribution per qualifying outcome, less the per-order incentive."""
    v = terms.get("contribution", {}).get(row["ad"])
    if v is None and row["limit_row"]:
        v = terms["contribution_from_note"](row["limit_row"]["reason"])
    if v is None:
        v = req["outcome_value"]
    return None if v is None else v - (req["incentive"] or 0)


def apply_gates(req, terms, rows, store, verdicts):
    """Write every reason that stops an option into row['blocks']."""
    for r in rows:
        b = r["blocks"]
        if not r["eligible"]:
            b.append("scope is not eligible for this booking")
        if r["n_status"] == "pending":
            b.append("qualifying outcome count is still pending")
        elif r["n_status"] == "unavailable":
            b.append("no qualifying outcome report by the cutoff")
        elif r["n"] == 0:
            b.append("settled count is zero qualifying outcomes")
        if r["meets"] is False:
            b.append(f"misses the {limit_text(req)} limit on {req['secondary_metric'].replace('_', ' ')}")
        elif r["meets"] is None:
            b.append("secondary result is " + r["sec_status"])
        m = terms.get("min_outcomes")
        if m and r["n"] is not None and 0 < r["n"] < m:
            b.append(f"below the {m}-outcome minimum")
        if terms.get("zero_live_misroutes") and r["eligible"]:
            live = [store.secondary_report(d, "live_mode_misrouting_rate", req["as_of"]) for d in r["deliveries"]]
            r["live_misroutes"] = None if any(x is None or x["numerator"] is None for x in live) else sum(x["numerator"] for x in live)
            r["secondary_reports"] += [x["report_id"] for x in live if x]
            if r["live_misroutes"] != 0:
                b.append("live-mode routing review is not clean")
        r["value"] = value_per_outcome(req, terms, r) if req["objective"] == "net_value" else None
        if req["objective"] == "net_value" and r["value"] is not None and r["n"] is not None:
            r["net"] = r["n"] * r["value"] - r["spend"]
            if not terms.get("whole_block") and r["net"] <= 0 and r["n"]:
                b.append("net value is not positive")
        v = verdicts.get(r["ad"]) if r["eligible"] else None
        if v and v["meets"] is False:
            b.append("creative does not meet the current placement requirement")
        r["room"] = _room(r)
        if r["room"] is not None and r["room"] <= 0:
            b.append("no spend room at the cutoff")


def _room(r):
    caps = [c for c in (r["scope_cap"], r["limit_row"] and r["limit_row"]["max_spend_usd"]) if c is not None]
    lim = r["limit_row"]
    if lim and lim["remaining_capacity"] is not None and r["cpo"]:
        caps.append(math.floor(lim["remaining_capacity"] * r["cpo"]))
    return min(caps) if caps else None


def limit_text(req):
    return f"{req['secondary_operator']} {req['limit']}%"


def rank_key(req):
    if req["objective"] == "net_value":
        return lambda r: (-(r["net"] / r["spend"]), r["cpo"])
    return lambda r: (r["cpo"],)  # also the order that maximizes outcomes for a fixed budget


def allocate(req, terms, rows):
    """Returns [(row, usd)], unallocated, notes."""
    budget, ok = req["budget"], [r for r in rows if not r["blocks"]]
    if terms.get("fixed_options"):
        return _fixed_options(req, terms, rows)
    if terms.get("whole_block"):
        return _whole_block(req, terms, rows, ok)
    left, funded, used = budget, [], {}
    if terms.get("shared_cap") is not None:
        left = min(left, terms["shared_cap"])
    start = left
    for r in sorted(ok, key=rank_key(req)):
        room = left
        if r["scope_cap"] is not None:
            room = min(room, r["scope_cap"] - used.get(r["scope"], 0))
        if r["room"] is not None:
            room = min(room, r["room"])
        if room > EPS:
            funded.append((r, round(room, 2)))
            left -= room
            used[r["scope"]] = used.get(r["scope"], 0) + room
        if terms.get("single_ad") and funded:
            break
    return funded, round(budget - (start - left), 2), []


def _whole_block(req, terms, rows, ok):
    """Book at most one full-price reservation; project whole outcomes from the same delivery."""
    best, notes = None, []
    for r in rows:
        if not r["eligible"] or not r["limit_row"] or not r["n"]:
            continue
        price = r["limit_row"]["max_spend_usd"]
        r["block_price"] = price
        r["projected"] = math.floor(price * r["n"] / r["spend"] + EPS)
        if req["objective"] == "net_value":
            r["projected_net"] = round(r["projected"] * r["value"] - price, 2)
        if r["blocks"]:
            continue
        if price > req["budget"] or (r["scope_cap"] is not None and price > r["scope_cap"]):
            r["blocks"].append("the full block costs more than the budget or scope cap")
            continue
        if req["objective"] == "net_value":
            if r["projected_net"] <= 0:
                r["blocks"].append("projected net value is not positive")
                continue
            key = (r["projected_net"], -price)
        else:
            key = (r["projected"], -price)
        if best is None or key > best[0]:
            best = (key, r, price)
    if not best:
        return [], req["budget"], notes
    return [(best[1], best[2])], round(req["budget"] - best[2], 2), notes


def _fixed_options(req, terms, rows):
    """Choose the best non-overlapping set of the fixed booking options written in the request."""
    opts, cap_each = terms["fixed_options"], terms.get("per_market_cap")
    by_name = {o["name"]: o for o in opts}
    combos = [c for c in ([o["name"]] for o in opts)] + [[o["name"] for o in opts if not o["bundle"]]]
    tried, best = [], None
    for names in combos:
        legs = [l for n in names for l in by_name[n]["legs"]]
        cost = sum(l["usd"] for l in legs)
        orders, installs, bad = (sum(l[k] for l in legs) for k in ("orders", "installs", "uninstalls"))
        rate = 100 * bad / installs
        why = []
        if cost > req["budget"]:
            why.append("over budget")
        if rate > req["limit"] + EPS:
            why.append("combined rate misses the limit")
        if cap_each and any(100 * l["uninstalls"] / l["installs"] > cap_each + EPS for l in legs):
            why.append(f"a funded market is above its {cap_each}% cap")
        for l in legs:
            row = next((r for r in rows if r["ad"] == l["ad"] and r["region"] == l["region"]), None)
            if not row or not row["eligible"] or (row["room"] is not None and l["usd"] > row["room"]):
                why.append(f"{l['ad']} in {l['region']} exceeds its current cap")
        tried.append({"option": " + ".join(names), "cost_usd": cost, "orders": orders, "rate_pct": round(rate, 2), "fails": why})
        if not why and (best is None or (orders, -cost) > best[0]):
            best = ((orders, -cost), legs, names)
    funded = []
    if best:
        for l in best[1]:
            row = next(r for r in rows if r["ad"] == l["ad"] and r["region"] == l["region"])
            row["plan_leg"] = l
            funded.append((row, l["usd"]))
    terms["options_tried"], terms["option_chosen"] = tried, best[2] if best else None
    return funded, round(req["budget"] - sum(u for _, u in funded), 2), []
