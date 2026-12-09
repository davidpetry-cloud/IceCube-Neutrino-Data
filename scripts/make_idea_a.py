"""Idea A, "Real Sky or Shuffled Sky?": the numbers, sky maps and figures for site/real-or-shuffled.html.

Reads data/raw/IceTracks-DR2/events/*.csv (run scripts/pull_data.py first). Writes:
  - site/art/score-*.webp: the real sky and three shuffled skies, drawn the same way;
  - site/data/idea-a.json: every number the page quotes, with the seed;
  - the generated blocks in site/real-or-shuffled.html, between the quiz and look markers,
    and the same blocks in Spanish in es/site/real-or-shuffled.html (write_blocks_es).

The method, in plain words:
  - A "patch" is a piece of sky 2 degrees tall and 2 degrees wide (box: +-1 deg in declination,
    +-1 deg / cos(dec) in right ascension), about four full Moons across.
  - A shuffled sky keeps every event's declination and gives it a new right ascension, drawn
    evenly around the sky. Over 14 years the Earth's turning spreads the detector evenly in
    right ascension, so this is how IceCube builds a sky with no sources in it.
  - A patch's score is how far its count sits above the average for its band of declination,
    in steps of the usual chance wobble: (count - average) / sqrt(average).
  - The polar caps (beyond +-80 deg) are left out, where the patch shape breaks down.
Randomness is only in the shuffles, and it is seeded, so every run gives the same skies.
Run: .venv/bin/python -I scripts/make_idea_a.py   (about 10 minutes)
"""
import json
import pathlib
import re
import subprocess

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVENTS = ROOT / "data" / "raw" / "IceTracks-DR2" / "events"
CACHE = ROOT / "data" / "raw" / "events-cache.npz"      # gitignored with the raw data
SITE = ROOT / "site"
ART = SITE / "art"
PAGE = SITE / "real-or-shuffled.html"
PAGE_ES = ROOT / "es" / "site" / "real-or-shuffled.html"
SEED = 20261204
N_NAMED = 1000          # shuffles for the named places
N_ANY = 100             # shuffles for "anywhere" (each needs a whole-sky map)
QUIZ_SEEDS = 3          # shuffled skies shown in the quiz
REAL_SLOT = 2           # the real sky is "Sky C" (0-based), not the first or last

S = 0.25                # grid step, degrees
HALF = 1.0              # half-size of a patch, degrees
DEC_MAX = 80.0
DECS = np.arange(-DEC_MAX, DEC_MAX, S) + S / 2      # row centers
NRA = int(round(360 / S))

PLACES = [
    {"key": "ngc1068", "name": "NGC 1068", "ra": 40.67, "dec": -0.01,
     "what": "a nearby active galaxy. IceCube reported evidence of neutrinos from it in 2022",
     "what_es": "una galaxia activa cercana. En 2022, IceCube presentó evidencia de neutrinos que vienen de ella"},
    {"key": "txs0506", "name": "TXS 0506+056", "ra": 77.36, "dec": 5.69,
     "what": "a distant active galaxy. An IceCube alert in 2017 pointed telescopes to it",
     "what_es": "una galaxia activa lejana. En 2017, una alerta de IceCube dirigió los telescopios hacia ella"},
]

# The map's colour ramp, from the frame's night to lamplight (sRGB of theme tokens)
RAMP = [  # (score, rgb)
    (-3.0, (0x07, 0x10, 0x24)),
    (0.0, (0x12, 0x24, 0x48)),   # about --frame-bg-2
    (1.5, (0x1A, 0x67, 0xC2)),   # --cherenkov (light)
    (3.0, (0x73, 0xDB, 0xB9)),   # --frame-accent, aurora
    (4.5, (0xF5, 0xE6, 0xC8)),   # lamplight
]
W, H = 1600, 800


def load():
    if CACHE.exists():
        z = np.load(CACHE)
        return z["ra"], z["dec"]
    cols = [np.loadtxt(f, comments="#")[:, [6, 7]] for f in sorted(EVENTS.glob("*_exp.csv"))]
    a = np.vstack(cols)
    np.savez(CACHE, ra=a[:, 0], dec=a[:, 1])
    return a[:, 0], a[:, 1]


def score_map(ra, dec):
    """Count in every patch on the grid, and its score against its declination band."""
    hist, _, _ = np.histogram2d(dec, ra, bins=[np.append(DECS - S / 2, DEC_MAX), np.linspace(0, 360, NRA + 1)])
    k = int(round(HALF / S))
    c = np.cumsum(np.vstack([np.zeros((1, NRA)), hist]), 0)
    rows = np.array([c[min(len(DECS), i + k + 1)] - c[max(0, i - k)] for i in range(len(DECS))])
    counts = np.zeros_like(rows)
    for i, d in enumerate(DECS):
        w = int(round(HALF / np.cos(np.radians(d)) / S))
        r = rows[i]
        ext = np.concatenate([r[-w:], r, r[:w]])
        cs = np.concatenate([[0], np.cumsum(ext)])
        counts[i] = cs[2 * w + 1:] - cs[:-2 * w - 1]
    mean = counts.mean(1, keepdims=True)
    return counts, (counts - mean) / np.sqrt(np.maximum(mean, 1e-9))


def cell(ra, dec):
    return int((dec + DEC_MAX) // S), int((ra % 360) // S) % NRA


def patch_count(ra, dec, place):
    d0, r0 = place["dec"], place["ra"]
    dr = HALF / np.cos(np.radians(d0))
    dd = np.abs(((ra - r0 + 180) % 360) - 180)
    return int(((np.abs(dec - d0) <= HALF) & (dd <= dr)).sum())


def inverse_hammer():
    """(ra, dec, inside) for every pixel of the W x H image, RA increasing to the left."""
    yy, xx = np.mgrid[0:H, 0:W] + 0.5
    X = (xx - W / 2) / (W / 2) * 2 * np.sqrt(2)
    Y = (H / 2 - yy) / (H / 2) * np.sqrt(2)
    inside = (X / (2 * np.sqrt(2))) ** 2 + (Y / np.sqrt(2)) ** 2 <= 1
    z = np.sqrt(np.clip(1 - (X / 4) ** 2 - (Y / 2) ** 2, 0, 1))
    lon = 2 * np.arctan2(z * X, 2 * (2 * z ** 2 - 1))
    lat = np.arcsin(np.clip(z * Y, -1, 1))
    return (180 - np.degrees(lon)) % 360, np.degrees(lat), inside


def hammer_xy(ra, dec, width):
    lam = np.radians(180.0 - ra)
    phi = np.radians(dec)
    d = np.sqrt(1 + np.cos(phi) * np.cos(lam / 2))
    x = 2 * np.sqrt(2) * np.cos(phi) * np.sin(lam / 2) / d
    y = np.sqrt(2) * np.sin(phi) / d
    return width / 2 + x / (2 * np.sqrt(2)) * width / 2, width / 4 - y / np.sqrt(2) * width / 4


def colour(score):
    s = np.clip(score, RAMP[0][0], RAMP[-1][0])
    out = np.zeros(s.shape + (3,))
    for (a, ca), (b, cb) in zip(RAMP[:-1], RAMP[1:]):
        m = (s >= a) & (s <= b)
        t = ((s[m] - a) / (b - a))[:, None]
        out[m] = np.array(ca) * (1 - t) + np.array(cb) * t
    return out / 255


def draw(score, name, px):
    ra, dec, inside = px
    i = np.clip(((dec + DEC_MAX) // S).astype(int), 0, len(DECS) - 1)
    j = ((ra // S).astype(int)) % NRA
    rgb = colour(score[i, j])
    caps = np.abs(dec) > DEC_MAX
    rgb[caps] = np.array((0x0B, 0x16, 0x2E)) / 255          # the left-out caps: plain night
    yy, xx = np.mgrid[0:H, 0:W] + 0.5
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    rim = np.exp(-((r - 1) / 0.003) ** 2)
    alpha = np.clip(inside.astype(float) + rim, 0, 1)
    rgb = np.where((rim > 0.5)[..., None] & ~inside[..., None], np.array((0x80, 0xC7, 0xF8)) / 255, rgb)
    img = Image.fromarray((np.dstack([rgb, alpha]) * 255 + 0.5).astype(np.uint8), "RGBA")
    ART.mkdir(parents=True, exist_ok=True)
    for width in (1600, 800):
        png = ART / f"score-{name}-{width}.png"
        img.resize((width, width // 2), Image.LANCZOS).save(png)
        subprocess.run(["cwebp", "-quiet", "-q", "80", "-alpha_q", "90", str(png), "-o",
                        str(png.with_suffix(".webp"))], check=True)
        png.unlink()


def strip_svg(values, real, ident, title, desc, lo, hi, step, ticks, real_label, extra=None, tick=lambda t: f"{t:g}"):
    """A dot strip: one dot per shuffled sky, stacked by value; the real sky as a line."""
    width, font, r = 640, 22, 3.4
    left, right = 24, width - 24
    X = lambda v: left + (v - lo) / (hi - lo) * (right - left)
    bins = np.round((np.asarray(values) - lo) / step).astype(int)
    stack = {}
    dots = []
    for b in sorted(bins):
        n = stack.get(b, 0)
        stack[b] = n + 1
        dots.append((X(lo + b * step), n))
    tallest = max(stack.values())
    gap = min(2 * r + 1.2, 150 / tallest)
    base = 40 + tallest * gap + 8
    height = base + font * 2 + 30
    p = [f'<svg class="strip__svg" viewBox="0 0 {width} {height:.0f}" role="img" aria-labelledby="{ident}-t {ident}-d" focusable="false">',
         f'<title id="{ident}-t">{title}</title><desc id="{ident}-d">{desc}</desc>',
         f'<path class="strip__axis" d="M{left} {base:.1f}H{right}"/>']
    for t in ticks:
        p.append(f'<path class="strip__tick" d="M{X(t):.1f} {base:.1f}v8"/>')
        p.append(f'<text class="strip__label" x="{X(t):.1f}" y="{base + 8 + font:.1f}" font-size="{font}" text-anchor="middle">{tick(t)}</text>')
    for x, n in dots:
        p.append(f'<circle class="strip__dot" cx="{x:.1f}" cy="{base - r - 2 - n * gap:.1f}" r="{r}"/>')
    if extra:
        v, label = extra
        p.append(f'<path class="strip__other" d="M{X(v):.1f} 24V{base:.1f}"/>')
        p.append(f'<text class="strip__note" x="{X(v) + 6:.1f}" y="{24 + font * 0.8:.1f}" font-size="{font}">{label}</text>')
    xr = X(real)
    anchor = "end" if xr > width * 0.6 else "start"
    dx = -8 if anchor == "end" else 8
    p.append(f'<path class="strip__real" d="M{xr:.1f} 8V{base:.1f}"/>')
    p.append(f'<text class="strip__note strip__note--real" x="{xr + dx:.1f}" y="{8 + font * 0.8:.1f}" font-size="{font}" text-anchor="{anchor}">{real_label}</text>')
    p.append("</svg>")
    return "\n".join(p)


def fmt(n):
    return f"{n:,}"


def fmt_es(n):
    """Spanish style: a period between thousands (1.643.355)."""
    return f"{n:,}".replace(",", ".")


def dec_es(x, d=1):
    """Spanish style: a decimal comma (4,8)."""
    return f"{x:.{d}f}".replace(".", ",")


def main():
    rng = np.random.default_rng(SEED)
    ra, dec = load()
    n = len(ra)
    keep = np.abs(dec) <= DEC_MAX
    px = inverse_hammer()

    # 1. The real sky, and the quiz's shuffled skies, drawn the same way
    counts, real_score = score_map(ra, dec)
    i, j = np.unravel_index(np.argmax(real_score), real_score.shape)
    hot = {"ra": round((j + 0.5) * S, 2), "dec": round(float(DECS[i]), 2),
           "score": round(float(real_score[i, j]), 2), "count": int(counts[i, j])}
    draw(real_score, "real", px)
    quiz_max = []
    for q in range(QUIZ_SEEDS):
        _, sc = score_map(rng.uniform(0, 360, n), dec)
        quiz_max.append(round(float(sc.max()), 2))
        draw(sc, f"shuffled-{q + 1}", px)

    # 2. Named places: the real count against N_NAMED shuffled skies (only events in the band matter)
    named = []
    for pl in PLACES:
        band = np.abs(dec - pl["dec"]) <= HALF
        real_n = patch_count(ra[band], dec[band], pl)
        sh = np.array([patch_count(rng.uniform(0, 360, band.sum()), dec[band], pl) for _ in range(N_NAMED)])
        ci, cj = cell(pl["ra"], pl["dec"])
        named.append({**pl, "real": real_n, "shuffled": sh.tolist(), "mean": round(float(sh.mean()), 1),
                      "sd": round(float(sh.std()), 1), "min": int(sh.min()), "max": int(sh.max()),
                      "at_or_above": int((sh >= real_n).sum()), "score": round(float(real_score[ci, cj]), 2)})
        print(pl["name"], real_n, sh.mean(), (sh >= real_n).sum())

    # 3. Anywhere: the real sky's brightest patch against each shuffled sky's brightest patch
    any_max = []
    for k in range(N_ANY):
        any_max.append(round(float(score_map(rng.uniform(0, 360, n), dec)[1].max()), 2))
        if k % 20 == 19:
            print("shuffles", k + 1)
    any_max = np.array(any_max)
    patches = int(round(41253 * np.sin(np.radians(DEC_MAX)) / (2 * HALF) ** 2, -3))

    stats = {
        "events": n, "events_in_map": int(keep.sum()), "seed": SEED,
        "patch_deg": 2 * HALF, "patches_about": patches,
        "hot": hot, "quiz_shuffled_max": quiz_max, "real_slot": "ABCD"[REAL_SLOT],
        "named": named,
        "anywhere": {"real": hot["score"], "shuffled": any_max.tolist(), "min": float(any_max.min()),
                     "max": float(any_max.max()), "median": round(float(np.median(any_max)), 2),
                     "at_or_above_real": int((any_max >= hot["score"]).sum()),
                     "at_or_above_ngc": int((any_max >= named[0]["score"]).sum()), "n": N_ANY},
        "source": "IceCube Collaboration, IceTracks-DR2 (doi:10.7910/DVN/MMIIZA), CC0 1.0",
    }
    (SITE / "data").mkdir(parents=True, exist_ok=True)
    (SITE / "data" / "idea-a.json").write_text(json.dumps(stats, indent=1))
    write_blocks(stats)
    print(json.dumps({k: v for k, v in stats.items() if k not in ("named", "anywhere")}, indent=1))
    print({k: v for k, v in stats["anywhere"].items() if k != "shuffled"})


def write_blocks(st):
    slots = []
    order = iter(range(1, QUIZ_SEEDS + 1))
    for k in range(QUIZ_SEEDS + 1):
        slots.append("real" if k == REAL_SLOT else f"shuffled-{next(order)}")
    alt = ("A map of the whole sky in IceTracks-DR2's events. Each patch is coloured by how many "
           "events it has, against the average for its band of sky: darker has fewer, brighter has more.")
    cards = []
    for k, name in enumerate(slots):
        L = "ABCD"[k]
        cards.append(f'''      <figure class="quiz__sky">
        <picture><source media="(min-width: 60em)" srcset="art/score-{name}-1600.webp"><img src="art/score-{name}-800.webp" width="800" height="400" alt="Sky {L}. {alt}"></picture>
        <figcaption>Sky {L}</figcaption>
      </figure>''')
    radios = "\n".join(
        f'        <label class="choice"><input type="radio" name="quiz" value="{L}"> Sky {L} is real</label>' for L in "ABCD")
    real = st["real_slot"]
    others = ", ".join(L for L in "ABCD" if L != real)
    quiz = f'''<!-- quiz:start (generated by scripts/make_idea_a.py; edit the script, not this block) -->
    <div class="quiz__grid">
{chr(10).join(cards)}
    </div>
    <fieldset class="quiz__pick">
      <legend>Which sky is the real one?</legend>
{radios}
    </fieldset>
    <details class="reveal">
      <summary>Show the answer</summary>
      <div class="reveal__body">
        <p><strong>Sky {real} is the real sky.</strong> Skies {others} are the same {fmt(st["events"])} events, each moved to a new place around the sky at random.</p>
        <p>If you guessed right, it was luck: one chance in four. Nobody can tell by eye. Every sky has bright patches, and on Skies {others} every one of them is chance.</p>
      </div>
    </details>
<!-- quiz:end -->'''

    ngc, txs = st["named"]
    an = st["anywhere"]
    hot = st["hot"]

    def named_block(pl):
        lo = 10 * np.floor(min(pl["min"], pl["real"]) / 10) - 10
        hi = 10 * np.ceil(max(pl["max"], pl["real"]) / 10) + 10
        span = hi - lo
        tstep = 20 if span <= 160 else 40
        ticks = list(np.arange(np.ceil(lo / tstep) * tstep, hi + 1, tstep))
        title = f"{pl['name']}: the real count against {fmt(N_NAMED)} shuffled skies"
        desc = (f"Each dot is one shuffled sky's count in the patch around {pl['name']}. They run from "
                f"{pl['min']} to {pl['max']}, about {pl['mean']:.0f} on average. The real sky has {pl['real']}. "
                f"{pl['at_or_above']} of {fmt(N_NAMED)} shuffled skies reach it.")
        svg = strip_svg(pl["shuffled"], pl["real"], f"s-{pl['key']}", title, desc, lo, hi, 1, ticks,
                        f"Real sky: {pl['real']}")
        if pl["at_or_above"] == 0:
            verdict = (f"<strong>None of the {fmt(N_NAMED)} shuffled skies reached the real count.</strong> "
                       f"Chance alone made a count this high here less than 1 time in {fmt(N_NAMED)}.")
        else:
            verdict = (f"<strong>{pl['at_or_above']} of the {fmt(N_NAMED)} shuffled skies reached the real count,</strong> "
                       f"about 1 in {max(1, round(N_NAMED / pl['at_or_above']))}. Chance makes a count like this here quite often.")
        return f'''      <div class="look__result" id="look-{pl['key']}">
        <h3>{pl['name']}</h3>
        <p class="look__what">{pl['name']} is {pl['what']}.</p>
        <figure class="strip">
{svg}
          <figcaption>Each dot is one shuffled sky: how many events it put in the patch around {pl['name']}. The line is the real sky.</figcaption>
        </figure>
        <dl class="tally">
          <div><dt>Real sky</dt><dd class="num">{pl['real']} events</dd></div>
          <div><dt>Shuffled skies, average</dt><dd class="num">{pl['mean']:.0f} events</dd></div>
          <div><dt>Shuffled skies, lowest to highest</dt><dd class="num">{pl['min']} to {pl['max']}</dd></div>
          <div><dt>Shuffled skies at or above the real count</dt><dd class="num">{pl['at_or_above']} of {fmt(N_NAMED)}</dd></div>
        </dl>
        <p>{verdict}</p>
      </div>'''

    lo, hi = 3.0, 6.0
    any_title = f"The brightest patch on the real sky against the brightest patch on {an['n']} shuffled skies"
    any_desc = (f"Each dot is one shuffled sky's brightest patch, with scores from {an['min']:.1f} to {an['max']:.1f}. "
                f"The real sky's brightest patch scores {an['real']:.1f}, in the middle of the pile: "
                f"{an['at_or_above_real']} of {an['n']} shuffled skies have a brighter one. "
                f"NGC 1068's patch scores {ngc['score']:.1f}, and every shuffled sky has a patch brighter than that.")
    any_svg = strip_svg(an["shuffled"], an["real"], "s-any", any_title, any_desc, lo, hi, 0.05,
                        [3, 3.5, 4, 4.5, 5, 5.5, 6], f"Real sky: {an['real']:.1f}",
                        extra=(ngc["score"], f"NGC 1068: {ngc['score']:.1f}"))
    share = an["at_or_above_real"] / an["n"]
    if share >= 0.2:
        any_verdict = (f"<strong>The real sky's brightest patch is ordinary.</strong> {an['at_or_above_real']} of the "
                       f"{an['n']} shuffled skies have one at least as bright, though nothing is out there on them.")
    else:
        any_verdict = (f"<strong>The real sky's brightest patch is brighter than most shuffled skies manage.</strong> "
                       f"Only {an['at_or_above_real']} of {an['n']} reach it. Even so, no source is known there.")
    if an["at_or_above_ngc"] == an["n"]:
        any_verdict += (" And every shuffled sky has a patch brighter than NGC 1068's. "
                        "Searching everywhere, you'd never have picked NGC 1068 out.")
    else:
        any_verdict += (f" {an['at_or_above_ngc']} of {an['n']} shuffled skies have a patch brighter than NGC 1068's.")
    hx, hy = hammer_xy(np.array([hot["ra"], ngc["ra"], txs["ra"]]), np.array([hot["dec"], ngc["dec"], txs["dec"]]), 800)
    marks = [("hot", "3", hx[0], hy[0]), ("ngc", "1", hx[1], hy[1]), ("txs", "2", hx[2], hy[2])]
    mark_svg = "\n".join(
        f'<g class="mark mark--{k}"><circle cx="{x:.1f}" cy="{y:.1f}" r="13"/>'
        f'<text x="{x:.1f}" y="{y - 26:.1f}" font-size="40" text-anchor="middle">{t}</text></g>' for k, t, x, y in marks)
    look = f'''<!-- look:start (generated by scripts/make_idea_a.py; edit the script, not this block) -->
    <figure class="marked">
      <svg class="marked__svg" viewBox="0 0 800 400" role="img" aria-labelledby="m-t m-d" focusable="false">
        <title id="m-t">The real sky, with three places marked</title>
        <desc id="m-d">The same map as Sky {st['real_slot']}. Mark 1 is NGC 1068, just below the middle line, left of center. Mark 2 is TXS 0506+056, a little above the middle line and further left. Mark 3 is the real sky's brightest patch, high in the northern sky, where no source is known.</desc>
        <image href="art/score-real-800.webp" width="800" height="400"/>
{mark_svg}
      </svg>
      <figcaption>The real sky (Sky {st['real_slot']}). <span class="key">1</span> NGC 1068. <span class="key">2</span> TXS 0506+056. <span class="key">3</span> The brightest patch on the whole map, at Dec +{hot['dec']:.0f}°, where no source is known.</figcaption>
    </figure>

    <fieldset class="look__pick" data-announce="look-">
      <legend>Choose where to look, before you see the numbers</legend>
      <label class="choice"><input type="radio" name="look" value="ngc1068"> 1 · NGC 1068, named in advance</label>
      <label class="choice"><input type="radio" name="look" value="txs0506"> 2 · TXS 0506+056, named in advance</label>
      <label class="choice"><input type="radio" name="look" value="any"> 3 · Anywhere: show me the brightest patch</label>
    </fieldset>
    <p class="look__hint">Your result appears below. You can try all three.</p>

    <div class="look__results">
{named_block(ngc)}
{named_block(txs)}
      <div class="look__result" id="look-any">
        <h3>Anywhere on the Sky</h3>
        <p class="look__what">Searching everywhere means checking about {fmt(st['patches_about'])} patches and keeping the brightest. Its score says how far above its band's average it is, in steps of the usual chance wobble.</p>
        <figure class="strip">
{any_svg}
          <figcaption>Each dot is one shuffled sky's brightest patch. The solid line is the real sky's brightest patch; the dashed line is NGC 1068's patch.</figcaption>
        </figure>
        <dl class="tally">
          <div><dt>Real sky's brightest patch</dt><dd class="num">score {an['real']:.1f}</dd></div>
          <div><dt>Shuffled skies' brightest patches</dt><dd class="num">{an['min']:.1f} to {an['max']:.1f}</dd></div>
          <div><dt>Shuffled skies with a brighter patch than the real sky's</dt><dd class="num">{an['at_or_above_real']} of {an['n']}</dd></div>
          <div><dt>Shuffled skies with a brighter patch than NGC 1068's ({ngc['score']:.1f})</dt><dd class="num">{an['at_or_above_ngc']} of {an['n']}</dd></div>
        </dl>
        <p>{any_verdict}</p>
      </div>
    </div>
<!-- look:end -->'''
    page = PAGE.read_text()
    for name, block in (("quiz", quiz), ("look", look)):
        page, k = re.subn(rf"<!-- {name}:start.*?<!-- {name}:end -->", lambda _: block, page, flags=re.S)
        if k != 1:
            raise SystemExit(f"{name} markers not found exactly once in {PAGE.name}")
    PAGE.write_text(page)
    write_blocks_es(st)


def write_blocks_es(st):
    """The same two blocks in Spanish, for es/site/real-or-shuffled.html. Keep this in step with
    write_blocks above: same structure and numbers, Spanish words and number style, and picture
    paths that reach back up to site/art/."""
    art = "../../site/art"
    slots = []
    order = iter(range(1, QUIZ_SEEDS + 1))
    for k in range(QUIZ_SEEDS + 1):
        slots.append("real" if k == REAL_SLOT else f"shuffled-{next(order)}")
    alt = ("Un mapa de todo el cielo con los eventos de IceTracks-DR2. Cada zona tiene un color según cuántos "
           "eventos tiene, frente al promedio de su franja de cielo: más oscuro tiene menos, más brillante tiene más.")
    cards = []
    for k, name in enumerate(slots):
        L = "ABCD"[k]
        cards.append(f'''      <figure class="quiz__sky">
        <picture><source media="(min-width: 60em)" srcset="{art}/score-{name}-1600.webp"><img src="{art}/score-{name}-800.webp" width="800" height="400" alt="Cielo {L}. {alt}"></picture>
        <figcaption>Cielo {L}</figcaption>
      </figure>''')
    radios = "\n".join(
        f'        <label class="choice"><input type="radio" name="quiz" value="{L}"> El cielo {L} es el real</label>' for L in "ABCD")
    real = st["real_slot"]
    rest = [L for L in "ABCD" if L != real]
    others = ", ".join(rest[:-1]) + " y " + rest[-1]
    quiz = f'''<!-- quiz:start (generated by scripts/make_idea_a.py; edit the script, not this block) -->
    <div class="quiz__grid">
{chr(10).join(cards)}
    </div>
    <fieldset class="quiz__pick">
      <legend>¿Cuál es el cielo real?</legend>
{radios}
    </fieldset>
    <details class="reveal">
      <summary>Mostrar la respuesta</summary>
      <div class="reveal__body">
        <p><strong>El cielo {real} es el cielo real.</strong> Los cielos {others} son los mismos {fmt_es(st["events"])} eventos, cada uno movido al azar a un lugar nuevo alrededor del cielo.</p>
        <p>Si acertaste, fue suerte: una probabilidad entre cuatro. Nadie puede distinguirlos a simple vista. Todo cielo tiene zonas brillantes, y en los cielos {others} cada una de ellas es puro azar.</p>
      </div>
    </details>
<!-- quiz:end -->'''

    ngc, txs = st["named"]
    an = st["anywhere"]
    hot = st["hot"]
    what_es = {pl["key"]: pl["what_es"] for pl in PLACES}
    N = fmt_es(N_NAMED)

    def named_block(pl):
        lo = 10 * np.floor(min(pl["min"], pl["real"]) / 10) - 10
        hi = 10 * np.ceil(max(pl["max"], pl["real"]) / 10) + 10
        span = hi - lo
        tstep = 20 if span <= 160 else 40
        ticks = list(np.arange(np.ceil(lo / tstep) * tstep, hi + 1, tstep))
        title = f"{pl['name']}: el conteo real frente a {N} cielos barajados"
        desc = (f"Cada punto es el conteo de un cielo barajado en la zona alrededor de {pl['name']}. Van de "
                f"{pl['min']} a {pl['max']}, unos {pl['mean']:.0f} en promedio. El cielo real tiene {pl['real']}. "
                f"{pl['at_or_above']} de {N} cielos barajados lo alcanzan.")
        svg = strip_svg(pl["shuffled"], pl["real"], f"s-{pl['key']}", title, desc, lo, hi, 1, ticks,
                        f"Cielo real: {pl['real']}")
        if pl["at_or_above"] == 0:
            verdict = (f"<strong>Ninguno de los {N} cielos barajados alcanzó el conteo real.</strong> "
                       f"El azar por sí solo produjo aquí un conteo así de alto menos de 1 vez en {N}.")
        else:
            verdict = (f"<strong>{pl['at_or_above']} de los {N} cielos barajados alcanzaron el conteo real,</strong> "
                       f"más o menos 1 de cada {max(1, round(N_NAMED / pl['at_or_above']))}. Aquí, el azar produce un conteo así con bastante frecuencia.")
        return f'''      <div class="look__result" id="look-{pl['key']}">
        <h3>{pl['name']}</h3>
        <p class="look__what">{pl['name']} es {what_es[pl['key']]}.</p>
        <figure class="strip">
{svg}
          <figcaption>Cada punto es un cielo barajado: cuántos eventos puso en la zona alrededor de {pl['name']}. La línea es el cielo real.</figcaption>
        </figure>
        <dl class="tally">
          <div><dt>Cielo real</dt><dd class="num">{pl['real']} eventos</dd></div>
          <div><dt>Cielos barajados, promedio</dt><dd class="num">{pl['mean']:.0f} eventos</dd></div>
          <div><dt>Cielos barajados, del más bajo al más alto</dt><dd class="num">de {pl['min']} a {pl['max']}</dd></div>
          <div><dt>Cielos barajados que igualan o superan el conteo real</dt><dd class="num">{pl['at_or_above']} de {N}</dd></div>
        </dl>
        <p>{verdict}</p>
      </div>'''

    lo, hi = 3.0, 6.0
    any_title = f"La zona más brillante del cielo real frente a la zona más brillante de {an['n']} cielos barajados"
    any_desc = (f"Cada punto es la zona más brillante de un cielo barajado, con puntuaciones de {dec_es(an['min'])} a {dec_es(an['max'])}. "
                f"La zona más brillante del cielo real puntúa {dec_es(an['real'])}, en medio del montón: "
                f"{an['at_or_above_real']} de {an['n']} cielos barajados tienen una más brillante. "
                f"La zona de NGC 1068 puntúa {dec_es(ngc['score'])}, y todos los cielos barajados tienen una zona más brillante que esa.")
    any_svg = strip_svg(an["shuffled"], an["real"], "s-any", any_title, any_desc, lo, hi, 0.05,
                        [3, 3.5, 4, 4.5, 5, 5.5, 6], f"Cielo real: {dec_es(an['real'])}",
                        extra=(ngc["score"], f"NGC 1068: {dec_es(ngc['score'])}"),
                        tick=lambda t: f"{t:g}".replace(".", ","))
    share = an["at_or_above_real"] / an["n"]
    if share >= 0.2:
        any_verdict = (f"<strong>La zona más brillante del cielo real no tiene nada de especial.</strong> {an['at_or_above_real']} de los "
                       f"{an['n']} cielos barajados tienen una al menos igual de brillante, aunque en ellos no hay nada allá afuera.")
    else:
        any_verdict = (f"<strong>La zona más brillante del cielo real supera lo que logra la mayoría de los cielos barajados.</strong> "
                       f"Solo {an['at_or_above_real']} de {an['n']} la alcanzan. Aun así, no se conoce ninguna fuente allí.")
    if an["at_or_above_ngc"] == an["n"]:
        any_verdict += (" Y todos los cielos barajados tienen una zona más brillante que la de NGC 1068. "
                        "Buscando en todas partes, nunca habrías elegido NGC 1068.")
    else:
        any_verdict += (f" {an['at_or_above_ngc']} de {an['n']} cielos barajados tienen una zona más brillante que la de NGC 1068.")
    hx, hy = hammer_xy(np.array([hot["ra"], ngc["ra"], txs["ra"]]), np.array([hot["dec"], ngc["dec"], txs["dec"]]), 800)
    marks = [("hot", "3", hx[0], hy[0]), ("ngc", "1", hx[1], hy[1]), ("txs", "2", hx[2], hy[2])]
    mark_svg = "\n".join(
        f'<g class="mark mark--{k}"><circle cx="{x:.1f}" cy="{y:.1f}" r="13"/>'
        f'<text x="{x:.1f}" y="{y - 26:.1f}" font-size="40" text-anchor="middle">{t}</text></g>' for k, t, x, y in marks)
    look = f'''<!-- look:start (generated by scripts/make_idea_a.py; edit the script, not this block) -->
    <figure class="marked">
      <svg class="marked__svg" viewBox="0 0 800 400" role="img" aria-labelledby="m-t m-d" focusable="false">
        <title id="m-t">El cielo real, con tres lugares marcados</title>
        <desc id="m-d">El mismo mapa que el cielo {st['real_slot']}. La marca 1 es NGC 1068, justo debajo de la línea del medio, a la izquierda del centro. La marca 2 es TXS 0506+056, un poco por encima de la línea del medio y más a la izquierda. La marca 3 es la zona más brillante del cielo real, en lo alto del cielo del norte, donde no se conoce ninguna fuente.</desc>
        <image href="{art}/score-real-800.webp" width="800" height="400"/>
{mark_svg}
      </svg>
      <figcaption>El cielo real (cielo {st['real_slot']}). <span class="key">1</span> NGC 1068. <span class="key">2</span> TXS 0506+056. <span class="key">3</span> La zona más brillante de todo el mapa, a declinación +{hot['dec']:.0f}°, donde no se conoce ninguna fuente.</figcaption>
    </figure>

    <fieldset class="look__pick" data-announce="look-">
      <legend>Elige dónde mirar, antes de ver los números</legend>
      <label class="choice"><input type="radio" name="look" value="ngc1068"> 1 · NGC 1068, nombrada de antemano</label>
      <label class="choice"><input type="radio" name="look" value="txs0506"> 2 · TXS 0506+056, nombrada de antemano</label>
      <label class="choice"><input type="radio" name="look" value="any"> 3 · En cualquier parte: muéstrame la zona más brillante</label>
    </fieldset>
    <p class="look__hint">Tu resultado aparece abajo. Puedes probar las tres.</p>

    <div class="look__results">
{named_block(ngc)}
{named_block(txs)}
      <div class="look__result" id="look-any">
        <h3>En cualquier parte del cielo</h3>
        <p class="look__what">Buscar en todas partes significa revisar unas {fmt_es(st['patches_about'])} zonas y quedarse con la más brillante. Su puntuación dice cuánto supera el promedio de su franja, medido en pasos del vaivén habitual del azar.</p>
        <figure class="strip">
{any_svg}
          <figcaption>Cada punto es la zona más brillante de un cielo barajado. La línea continua es la zona más brillante del cielo real; la línea discontinua es la zona de NGC 1068.</figcaption>
        </figure>
        <dl class="tally">
          <div><dt>Zona más brillante del cielo real</dt><dd class="num">puntuación {dec_es(an['real'])}</dd></div>
          <div><dt>Zonas más brillantes de los cielos barajados</dt><dd class="num">de {dec_es(an['min'])} a {dec_es(an['max'])}</dd></div>
          <div><dt>Cielos barajados con una zona más brillante que la del cielo real</dt><dd class="num">{an['at_or_above_real']} de {an['n']}</dd></div>
          <div><dt>Cielos barajados con una zona más brillante que la de NGC 1068 ({dec_es(ngc['score'])})</dt><dd class="num">{an['at_or_above_ngc']} de {an['n']}</dd></div>
        </dl>
        <p>{any_verdict}</p>
      </div>
    </div>
<!-- look:end -->'''
    page = PAGE_ES.read_text()
    for name, block in (("quiz", quiz), ("look", look)):
        page, k = re.subn(rf"<!-- {name}:start.*?<!-- {name}:end -->", lambda _: block, page, flags=re.S)
        if k != 1:
            raise SystemExit(f"{name} markers not found exactly once in {PAGE_ES.name}")
    PAGE_ES.write_text(page)


if __name__ == "__main__":
    main()
