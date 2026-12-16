#!/usr/bin/env python3
"""Compute every answer on the site from the college-town home sales data.

Standard library only. Reads data/college_town_home_sales.csv (default) or the
SQLite copy, so the two sources can be compared.

Usage:
  python3 scripts/check_answers.py                  # default settings, JSON to stdout
  python3 scripts/check_answers.py --source sqlite
  python3 scripts/check_answers.py --beds 2 --q8-min 150000 --q8-max 300000 \
      --q9-city Athens --q9-state GA --q9-year 2024 \
      --q10-campus "University of Georgia" --q10-budget 350000 --q10-beds 3

Rules (see README "Data notes"):
  valid price   = 10,000 <= sale_price <= 5,000,000 (inclusive)
  days on market = contract_date - list_date, in days; rows need both dates
  year and month = from sale_date
  median unless stated; ties are all reported
"""
import argparse
import csv
import json
import os
import sqlite3
import statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "college_town_home_sales.csv")
SQLITE_PATH = os.path.join(ROOT, "data", "college_town_home_sales.sqlite")

PRICE_MIN = 10_000
PRICE_MAX = 5_000_000


def load_rows(source):
    """Return a list of dicts with every value as text (or None when blank)."""
    if source == "csv":
        with open(CSV_PATH, newline="", encoding="utf-8") as f:
            rows = []
            for r in csv.DictReader(f):
                rows.append({k: (v if v != "" else None) for k, v in r.items()})
            return rows
    con = sqlite3.connect(SQLITE_PATH)
    con.row_factory = sqlite3.Row
    rows = [{k: (None if r[k] is None else str(r[k])) for k in r.keys()}
            for r in con.execute("SELECT * FROM home_sales")]
    con.close()
    return rows


def price_of(r):
    return int(float(r["sale_price"]))


def in_scope(r):
    return PRICE_MIN <= price_of(r) <= PRICE_MAX


def days_on_market(r):
    if not r["list_date"] or not r["contract_date"]:
        return None
    from datetime import date
    a = date.fromisoformat(r["list_date"][:10])
    b = date.fromisoformat(r["contract_date"][:10])
    return (b - a).days


def median(values):
    return float(statistics.median(values)) if values else None


def mean(values):
    return float(sum(values) / len(values)) if values else None


def city_key(r):
    return f"{r['city']}, {r['state']}"


def tied_top(d, highest=True):
    """Return every key that ties for the highest (or lowest) value in dict d."""
    if not d:
        return []
    best = max(d.values()) if highest else min(d.values())
    return sorted(k for k, v in d.items() if v == best)


def group(rows, keyfn):
    g = defaultdict(list)
    for r in rows:
        g[keyfn(r)].append(r)
    return g


def q1(rows):
    scoped = [r for r in rows if in_scope(r)]
    meds = {k: median([price_of(r) for r in v]) for k, v in group(scoped, city_key).items()}
    return {"medians": dict(sorted(meds.items())), "highest": tied_top(meds)}


def q2(rows):
    """All rows, no price rule. Gap = (mean - median) / median."""
    out = {}
    for k, v in group(rows, city_key).items():
        prices = [price_of(r) for r in v]
        m, md = mean(prices), median(prices)
        out[k] = {"mean": m, "median": md, "gap_pct": (m - md) / md * 100}
    top = tied_top({k: v["gap_pct"] for k, v in out.items()})
    return {"cities": dict(sorted(out.items())), "largest_gap": top}


def competition_rank(means):
    """Rank 1 = highest mean. Tied cities share a rank (1, 2, 2, 4)."""
    order = sorted(means.items(), key=lambda kv: -kv[1])
    ranks = {}
    for i, (k, v) in enumerate(order):
        if i > 0 and v == order[i - 1][1]:
            ranks[k] = ranks[order[i - 1][0]]
        else:
            ranks[k] = i + 1
    return ranks


def q3(rows):
    all_means = {k: mean([price_of(r) for r in v]) for k, v in group(rows, city_key).items()}
    sc = [r for r in rows if in_scope(r)]
    scope_means = {k: mean([price_of(r) for r in v]) for k, v in group(sc, city_key).items()}
    all_rank = competition_rank(all_means)
    scope_rank = competition_rank(scope_means)
    changes = {}
    for k in sorted(all_means):
        if all_rank[k] != scope_rank[k]:
            changes[k] = {"all_rows_rank": all_rank[k], "scope_rank": scope_rank[k],
                          "positions_moved": all_rank[k] - scope_rank[k]}
    return {"all_rows_mean": all_means, "scope_mean": scope_means,
            "all_rows_rank": all_rank, "scope_rank": scope_rank, "changed": changes}


def q4(rows):
    sc = [r for r in rows if in_scope(r) and r["sale_date"]]
    out = {}
    for campus, v in group(sc, lambda r: r["university"]).items():
        m24 = median([price_of(r) for r in v if r["sale_date"][:4] == "2024"])
        m25 = median([price_of(r) for r in v if r["sale_date"][:4] == "2025"])
        pct = None if (m24 is None or m25 is None) else (m25 - m24) / m24 * 100
        out[campus] = {"median_2024": m24, "median_2025": m25, "pct_change": pct}
    pcts = {k: v["pct_change"] for k, v in out.items() if v["pct_change"] is not None}
    return {"campus": dict(sorted(out.items())),
            "largest_increase": tied_top(pcts),
            "decreases": sorted(k for k, v in pcts.items() if v < 0)}


def q5(rows):
    sc = [r for r in rows if in_scope(r)]
    out = {}
    for campus, v in group(sc, lambda r: r["university"]).items():
        days = [d for d in (days_on_market(r) for r in v) if d is not None]
        out[campus] = {"median_days": median(days), "rows_used": len(days)}
    meds = {k: v["median_days"] for k, v in out.items() if v["median_days"] is not None}
    return {"campus": dict(sorted(out.items())),
            "slowest": tied_top(meds, True), "fastest": tied_top(meds, False)}


def q6(rows):
    out = {}
    for campus, v in group(rows, lambda r: r["university"]).items():
        tax_sum = price_sum = 0
        used = 0
        for r in v:
            if not in_scope(r) or not r["tax_annual_amount"]:
                continue
            tax = float(r["tax_annual_amount"])
            price = price_of(r)
            if 0 < tax < 0.10 * price:
                tax_sum += tax
                price_sum += price
                used += 1
        pct = tax_sum / price_sum * 100 if price_sum else None
        out[campus] = {"tax_pct_of_price": pct, "rows_used": used}
    pcts = {k: v["tax_pct_of_price"] for k, v in out.items() if v["tax_pct_of_price"] is not None}
    return {"campus": dict(sorted(out.items())),
            "highest": tied_top(pcts, True), "lowest": tied_top(pcts, False)}


def q7(rows, beds):
    sc = [r for r in rows if in_scope(r) and r["beds"] is not None and int(float(r["beds"])) == beds]
    out = {}
    for k, v in group(sc, city_key).items():
        out[k] = {"median_price": median([price_of(r) for r in v]), "sales": len(v)}
    meds = {k: v["median_price"] for k, v in out.items()}
    return {"beds": beds, "cities": dict(sorted(out.items())), "lowest": tied_top(meds, False)}


def q8(rows, pmin, pmax):
    sc = [r for r in rows if in_scope(r) and pmin <= price_of(r) <= pmax]
    out = {}
    for k, v in group(sc, city_key).items():
        days = [d for d in (days_on_market(r) for r in v) if d is not None]
        if days:
            out[k] = {"median_days": median(days), "sales_used": len(days)}
    meds = {k: v["median_days"] for k, v in out.items()}
    return {"price_min": pmin, "price_max": pmax, "cities": dict(sorted(out.items())),
            "shortest": tied_top(meds, False)}


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def q9(rows, city, state, year):
    sel = [r for r in rows if r["city"] == city and r["state"] == state
           and r["sale_date"] and r["sale_date"][:4] == str(year)]
    counts = {MONTHS[m - 1]: 0 for m in range(1, 13)}
    for r in sel:
        counts[MONTHS[int(r["sale_date"][5:7]) - 1]] += 1
    return {"city": f"{city}, {state}", "year": year, "monthly_sales": counts,
            "total": len(sel), "peak_month": tied_top(counts)}


def q10(rows, campus, budget, min_beds):
    sel = [r for r in rows if in_scope(r) and r["university"] == campus
           and price_of(r) <= budget and r["beds"] is not None
           and int(float(r["beds"])) >= min_beds]
    miles = [float(r["miles_to_campus"]) for r in sel]
    return {"campus": campus, "max_budget": budget, "min_beds": min_beds,
            "sales": len(sel), "median_miles_to_campus": median(miles) if miles else None}


def compute(rows, args):
    return {
        "q1": q1(rows),
        "q2": q2(rows),
        "q3": q3(rows),
        "q4": q4(rows),
        "q5": q5(rows),
        "q6": q6(rows),
        "q7": q7(rows, args.beds),
        "q8": q8(rows, args.q8_min, args.q8_max),
        "q9": q9(rows, args.q9_city, args.q9_state, args.q9_year),
        "q10": q10(rows, args.q10_campus, args.q10_budget, args.q10_beds),
    }


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--source", choices=["csv", "sqlite"], default="csv")
    p.add_argument("--beds", type=int, default=3)
    p.add_argument("--q8-min", type=int, default=200_000)
    p.add_argument("--q8-max", type=int, default=400_000)
    p.add_argument("--q9-city", default="Champaign")
    p.add_argument("--q9-state", default="IL")
    p.add_argument("--q9-year", type=int, default=2025)
    p.add_argument("--q10-campus", default="University of Illinois Urbana-Champaign")
    p.add_argument("--q10-budget", type=int, default=400_000)
    p.add_argument("--q10-beds", type=int, default=3)
    return p.parse_args()


def _num_or_none(v):
    return None if v in (None, "") else float(v)


def explore(rows, f):
    """Explore filters. f keys (all optional, None or '' means no filter):
    campus, city (as 'City, ST'), year (str), beds (min bedrooms, int),
    price_min, price_max, living_min, living_max (None = no living-area filter),
    garage, basement, fireplace ('yes', 'no', 'unknown' or None).
    The price rule always applies. Returns sales count, median price, median days on market."""
    feat = {"garage": "has_garage", "basement": "has_basement", "fireplace": "has_fireplace"}
    pmin = max(PRICE_MIN, f.get("price_min") or PRICE_MIN)
    pmax = min(PRICE_MAX, f.get("price_max") or PRICE_MAX)
    out = []
    for r in rows:
        if not in_scope(r):
            continue
        if f.get("campus") and r["university"] != f["campus"]:
            continue
        if f.get("city") and city_key(r) != f["city"]:
            continue
        if f.get("year") and (not r["sale_date"] or r["sale_date"][:4] != str(f["year"])):
            continue
        if f.get("beds") and (r["beds"] is None or int(float(r["beds"])) < f["beds"]):
            continue
        if not (pmin <= price_of(r) <= pmax):
            continue
        if f.get("living_min") is not None:
            la = _num_or_none(r["living_area_sqft"])
            if la is None or la <= 0 or la < f["living_min"] or la > f["living_max"]:
                continue
        ok = True
        for key, col in feat.items():
            want = f.get(key)
            if not want or want == "any":
                continue
            v = r[col]
            state = "unknown" if v in (None, "") else ("yes" if int(float(v)) == 1 else "no")
            if state != want:
                ok = False
        if not ok:
            continue
        out.append(r)
    days = [d for d in (days_on_market(r) for r in out) if d is not None]
    prices = [price_of(r) for r in out]
    return {"sales": len(out), "median_price": median(prices), "median_days": median(days)}


if __name__ == "__main__":
    args = parse_args()
    print(json.dumps(compute(load_rows(args.source), args), indent=2, sort_keys=True))
