"""Data art: the alert frieze. Every IceCat-1 alert track as a cone of light.

Reads data/raw/IceCat-1/IceCube_Gold_Bronze_Tracks.csv (run scripts/pull_data.py first)
and writes the frieze into theme/specimen.html between the frieze markers, plus
theme/art/alert-frieze.json (the numbers the caption and table quote).

The rules (nothing invented, nothing random):
  - across: time, from the first alert (May 2011) to the last (October 2023);
  - up and down: where in the sky, north at the top (equal-area: by the sine of declination);
  - size: the alert's estimated neutrino energy (log scale), so a bigger cone means more energy;
  - fill: the cone fills from its base up to the alert's chance of being made in deep space
    (IceCube's "signalness"), so a half-full cone is a 50% chance;
  - outline: Gold alerts in gold with a small diamond at the tip, Bronze in bronze with a ring,
    so the kind of alert never depends on colour alone;
  - every cone has the same shape: light leaves a muon at about 41 degrees in ice.
The frieze is drawn twice, one row for wide screens and three rows for narrow ones, so
nothing scrolls sideways at 320px. Colours are CSS classes, so they follow the tokens.
Run: .venv/bin/python -I scripts/make_alert_frieze.py
"""
import csv
import json
import math
import pathlib
import re
import statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "raw" / "IceCat-1" / "IceCube_Gold_Bronze_Tracks.csv"
PAGE = ROOT / "theme" / "specimen.html"
STATS = ROOT / "theme" / "art" / "alert-frieze.json"
TAN = math.tan(math.radians(41))
HIGHLIGHT = "IC170922A"   # the alert that pointed to the blazar TXS 0506+056 (2017)


def mjd_to_year(mjd):
    return 2000 + (mjd - 51544.5) / 365.25


def load():
    rows = list(csv.DictReader(open(SRC, newline="")))
    out = []
    for r in rows:
        out.append({
            "name": r["NAME"], "t": mjd_to_year(float(r["EVENTMJD"])), "date": r["START"][:10],
            "dec": float(r["DEC"]), "energy": float(r["ENERGY"]), "signal": float(r["SIGNAL"]),
            "gold": r["I3TYPE"].endswith("gold"),
        })
    return sorted(out, key=lambda a: a["t"])


def svg(alerts, rows, width, row_h, font, label_gap, ident, title, desc):
    """rows: list of (year_from, year_to). Returns one SVG string."""
    lo_e = math.log10(min(a["energy"] for a in alerts))
    hi_e = math.log10(max(a["energy"] for a in alerts))
    pad_x, pad_top = font * 0.6, row_h * 0.16
    hmax_frac = 0.17
    band = row_h - pad_top - label_gap
    height = len(rows) * row_h
    p = [f'<svg class="frieze__svg" viewBox="0 0 {width} {height:.0f}" role="img" '
         f'aria-labelledby="{ident}-t {ident}-d" focusable="false">',
         f'<title id="{ident}-t">{title}</title><desc id="{ident}-d">{desc}</desc>']
    for i, (y0, y1) in enumerate(rows):
        top = i * row_h + pad_top
        sx = (width - 2 * pad_x) / (y1 - y0)
        X = lambda t: pad_x + (t - y0) * sx
        sky = band * (1 - hmax_frac)          # tips stay high enough that no cone reaches the labels
        eq = top + sky / 2
        p.append(f'<path class="frieze__equator" d="M{pad_x:.1f} {eq:.1f}H{width - pad_x:.1f}"/>')
        for y in range(math.floor(y0), math.floor(y1) + 1):
            x = max(X(y), pad_x)
            if y > y0:
                p.append(f'<path class="frieze__tick" d="M{x:.1f} {top - pad_top * 0.4:.1f}V{top + band:.1f}"/>')
            span_end = min(X(min(y + 1, y1)), width - pad_x)
            if y < y1 and span_end - x > font * 2.8:   # label only years with room, centered in their span
                p.append(f'<text class="frieze__year" x="{(x + span_end) / 2:.1f}" y="{top + band + label_gap * 0.78:.1f}" font-size="{font}" text-anchor="middle">{y}</text>')
        for a in (a for a in alerts if y0 <= a["t"] < y1):
            x = X(a["t"])
            tip = top + sky * (1 - math.sin(math.radians(a["dec"]))) / 2
            h = band * (0.045 + (hmax_frac - 0.045) * (math.log10(a["energy"]) - lo_e) / (hi_e - lo_e))
            w = h * TAN
            base = tip + h
            lvl = base - a["signal"] * h                 # fill line
            wl = (lvl - tip) * TAN
            kind = "gold" if a["gold"] else "bronze"
            p.append(f'<g class="frieze__cone frieze__cone--{kind}">')
            p.append(f'<path class="frieze__fill" d="M{x - w:.1f} {base:.1f}L{x + w:.1f} {base:.1f}L{x + wl:.1f} {lvl:.1f}L{x - wl:.1f} {lvl:.1f}Z"/>')
            p.append(f'<path class="frieze__edge" d="M{x - w:.1f} {base:.1f}L{x:.1f} {tip:.1f}L{x + w:.1f} {base:.1f}"/>')
            m = max(1.6, font * 0.12)
            if a["gold"]:
                p.append(f'<path class="frieze__mark" d="M{x:.1f} {tip - m:.1f}l{m:.1f} {m:.1f}l{-m:.1f} {m:.1f}l{-m:.1f} {-m:.1f}z"/>')
            else:
                p.append(f'<circle class="frieze__ring" cx="{x:.1f}" cy="{tip:.1f}" r="{m:.1f}"/>')
            p.append("</g>")
            if a["name"] == HIGHLIGHT:
                p.append(f'<circle class="frieze__halo" cx="{x:.1f}" cy="{tip + h * 0.55:.1f}" r="{h * 0.95 + m * 2:.1f}"/>')
    p.append("</svg>")
    return "\n".join(p)


def main():
    alerts = load()
    n = len(alerts)
    gold = sum(a["gold"] for a in alerts)
    first, last = alerts[0], alerts[-1]
    t0 = math.floor(first["t"] * 12) / 12
    t1 = math.ceil(last["t"] * 12) / 12
    biggest = max(alerts, key=lambda a: a["energy"])
    likeliest = max(alerts, key=lambda a: a["signal"])
    hl = next(a for a in alerts if a["name"] == HIGHLIGHT)
    med = statistics.median(a["signal"] for a in alerts)
    years = {}
    for a in alerts:
        y = years.setdefault(int(a["t"]), {"alerts": 0, "gold": 0, "bronze": 0, "signal": []})
        y["alerts"] += 1
        y["gold" if a["gold"] else "bronze"] += 1
        y["signal"].append(a["signal"])
    table = [{"year": y, "alerts": v["alerts"], "gold": v["gold"], "bronze": v["bronze"],
              "median_chance": round(statistics.median(v["signal"]) * 100)} for y, v in sorted(years.items())]

    title = f"{n} IceCube alert tracks, {first['date'][:7]} to {last['date'][:7]}, each drawn as a cone of light"
    desc = (f"Time runs left to right; higher means further north in the sky. Bigger cones had more energy. "
            f"Each cone is filled from its base to its chance of being made in deep space. {gold} Gold alerts have a diamond "
            f"at the tip, {n - gold} Bronze alerts a ring. Half of all alerts had a chance of {round(med * 100)}% or less. "
            f"The biggest cone, {biggest['name']}, had only a {round(biggest['signal'] * 100)}% chance. "
            f"The circled cone is {HIGHLIGHT}, the 2017 alert that led telescopes to the blazar TXS 0506+056; "
            f"its chance was {round(hl['signal'] * 100)}%.")
    wide = svg(alerts, [(t0, t1)], 1600, 380, 28, 44, "fw", title, desc)
    cuts = [t0, 2015.0, 2019.0, t1]
    narrow = svg(alerts, list(zip(cuts[:-1], cuts[1:])), 800, 300, 38, 56, "fn", title, desc)

    rows_html = "\n".join(
        f'          <tr><th scope="row">{r["year"]}</th><td class="num">{r["alerts"]}</td><td class="num">{r["gold"]}</td>'
        f'<td class="num">{r["bronze"]}</td><td class="num">{r["median_chance"]}%</td></tr>' for r in table)
    list_html = "\n".join(
        f'        <li><strong>{r["year"]}</strong> · {r["alerts"]} alerts ({r["gold"]} Gold, {r["bronze"]} Bronze) · '
        f'half had a chance of {r["median_chance"]}% or less</li>' for r in table)
    block = f'''<!-- frieze:start (generated by scripts/make_alert_frieze.py; edit the script, not this block) -->
<section class="frieze" aria-labelledby="frieze-h">
  <h2 id="frieze-h" class="frieze__h">Every Alert, 2011 to 2023</h2>
  <div class="frieze__art frieze__art--wide">
{wide}
  </div>
  <div class="frieze__art frieze__art--narrow">
{narrow}
  </div>
  <p class="frieze__caption">Each cone is one of IceCube's {n} alert tracks from IceCat-1. Across: time. Higher: further north in the sky. Bigger: more energy. Each cone is filled up to its chance of being made in deep space. A diamond at the tip marks a Gold alert and a ring a Bronze one. The biggest cone, {biggest['name']}, had only a {round(biggest['signal'] * 100)}% chance: more energy doesn't mean more likely. The circled cone is {HIGHLIGHT}, the alert that led telescopes to the blazar TXS 0506+056 in 2017 ({round(hl['signal'] * 100)}%).</p>
  <details class="frieze__numbers">
    <summary>The numbers behind the frieze</summary>
    <div class="data-wrap">
      <table class="data frieze__table">
        <caption>IceCat-1 alert tracks by year</caption>
        <thead><tr><th scope="col">Year</th><th scope="col">Alerts</th><th scope="col">Gold</th><th scope="col">Bronze</th><th scope="col">Half at or below</th></tr></thead>
        <tbody>
{rows_html}
        </tbody>
      </table>
      <ul class="ref-list" aria-label="IceCat-1 alert tracks by year">
{list_html}
      </ul>
    </div>
  </details>
</section>
<!-- frieze:end -->'''
    page = PAGE.read_text()
    new, k = re.subn(r"<!-- frieze:start.*?<!-- frieze:end -->", lambda _: block, page, flags=re.S)
    if k != 1:
        raise SystemExit("frieze markers not found exactly once in specimen.html")
    PAGE.write_text(new)
    STATS.write_text(json.dumps({
        "alerts": n, "gold": gold, "bronze": n - gold, "first": first["date"], "last": last["date"],
        "median_chance": round(med, 3), "biggest": {"name": biggest["name"], "energy_TeV": biggest["energy"], "chance": biggest["signal"]},
        "likeliest": {"name": likeliest["name"], "chance": likeliest["signal"]},
        "highlight": {"name": HIGHLIGHT, "chance": hl["signal"], "energy_TeV": hl["energy"]},
        "by_year": table,
        "source": "IceCube Collaboration, IceCat-1 (doi:10.7910/DVN/SCRUCD), CC0 1.0",
    }, indent=2))
    print(f"{n} alerts, {gold} Gold; median chance {med:.3f}; biggest {biggest['name']} {biggest['signal']}; wrote frieze")


if __name__ == "__main__":
    main()
