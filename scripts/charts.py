"""Redraw the data charts from the CSVs in data/ and save them as SVG files in charts/.

Run from anywhere:  python3 scripts/charts.py
Needs Python 3.8 or later and nothing else.
"""
import csv
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, TEAL, SOFT, GRAY, LIGHT, MUTED = "#f4f4f2", "#141615", "#1f6f67", "#5f9c95", "#9ea29c", "#dcddd8", "#5c605d"
WIDTH, LEFT, FULL = 1000, 40, 920


def load(name):
    with open(ROOT / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Chart:
    def __init__(self, height, title, subtitle, note):
        self.height, self.title = height, title
        self.parts = ['<defs><pattern id="hatch" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
                      f'<rect width="8" height="8" fill="{PAPER}"/><rect width="2.5" height="8" fill="{TEAL}"/></pattern></defs>',
                      f'<rect width="{WIDTH}" height="{height}" fill="{PAPER}"/>']
        self.text(LEFT, 52, title, 30, family="Georgia, serif")
        self.text(LEFT, 82, subtitle, 15, MUTED)
        self.text(LEFT, height - 22, note, 12, MUTED)

    def text(self, x, y, s, size=15, color=INK, weight="normal", anchor="start", family="Helvetica, Arial, sans-serif"):
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" font-weight="{weight}" '
                          f'text-anchor="{anchor}" font-family="{family}">{escape(str(s))}</text>')

    def bar(self, x, y, w, h, fill):
        edge = f' stroke="{TEAL}"' if fill.startswith("url") else f' stroke="{PAPER}"'
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" fill="{fill}"{edge}/>')

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {self.height}" role="img">'
               f'<title>{escape(self.title)}</title>' + "".join(self.parts) + "</svg>\n")
        (ROOT / "charts").mkdir(exist_ok=True)
        (ROOT / "charts" / name).write_text(svg, encoding="utf-8")
        print("wrote charts/" + name)


def ownership():
    houses = Counter(r["house"] for r in load("ownership.csv"))
    total = sum(houses.values())
    french, unknown, missing = houses["Samuel French"], houses["Concord, imprint unconfirmed"], houses["not found"]
    dps = houses["DPS"] + houses["Playscripts"]
    concord = french + dps + unknown
    other = total - concord - missing
    c = Chart(500, "Same plays, one owner", f"Who licenses {total} plays, before and after Concord bought DPS in May 2025",
              "Unweighted count of plays. Plays in DPS catalogs from 2005 to 2021 are assumed to be with Concord now. See METHODOLOGY.md.")
    x0, scale, h = 130, (FULL - 90) / total, 84
    before = [(french, TEAL, "Samuel French", "white"), (dps, SOFT, "DPS + Playscripts", INK), (unknown, "url(#hatch)", "", INK),
              (other, GRAY, "", INK), (missing, LIGHT, "Not found", INK)]
    after = [(concord, TEAL, "Concord", "white"), (other, GRAY, "", INK), (missing, LIGHT, "Not found", INK)]
    for y, name, sub, row in ((130, "Before", "to May 2025", before), (270, "After", "today", after)):
        c.text(LEFT, y + 40, name, 17, weight="bold")
        c.text(LEFT, y + 60, sub, 12, MUTED)
        x = x0
        for count, fill, label, color in row:
            c.bar(x, y, count * scale, h, fill)
            if label:
                c.text(x + 10, y + 34, label, 14, color)
                c.text(x + 10, y + 62, count, 21, color, "bold")
            else:
                c.text(x + count * scale / 2, y + h + 20, count, 14, INK, anchor="middle")
            x += count * scale
    for x, fill, label in ((LEFT, "url(#hatch)", "At Concord today, imprint unconfirmed"), (380, GRAY, "Other houses")):
        c.bar(x, 410, 18, 18, fill)
        c.text(x + 28, 424, label, 14)
    c.save("ownership.svg")


def new_plays():
    rows = load("new_plays_2021_2025.csv")
    houses = Counter(r["house"] for r in rows)
    concord = sum(r["owner_now"] == "Concord" for r in rows)
    other = houses["Playscripts"] + houses["Concord, imprint unconfirmed"]
    bars = [("Samuel French", houses["Samuel French"], TEAL), ("DPS", houses["DPS"], TEAL), ("Other Concord", other, TEAL),
            ("TRW", houses["TRW"], GRAY), ("Dramatic Publishing", houses["Dramatic Publishing"], GRAY)]
    c = Chart(500, "Two covers, one owner", f"{len(rows)} new plays, 2021 to 2025, by the house that licenses them",
              "Plays with no house found aren't counted. See METHODOLOGY.md.")
    for i, (name, n, fill) in enumerate(bars):
        y = 120 + i * 62
        c.text(230, y + 30, name, 17, anchor="end")
        c.bar(250, y, n * 8, 44, fill)
        c.text(262 + n * 8, y + 30, n, 20, weight="bold")
    c.text(LEFT, 448, f"{concord} of {len(rows)} belong to Concord. Other Concord: {houses['Playscripts']} Playscripts, "
           f"{houses['Concord, imprint unconfirmed']} with no confirmed imprint.", 14, MUTED)
    c.save("new_plays.svg")


def fly_speck():
    m = {r["item"]: float(r["value"]) for r in load("revenue_comparison.csv")}
    known, assumed = m["concord_theatricals_licensing_2021"], m["broadway_licensing_yearly_revenue"]
    theatre, bmg = known + assumed, m["bmg_with_concord_yearly_revenue"]
    parent = m["bertelsmann_yearly_revenue"] * m["usd_per_eur_2026_average"]
    c = Chart(660, "The fly speck, to scale", "How much of BMG's money, and then Bertelsmann's, might come from Concord Theatricals",
              "Musicals and plays together. Sources and limits for every input: data/revenue_comparison.csv")
    y = 130
    c.text(LEFT, y, "1. What theatre might bring in each year (estimate)", 17, weight="bold")
    c.bar(LEFT, y + 16, known / bmg * FULL, 48, TEAL)
    c.bar(LEFT + known / bmg * FULL, y + 16, assumed / bmg * FULL, 48, "url(#hatch)")
    c.text(LEFT + theatre / bmg * FULL + 14, y + 36, f"About ${theatre:.0f}M", 17, TEAL, "bold")
    c.text(LEFT + theatre / bmg * FULL + 14, y + 57, f"${known:.0f}M reported by Forbes in 2021, plus ${assumed:.0f}M assumed (hatched)", 14, MUTED)
    y = 290
    c.text(LEFT, y, f"2. That estimate inside BMG with Concord, ${bmg / 1000:.1f}B a year (same scale)", 17, weight="bold")
    c.bar(LEFT, y + 16, FULL, 48, GRAY)
    c.bar(LEFT + FULL * (1 - theatre / bmg), y + 16, theatre / bmg * FULL, 48, TEAL)
    c.text(LEFT + FULL, y + 88, f"Concord Theatricals: about {100 * theatre / bmg:.0f}%", 15, TEAL, "bold", "end")
    y = 450
    c.text(LEFT, y, f"3. BMG inside Bertelsmann, about ${parent / 1000:.1f}B a year (new scale)", 17, weight="bold")
    c.bar(LEFT, y + 16, FULL, 48, LIGHT)
    c.bar(LEFT + FULL * (1 - bmg / parent), y + 16, bmg / parent * FULL, 48, GRAY)
    c.bar(LEFT + FULL * (1 - theatre / parent), y + 16, theatre / parent * FULL, 48, TEAL)
    c.text(LEFT + FULL, y + 88, f"BMG with Concord: about {100 * bmg / parent:.0f}%", 15, INK, "normal", "end")
    c.text(LEFT + FULL, y + 110, f"Concord Theatricals: about {100 * theatre / parent:.1f}%", 15, TEAL, "bold", "end")
    c.save("fly_speck.svg")


if __name__ == "__main__":
    ownership()
    new_plays()
    fly_speck()
