"""Recalculate every number from the CSVs in data/ and print PASS or FAIL beside each.

Run from anywhere:  python3 scripts/check.py
Needs Python 3.8 or later and nothing else.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SF, DPS = "Samuel French", "DPS"
UNCONFIRMED = "Concord, imprint unconfirmed"
results = []


def load(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(label, actual, expected):
    ok = actual == expected
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label:<66} {actual}" + ("" if ok else f"  (expected {expected})"))


def section(name):
    print(f"\n{name}")


def percent(part, whole, digits=0):
    value = round(100 * part / whole, digits)
    return int(value) if digits == 0 else value


section("Ownership (ownership.csv)")
plays = load("ownership.csv")
houses = Counter(p["house"] for p in plays)
owners = Counter(p["owner_now"] for p in plays)
found = len(plays) - owners["not found"]
check("Plays counted", len(plays), 725)
check("Concord", owners["Concord"], 534)
check("  DPS", houses[DPS], 291)
check("  Samuel French", houses[SF], 161)
check("  Playscripts", houses["Playscripts"], 2)
check("  Imprint unconfirmed", houses[UNCONFIRMED], 80)
check("Other houses", found - owners["Concord"], 29)
check("Not found", owners["not found"], 162)
check("Concord share of plays with a known house, percent", percent(owners["Concord"], found), 95)
check("No play listed twice", len({(p["title"], p["writer"]) for p in plays}), len(plays))

section("Next play (next_play_pairs.csv)")
pairs = load("next_play_pairs.csv")
left = [p for p in pairs if p["from_house"] != p["to_house"]]
between = [p for p in left if {p["from_house"], p["to_house"]} == {SF, DPS}]
check("Pairs", len(pairs), 673)
check("Every pair starts at Samuel French or DPS", {p["from_house"] for p in pairs} == {SF, DPS}, True)
check("Stayed at the same house", len(pairs) - len(left), 564)
check("Left", len(left), 109)
check("  Left, between Samuel French and DPS", len(between), 66)
check("Stayed, percent", percent(len(pairs) - len(left), len(pairs)), 84)
check("Moves that were between Samuel French and DPS, percent", percent(len(between), len(left)), 61)

section("Newest plays, 2021-2025 (new_plays_2021_2025.csv)")
new = load("new_plays_2021_2025.csv")
new_owners = Counter(p["owner_now"] for p in new)
check("Plays counted", len(new), 148)
check("Every year is 2021 to 2025", all(2021 <= int(p["year"]) <= 2025 for p in new), True)
check("Concord", new_owners["Concord"], 108)
check("TRW", new_owners["TRW"], 35)
check("Dramatic Publishing", new_owners["Dramatic Publishing"], 5)
check("Concord share, percent", percent(new_owners["Concord"], len(new)), 73)

section("Concord Now Playing, Sept 30 and Nov 10, 2026 (now_playing_distribution.csv)")
dist = sorted(((int(r["listings_per_title"]), int(r["titles"])) for r in load("now_playing_distribution.csv")), reverse=True)


def top_share(rows, size):
    """Share of all listings held by the `size` most-listed titles."""
    total, taken, held = sum(n * t for n, t in rows), 0, 0
    for listings, titles in rows:
        use = min(titles, size - taken)
        taken, held = taken + use, held + use * listings
    return percent(held, total)


titles = sum(t for _, t in dist)
listed = sum(t for n, t in dist if n > 0)
listings = sum(n * t for n, t in dist)
twelve = sum(t for n, t in dist if n >= 12)
check("Productions, exact", listings, 12545)
check("Productions, 12,500 or more", listings >= 12500, True)
check("Titles, to the nearest hundred", round(titles, -2), 8300)
check("Titles listed twelve or more times, to the nearest ten", round(twelve, -1), 220)
check("Top tenth of all titles: percent of listings", top_share(dist, round(titles * 0.1)), 85)
check("Titles with at least one listing", listed, 2289)
check("Top tenth of listed titles: percent of listings", top_share(dist, round(listed * 0.1)), 60)

section("Dramatists Guild Foundation grants to individuals (dgf_grants_by_year.csv)")
EXPECTED_GRANTS = {"2016": (69, 130927), "2017": (70, 347861), "2018": (91, 370631), "2019": (90, 277015), "2020": (578, 1208199),
                   "2021": (689, 1712069), "2022": (622, 1087050), "2023": (321, 1039430), "2024": (274, 664358), "2025": (169, 528773)}
grants = {r["fiscal_year_end"][:4]: (int(r["recipients"]), int(r["dollars"])) for r in load("dgf_grants_by_year.csv")}
for year, expected in EXPECTED_GRANTS.items():
    check(f"{year}: recipients, dollars", grants.get(year), expected)

section("Concord Theatricals staff directory (staff_directory_counts.csv)")
staff = {r["snapshot_date"]: int(r["people_listed"]) for r in load("staff_directory_counts.csv")}
for day, expected in (("2025-01-14", 26), ("2026-01-01", 26), ("2026-11-05", 33)):
    check(day, staff.get(day), expected)

section("The fly speck (revenue_comparison.csv)")
money = {r["item"]: float(r["value"]) for r in load("revenue_comparison.csv")}
theatre = money["concord_theatricals_licensing_2021"] + money["broadway_licensing_yearly_revenue"]
bmg = money["bmg_with_concord_yearly_revenue"]
bertelsmann = money["bertelsmann_yearly_revenue"] * money["usd_per_eur_2026_average"]
check("Concord Theatricals, estimate, $ million", round(theatre), 135)
check("Bertelsmann, $ billion", round(bertelsmann / 1000, 1), 26.4)
check("Concord Theatricals in BMG with Concord, percent", percent(theatre, bmg), 6)
check("BMG with Concord in Bertelsmann, percent", percent(bmg, bertelsmann), 8)
check("Concord Theatricals in Bertelsmann, percent", percent(theatre, bertelsmann, 1), 0.5)

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
