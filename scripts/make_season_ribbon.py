"""Data art: the season ribbon. Fourteen years of IceCube, woven from event times and energies.

Reads the IceTracks-DR2 event and uptime files (run scripts/pull_data.py first) and writes:
  theme/art/ribbon-wide.webp, theme/art/ribbon-tall.webp  (the woven ribbon, transparent)
  theme/art/season-ribbon.json                           (the numbers the table quotes)
  the labelled SVG block in theme/specimen.html, between the ribbon markers.

The rules (nothing invented, nothing random):
  - along the ribbon: time, 6 April 2008 to 23 May 2022, one column every few days;
  - the ribbon's width: how many strings were running (40, 59, 79, then all 86), so the
    ribbon widens as the detector was built;
  - across the ribbon: muon energy, low at one edge and high at the other (log scale);
  - brightness: events per day of detector running in that column and energy, so a
    column with no running time is dark (a gap), not dim.
Drawn twice: a wide ribbon for wide screens and a tall one (time running down) for phones.
Run: .venv/bin/python -I scripts/make_season_ribbon.py
"""
import datetime
import json
import math
import pathlib
import re
import subprocess

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "data" / "raw" / "IceTracks-DR2"
PAGE = ROOT / "theme" / "specimen.html"
ART = ROOT / "theme" / "art"
SEASONS = [  # file stem, label, strings
    ("IC40", "IC40", 40), ("IC59", "IC59", 59), ("IC79", "IC79", 79),
    ("IC86_I", "IC86-2011", 86), ("IC86_II", "IC86-2012", 86), ("IC86_III", "IC86-2013", 86),
    ("IC86_IV", "IC86-2014", 86), ("IC86_V", "IC86-2015", 86), ("IC86_VI", "IC86-2016", 86),
    ("IC86_VII", "IC86-2017", 86), ("IC86_VIII", "IC86-2018", 86), ("IC86_IX", "IC86-2019", 86),
    ("IC86_X", "IC86-2020", 86), ("IC86_XI", "IC86-2021", 86),
]
LEN, THICK = 1600, 200          # ribbon length and full (86-string) width, in pixels
LOGE = (2.0, 7.0)               # log10(E/GeV) across the ribbon
STOPS = [  # brightness 0..1 -> colour (tokens: e1..e5 dark, frame-accent, lamplight)
    (0.00, (0x24, 0x3B, 0x5E)), (0.30, (0x1A, 0x67, 0xC2)), (0.55, (0x49, 0x9F, 0xE3)),
    (0.78, (0x80, 0xC7, 0xF8)), (0.92, (0x73, 0xDB, 0xB9)), (1.00, (0xF5, 0xE6, 0xC8)),
]


def mjd_date(m):
    return datetime.date(1858, 11, 17) + datetime.timedelta(days=float(m))


def colour(b):
    xs = [s[0] for s in STOPS]
    return np.stack([np.interp(b, xs, [s[1][k] for s in STOPS]) for k in range(3)], -1) / 255


def main():
    ev, up, rows = [], [], []
    for stem, label, strings in SEASONS:
        e = np.loadtxt(D / "events" / f"{stem}_exp.csv", comments="#")
        u = np.loadtxt(D / "uptime" / f"{stem}_exp.csv", comments="#", ndmin=2)
        live = float((u[:, 1] - u[:, 0]).sum())
        ev.append(np.c_[e[:, 3], e[:, 4], np.full(len(e), strings)])
        up.append(np.c_[u, np.full(len(u), strings)])
        rows.append({"season": label, "strings": strings, "first": str(mjd_date(e[:, 3].min())),
                     "last": str(mjd_date(e[:, 3].max())), "events": int(len(e)),
                     "live_days": round(live, 1), "per_day": round(len(e) / live)})
    ev, up = np.vstack(ev), np.vstack(up)
    t0, t1 = ev[:, 0].min(), ev[:, 0].max()
    col = lambda t: np.clip(((t - t0) / (t1 - t0) * LEN).astype(int), 0, LEN - 1)

    # livetime per column (exact: each good run is split across the columns it spans)
    live = np.zeros(LEN)
    strings = np.zeros(LEN)
    edges = t0 + (t1 - t0) * np.arange(LEN + 1) / LEN
    for a, b, s in up:
        i0, i1 = np.searchsorted(edges, [a, b], side="right") - 1
        for i in range(max(i0, 0), min(i1, LEN - 1) + 1):
            ov = min(b, edges[i + 1]) - max(a, edges[i])
            if ov > 0:
                live[i] += ov
                strings[i] = max(strings[i], s)
    # carry the detector size across gaps so the ribbon's outline stays whole
    last = 40
    for i in range(LEN):
        strings[i] = strings[i] or last
        last = strings[i]

    # events per (column, energy row), as events per day of running
    rows_e = THICK
    ei = np.clip(((ev[:, 1] - LOGE[0]) / (LOGE[1] - LOGE[0]) * rows_e).astype(int), 0, rows_e - 1)
    grid = np.zeros((rows_e, LEN))
    np.add.at(grid, (ei, col(ev[:, 0])), 1)
    rate = np.where(live > 0, grid / np.maximum(live, 1e-9), 0)
    ref = np.quantile(rate[rate > 0], 0.995)
    bright = np.clip(np.log1p(rate / ref * 40) / np.log1p(40), 0, 1)

    # lay the energy rows across a ribbon whose width follows the number of strings
    img = np.zeros((THICK + 8, LEN, 4))
    mid = (THICK + 8) / 2
    for i in range(LEN):
        w = THICK * strings[i] / 86
        top = mid - w / 2
        ys = np.arange(math.ceil(top), math.floor(top + w))
        if not len(ys):
            continue
        # energy rises from the bottom edge to the top edge of the ribbon
        src = np.clip(((top + w - ys - 0.5) / w * rows_e).astype(int), 0, rows_e - 1)
        b = bright[src, i]
        img[ys, i, :3] = colour(b)
        img[ys, i, 3] = np.where(live[i] > 0, 0.25 + 0.75 * b, 0.06)  # a gap is dark, not missing

    ART.mkdir(parents=True, exist_ok=True)
    rgba = Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA")
    for name, im in (("ribbon-wide", rgba), ("ribbon-tall", rgba.transpose(Image.Transpose.ROTATE_270))):
        png = ART / f"{name}.png"
        im.save(png)
        subprocess.run(["cwebp", "-quiet", "-q", "85", "-alpha_q", "95", str(png), "-o", str(png.with_suffix(".webp"))], check=True)
        png.unlink()

    # ---- labelled SVG, drawn twice ----
    def year_spans():
        y = mjd_date(t0).year
        out = []
        while True:
            a = max(t0, (datetime.date(y, 1, 1) - datetime.date(1858, 11, 17)).days)
            b = min(t1, (datetime.date(y + 1, 1, 1) - datetime.date(1858, 11, 17)).days)
            if a >= t1:
                break
            out.append((y, (a - t0) / (t1 - t0), (b - t0) / (t1 - t0)))
            y += 1
        return out

    changes = []
    seen = None
    for r in rows:
        if r["strings"] != seen:
            m = (datetime.date.fromisoformat(r["first"]) - datetime.date(1858, 11, 17)).days
            changes.append(((m - t0) / (t1 - t0), r["strings"]))
            seen = r["strings"]

    title = "Fourteen years of IceCube, 2008 to 2022, woven as one ribbon"
    desc = ("Time runs along the ribbon. Its width is the number of strings running: 40 in 2008, 59 in 2009, "
            "79 in 2010, and all 86 from May 2011, so it widens as the detector was built. Energy runs across it, "
            "low to high. Brightness is events per day of running. "
            f"The rate rose from {rows[0]['per_day']} a day with 40 strings to about {rows[-1]['per_day']} a day with all 86. "
            "The first two years kept fewer, more energetic events, so their weave sits higher. Dark threads are gaps when the detector wasn't taking good data.")

    def wide_svg():
        W, H, font = 1600, 330, 28
        x0, y0 = 0, 70
        p = [f'<svg class="ribbon__svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="rw-t rw-d" focusable="false">',
             f'<title id="rw-t">{title}</title><desc id="rw-d">{desc}</desc>',
             f'<image href="art/ribbon-wide.webp" x="{x0}" y="{y0}" width="{LEN}" height="{THICK + 8}" preserveAspectRatio="none"/>']
        for frac, s in changes:
            x = x0 + frac * LEN
            p.append(f'<path class="ribbon__mark" d="M{x:.1f} {y0 - 30}V{y0 + THICK + 8}"/>')
            p.append(f'<text class="ribbon__label" x="{x + 8:.1f}" y="{y0 - 38}" font-size="{font}">{s}{" strings" if s == 86 else ""}</text>')  # labels are ~1 year apart: numbers, then the word once
        for y, a, b in year_spans():
            xa, xb = x0 + a * LEN, x0 + b * LEN
            if a > 0:
                p.append(f'<path class="ribbon__tick" d="M{xa:.1f} {y0 + THICK + 8}v14"/>')
            if xb - xa > font * 2.6:
                p.append(f'<text class="ribbon__year" x="{(xa + xb) / 2:.1f}" y="{y0 + THICK + 50}" font-size="{font}" text-anchor="middle">{y}</text>')
        p.append("</svg>")
        return "\n".join(p)

    def tall_svg():
        W, H, font = 800, 1720, 38
        x0, y0 = 40, 60
        RW = 330                      # the tall ribbon is drawn wider; only its energy axis stretches
        p = [f'<svg class="ribbon__svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="rt-t rt-d" focusable="false">',
             f'<title id="rt-t">{title}</title><desc id="rt-d">{desc}</desc>',
             f'<image href="art/ribbon-tall.webp" x="{x0}" y="{y0}" width="{RW}" height="{LEN}" preserveAspectRatio="none"/>']
        for y, a, b in year_spans():
            ya, yb = y0 + a * LEN, y0 + b * LEN
            if a > 0:
                p.append(f'<path class="ribbon__tick" d="M{x0 + RW:.1f} {ya:.1f}h18"/>')
            if yb - ya > font * 1.3:
                p.append(f'<text class="ribbon__year" x="{x0 + RW + 30}" y="{(ya + yb) / 2 + font * 0.35:.1f}" font-size="{font}">{y}</text>')
        for frac, s in changes:
            yv = y0 + frac * LEN
            p.append(f'<path class="ribbon__mark" d="M{x0 - 20} {yv:.1f}H{x0 + RW}"/>')
            p.append(f'<text class="ribbon__label" x="{x0 + RW + 160}" y="{yv + font * 0.35 + (font if frac == 0 else 0):.1f}" font-size="{font}">{s} strings</text>')
        p.append("</svg>")
        return "\n".join(p)

    rows_html = "\n".join(
        f'          <tr><th scope="row">{r["season"]}</th><td class="num">{r["strings"]}</td><td>{r["first"]} to {r["last"]}</td>'
        f'<td class="num">{r["events"]:,}</td><td class="num">{r["live_days"]}</td><td class="num">{r["per_day"]}</td></tr>' for r in rows)
    list_html = "\n".join(
        f'        <li><strong>{r["season"]}</strong> · {r["strings"]} strings · {r["first"]} to {r["last"]} · '
        f'{r["events"]:,} events in {r["live_days"]} days of running · {r["per_day"]} a day</li>' for r in rows)
    block = f'''<!-- ribbon:start (generated by scripts/make_season_ribbon.py; edit the script, not this block) -->
<section class="ribbon" aria-labelledby="ribbon-h">
  <h2 id="ribbon-h" class="frieze__h">Fourteen years, one ribbon</h2>
  <div class="ribbon__art ribbon__art--wide">
{wide_svg()}
  </div>
  <div class="ribbon__art ribbon__art--tall">
{tall_svg()}
  </div>
  <p class="frieze__caption">Every one of the {sum(r["events"] for r in rows):,} events, woven by when it arrived and how energetic it was. The ribbon widens as IceCube was built, from 40 strings in 2008 to all 86 in May 2011. Energy rises from one edge to the other; brighter means more events per day of running. The rate went from {rows[0]["per_day"]} a day to about {rows[-1]["per_day"]}. The first two years kept fewer, more energetic events, so their weave sits higher. Dark threads are gaps when the detector wasn't taking good data.</p>
  <details class="frieze__numbers">
    <summary>The numbers behind the ribbon</summary>
    <div class="data-wrap">
      <table class="data">
        <caption>IceTracks-DR2 by season</caption>
        <thead><tr><th scope="col">Season</th><th scope="col">Strings</th><th scope="col">Dates</th><th scope="col">Events</th><th scope="col">Days running</th><th scope="col">Per day</th></tr></thead>
        <tbody>
{rows_html}
        </tbody>
      </table>
      <ul class="ref-list" aria-label="IceTracks-DR2 by season">
{list_html}
      </ul>
    </div>
  </details>
</section>
<!-- ribbon:end -->'''
    page = PAGE.read_text()
    new, k = re.subn(r"<!-- ribbon:start.*?<!-- ribbon:end -->", lambda _: block, page, flags=re.S)
    if k != 1:
        raise SystemExit("ribbon markers not found exactly once in specimen.html")
    PAGE.write_text(new)
    (ART / "season-ribbon.json").write_text(json.dumps({
        "seasons": rows, "events": int(sum(r["events"] for r in rows)),
        "columns": LEN, "days_per_column": round((t1 - t0) / LEN, 2), "log10_E_range": LOGE,
        "source": "IceCube Collaboration, IceTracks-DR2 (doi:10.7910/DVN/MMIIZA), CC0 1.0",
    }, indent=2))
    print(f"ribbon: {LEN} columns of {(t1 - t0) / LEN:.2f} days; rates {[r['per_day'] for r in rows]}")


if __name__ == "__main__":
    main()
