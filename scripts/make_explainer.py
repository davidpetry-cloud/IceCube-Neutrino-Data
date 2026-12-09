"""Catching a Ghost Under the Ice: figures and numbers for site/ghost-under-the-ice.html.

Writes:
  site/art/explainer-pass.svg    a person, and neutrinos passing straight through (moving, with a still twin)
  site/art/explainer-floor.svg   the detector from above: 78 strings and 8 DeepCore strings (drawn evenly)
  site/art/explainer-shapes.svg  track, cascade, double cascade, lit in time order (moving, with a still twin)
  site/art/explainer-mystery.svg one more event to name (still)
  site/art/explainer-sky.svg     164 real events, each as its 50% region on the sky (moving, with a still twin)
  site/data/explainer.json       the numbers the page quotes
and fills the page's generated blocks: depth (inline SVG with words), strip, events table, numbers,
in site/ghost-under-the-ice.html and, in Spanish, in es/site/ghost-under-the-ice.html.

Data: IceCube HESE 12-year release, doi:10.7910/DVN/PZNO2T (CC0 1.0), data/raw/HESE-12/data.tab,
which git ignores. Each event carries an FB8 direction map, columns f0..f7 = theta, phi, psi,
kappa, beta, eta, alpha, rho, with log density kappa*nu.x + beta*((g2.x)^2 - eta*(g3.x)^2): the
order and formula are those of the FB8 package's own code (github.com/tianluyuan/sphere, MIT);
the release paper names FB8 (arXiv:2307.13878). For each event the script integrates the map on
the sphere and reports the radius of a circle with the same area as the 50% and 90%
highest-density regions, zooming in until the grid is fine enough.

The physics drawings (pass, shapes, mystery) are pictures, not data; docs/explainer-design.md
says what each shows and where it isn't to scale.
Run: .venv/bin/python -I scripts/make_explainer.py
"""
import csv
import datetime
import json
import math
import pathlib
import re
import statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "art"
PAGE = ROOT / "site" / "ghost-under-the-ice.html"
PAGE_ES = ROOT / "es" / "site" / "ghost-under-the-ice.html"
DATA = ROOT / "data" / "raw" / "HESE-12" / "data.tab"
JSON_OUT = ROOT / "site" / "data" / "explainer.json"

# frame colours (sRGB of theme/tokens.css frame tokens), as in make_journey.py
BG = "#0B1630"
INK = "#E9EEF7"
SOFT = "#B9C5D6"
BLUE = "#499FE3"
AMBER = "#E0A24E"
LAMP = "#F5E6C8"
AURORA = "#73DBB9"
LINE = "#3E4E63"
N_ICE = 1.319                       # phase index of ice at 400 nm (as in make_journey.py)


def write_svg(name, title, desc, body, w, h, style="", motion=True):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">',
           f'<title id="t">{title}</title>', f'<desc id="d">{desc}</desc>',
           '<defs><filter id="soft" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="4"/></filter></defs>',
           f"<style>{style}</style>" if style else "",
           f'<rect width="{w}" height="{h}" fill="{BG}"/>', *body, "</svg>"]
    text = "\n".join(x for x in out if x)
    (OUT / f"explainer-{name}.svg").write_text(text)
    if motion:
        # the still version, for the Pause button: the reduced-motion rules always on
        still = text.replace("@media (prefers-reduced-motion: reduce){", "@media all{")
        assert still != text, f"{name}: no reduced-motion rules to make a still version from"
        (OUT / f"explainer-{name}-still.svg").write_text(still)
    print("wrote", f"site/art/explainer-{name}.svg" + (" and its still version" if motion else ""))


def pc(t, T):
    return f"{100 * min(max(t, 0), T) / T:.2f}%"


# ---------------------------------------------------------------- step 1: passing through

def passing():
    W, H, T = 1200, 460, 8.0
    css = [f".nu{{fill:none;stroke:{INK};stroke-width:5;stroke-dasharray:18 14;stroke-linecap:round}}",
           "@keyframes flow{to{stroke-dashoffset:-64}}", ".flow{animation:flow 1.1s linear infinite}"]
    body = []
    cx, cy = 600, 250
    # a person: head and shoulders, drawn as an outline in lamplight
    person = (f"M{cx - 150} 450C{cx - 150} 330 {cx - 110} 300 {cx - 60} 290"
              f"C{cx - 95} 260 {cx - 100} 200 {cx - 92} 170C{cx - 80} 100 {cx + 80} 100 {cx + 92} 170"
              f"C{cx + 100} 200 {cx + 95} 260 {cx + 60} 290C{cx + 110} 300 {cx + 150} 330 {cx + 150} 450Z")
    body.append(f'<path d="{person}" fill="{LAMP}" fill-opacity=".10" stroke="{LAMP}" stroke-width="4" stroke-linejoin="round"/>')
    # neutrinos: straight dashed lines through the frame, at a few gentle angles
    for i, y in enumerate(range(40, 440, 36)):
        tilt = (i % 5 - 2) * 18
        body.append(f'<path class="nu flow" d="M-20 {y - tilt}L1220 {y + tilt}" opacity=".85"/>')
    # once a loop, one neutrino stops in the body: a small flash
    fx, fy = cx + 20, 360
    body.append(f'<circle class="hit" cx="{fx}" cy="{fy}" r="14" fill="{AURORA}" filter="url(#soft)"/>')
    body.append(f'<circle class="hit" cx="{fx}" cy="{fy}" r="6" fill="{AURORA}"/>')
    css.append(f".hit{{opacity:0;transform-box:fill-box;transform-origin:center}}"
               f"@keyframes hit{{0%,{pc(5.0, T)}{{opacity:0;transform:scale(.4)}}{pc(5.2, T)}{{opacity:1;transform:scale(1.4)}}"
               f"{pc(6.6, T)}{{opacity:1;transform:scale(1)}}{pc(7.4, T)},100%{{opacity:0}}}}"
               f".hit{{animation:hit {T}s linear infinite}}")
    css.append("@media (prefers-reduced-motion: reduce){.flow,.hit{animation:none}.hit{opacity:1}}")
    desc = ("The outline of a person's head and shoulders. Neutrinos, drawn as dashed lines, run straight "
            "across the picture and through the person without stopping. One small green flash in the chest "
            "marks the rare neutrino that does stop.")
    write_svg("pass", "Neutrinos passing through a person", desc, body, W, H, "".join(css))


# ---------------------------------------------------------------- step 2: depth, to scale (inline)

def depth_block(lang="en"):
    """Inline SVG, to scale (0.28 px per metre), narrow so its depth numbers stay readable on a
    phone: shown at most 18rem wide, at 320px wide it still draws 20-unit text at about 14.5px.
    Only the numbers are inside; what each depth means is in the HTML list beside it."""
    W, H, top, k = 320, 900, 30, 0.28
    Y = lambda m: top + m * k
    x0, x1 = 140, 312
    title = ('El hielo bajo el Polo Sur, a escala, desde la superficie hasta la roca, a unos 3 km de profundidad. '
             'La lista de al lado dice qué hay a cada profundidad.' if lang == "es" else
             'The ice under the South Pole, to scale, from the surface to rock about 3 km down. '
             'The list beside it says what is at each depth.')
    s = [f'<svg class="depth__svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="depth-t">',
         f'<title id="depth-t">{title}</title>',
         '<defs><pattern id="dust" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<path d="M0 0V12" class="depth__hatch"/></pattern></defs>']
    s.append(f'<rect class="depth__ice" x="{x0}" y="{Y(0)}" width="{x1 - x0}" height="{Y(2950) - Y(0)}"/>')
    s.append(f'<rect class="depth__rock" x="{x0}" y="{Y(2950)}" width="{x1 - x0}" height="{H - Y(2950)}"/>')
    s.append(f'<rect class="depth__dust" x="{x0}" y="{Y(2000)}" width="{x1 - x0}" height="{Y(2100) - Y(2000)}" fill="url(#dust)"/>')
    s.append(f'<path class="depth__surface" d="M{x0} {Y(0)}H{x1}"/>')
    # air bubbles, squeezed smaller with depth, gone by about 1,350 m
    for i in range(40):
        m = 25 + i * 32
        r = 5 * (1 - m / 1350) ** 0.8 + 0.7
        x = x0 + 14 + (i * 47) % (x1 - x0 - 28)
        s.append(f'<circle class="depth__bubble" cx="{x}" cy="{Y(m):.1f}" r="{r:.1f}"/>')
    # a standard string and a DeepCore string, to scale
    deep = [1900 + 10 * i for i in range(10)] + [2100 + 7 * i for i in range(50)]
    assert deep[-1] <= 2450
    for x, sensors in ((205, [1450 + 17 * i for i in range(60)]), (265, deep)):
        s.append(f'<path class="depth__string" d="M{x} {Y(0)}V{Y(2450) + 5}"/>')
        for m in sensors:
            s.append(f'<circle class="depth__dom" cx="{x}" cy="{Y(m):.1f}" r="2.4"/>')
    # the tallest building's height, as a bracket down the ice
    s.append(f'<path class="depth__bracket" d="M{x0 + 16} {Y(0) + 2}h-8V{Y(828)}h8"/>')
    # depth numbers, left
    for m, label, dy in ((0, "0 m", 7), (828, "828", 7), (1350, "1,350", -2), (1450, "1,450", 16),
                         (2000, "2,000", -2), (2100, "2,100", 16), (2450, "2,450", 7), (2950, "~3 km", 7)):
        s.append(f'<path class="depth__tick" d="M{x0 - 10} {Y(m):.1f}H{x0}"/>')
        if lang == "es":
            label = label.replace(",", ".")          # Spanish: a period between thousands
        s.append(f'<text class="depth__num" x="{x0 - 14}" y="{Y(m) + dy:.1f}" text-anchor="end">{label}</text>')
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- step 3: floor plan

def floor():
    W, H = 900, 760
    a = 58                                  # px per 125 m
    cx, cy = 450, 370
    pts = []
    for q in range(-6, 7):
        for r in range(-6, 7):
            x = a * (q + r / 2)
            y = a * (r * math.sqrt(3) / 2)
            pts.append((x, y))
    # keep the 78 nearest a slightly offset middle: a roundish, uneven hexagon like the real one
    ox, oy = a * 0.3, -a * 0.15
    pts.sort(key=lambda p: (p[0] - ox) ** 2 + (p[1] - oy) ** 2)
    std = pts[:78]
    body = [f'<path d="M{cx - 4 * a} {cy + 5.6 * a}h{a}" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>',
            f'<path d="M{cx - 4 * a} {cy + 5.6 * a - 10}v20M{cx - 3 * a} {cy + 5.6 * a - 10}v20" stroke="{SOFT}" stroke-width="3"/>']
    for x, y in std:
        body.append(f'<circle cx="{cx + x:.1f}" cy="{cy + y:.1f}" r="9" fill="{BLUE}"/>')
    # 8 DeepCore strings in the middle, about 72 m apart on average (drawn evenly)
    rr = a * 72 / 125
    deep = [(rr * math.cos(math.radians(30 + 60 * i)), rr * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
    deep += [(rr * 1.7 * math.cos(math.radians(a2)), rr * 1.7 * math.sin(math.radians(a2))) for a2 in (0, 180)]
    for x, y in deep:
        hexa = " ".join(f"{cx + x + 11 * math.cos(math.radians(90 + 60 * j)):.1f},{cy + y + 11 * math.sin(math.radians(90 + 60 * j)):.1f}" for j in range(6))
        body.append(f'<polygon points="{hexa}" fill="{BG}" stroke="{AURORA}" stroke-width="4"/>')
    desc = ("The detector seen from above. 78 strings, drawn as blue dots, stand in a hexagonal grid, each 125 "
            "metres from its neighbours. In the middle, 8 DeepCore strings, drawn as green hexagon outlines, stand "
            "closer together. A bar at the bottom left shows 125 metres. The grid is drawn evenly; the real one "
            "is slightly uneven.")
    write_svg("floor", "IceCube seen from above", desc, body, W, H, motion=False)
    return len(std), len(deep)


# ---------------------------------------------------------------- step 4: shapes of light

def lerp_hex(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def event_panel(kind, ox, oy, w, h, k, T, t0, t1, css, tag, seed=0, motion=True):
    """One event in a vertical slice of the detector: 7 strings 125 m apart, a sensor every 17 m.
    k = px per metre. Each sensor lights when light first reaches it (time = path / speed), with
    size from the amount of light (falling off with distance); early pale gold, late blue."""
    body = []
    xs = [ox + w / 2 + (i - 3) * 125 * k for i in range(7)]
    ys = []
    y = oy + 8
    while y < oy + h - 4:
        ys.append(y)
        y += 17 * k
    for x in xs:
        body.append(f'<path d="M{x:.1f} {oy}V{oy + h}" stroke="{LINE}" stroke-width="2"/>')
        for y in ys:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{SOFT}" opacity=".55"/>')
    mid = (ox + w / 2, oy + h / 2)
    if kind == "track":
        ang = math.radians(-32 + seed)
        v0 = (mid[0] - 210 * k * math.cos(ang), mid[1] - 210 * k * math.sin(ang) + 140 * k)
        L = 900 * k
        pts = [(v0[0] + math.cos(ang) * s, v0[1] + math.sin(ang) * s) for s in range(0, int(L) + 1, 2)]

        def hit(x, y):
            best = min((s * 2 + N_ICE * math.hypot(x - px, y - py), math.hypot(x - px, y - py)) for s, (px, py) in enumerate(pts))
            return best[0] / (L * N_ICE), best[1] / k
        reach = 150
        lines = [f'<path class="{tag}line" d="M{v0[0]:.1f} {v0[1]:.1f}L{pts[-1][0]:.1f} {pts[-1][1]:.1f}" stroke="{LAMP}" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" opacity=".7"/>']
    else:
        if kind == "cascade":
            centres = [(mid[0] + (seed * 9 - 40) * k, mid[1] + 60 * k)]
            reach = 290
        else:
            gap = 330 * k                      # drawn far wider than real (see the page)
            c1 = (mid[0] - gap / 2, mid[1] + 70 * k)
            c2 = (mid[0] + gap / 2, mid[1] - 40 * k)
            centres = [c1, c2]
            reach = 175

        def hit(x, y):
            best = None
            for j, (cx, cy) in enumerate(centres):
                d = math.hypot(x - cx, y - cy)
                t = (j * 0.25) + N_ICE * d / (reach * k * N_ICE * 1.6)
                if best is None or t < best[0]:
                    best = (t, d / k)
            return best
        lines = []
        for (cx, cy) in centres:
            lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{LAMP}"/>')
    lit = []
    for x in xs:
        for y in ys:
            t, d = hit(x, y)
            if d > reach:
                continue
            amount = math.exp(-d / (reach * 0.42))
            r = 2.2 + 8.5 * amount
            col = lerp_hex(LAMP, BLUE, min(1, t))
            lit.append((t, x, y, r, col))
    lit.sort()
    g = [f'<g class="{tag}scene">'] if motion else []
    for i, (t, x, y, r, col) in enumerate(lit):
        cls = f"{tag}{i}"
        g.append(f'<circle class="lit {cls}" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity=".92"/>')
        if motion:
            th = t0 + (t1 - t0) * min(1, t)
            css.append(f"@keyframes {cls}{{0%,{pc(th, T)}{{opacity:0;transform:scale(.3)}}{pc(th + 0.15, T)}{{opacity:1;transform:scale(1.3)}}"
                       f"{pc(th + 0.5, T)},100%{{opacity:.92;transform:scale(1)}}}}.{cls}{{animation:{cls} {T}s linear infinite}}")
    if motion:
        g.append("</g>")
        css.append(f"@keyframes {tag}scene{{0%,{pc(T - 1.2, T)}{{opacity:1}}{pc(T - 0.4, T)},100%{{opacity:0}}}}"
                   f".{tag}scene{{animation:{tag}scene {T}s linear infinite}}")
    return body + lines + g


def shapes():
    W, H = 1200, 470
    T, t0, t1 = 9.0, 0.8, 5.6
    k = 0.48                               # px per metre: each panel shows about 790 m across
    css = [".lit{transform-box:fill-box;transform-origin:center}"]
    body = []
    pw = 380
    for i, (kind, tag) in enumerate((("track", "a"), ("cascade", "b"), ("double", "c"))):
        ox = 15 + i * (pw + 15)
        body.append(f'<rect x="{ox}" y="15" width="{pw}" height="{H - 30}" rx="10" fill="none" stroke="{LINE}" stroke-width="2"/>')
        body += event_panel(kind, ox, 15, pw, H - 30, k, T, t0, t1, css, tag)
    css.append("@media (prefers-reduced-motion: reduce){.ascene,.bscene,.cscene,.lit{animation:none}}")
    desc = ("Three panels, each a slice of the detector: seven upright strings of sensors. Left, a track: sensors "
            "light along a straight line, pale gold first, then blue along the way, with a dotted line marking the "
            "muon's path. Middle, a cascade: sensors light in a round glow around one point, biggest near the "
            "middle. Right, a double cascade: two round glows, one after the other, drawn farther apart than real "
            "ones are.")
    write_svg("shapes", "Two shapes of light, and a rare third", desc, body, W, H, "".join(css))


def mystery():
    W, H = 420, 470
    css = []
    body = event_panel("cascade", 20, 15, 380, H - 30, 0.48, 1, 0, 1, css, "m", seed=8, motion=False)
    desc = ("A slice of the detector with seven strings. The sensors that lit up make one round glow, biggest in "
            "the middle and smaller toward the edge, with no line through it.")
    write_svg("mystery", "An event to name", desc, body, W, H, motion=False)


# ---------------------------------------------------------------- step 5: real events

def H_(t, p):
    return [[math.cos(t), -math.sin(t), 0.0],
            [math.sin(t) * math.cos(p), math.cos(t) * math.cos(p), -math.sin(p)],
            [math.sin(t) * math.sin(p), math.cos(t) * math.sin(p), math.cos(p)]]


def K_(s):
    return [[1, 0, 0], [0, math.cos(s), -math.sin(s)], [0, math.sin(s), math.cos(s)]]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def col(M, j):
    return [M[0][j], M[1][j], M[2][j]]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def fb8_logpdf(f):
    th, ph, ps, kap, b, m, al, rho = f
    G = mm(H_(th, ph), K_(ps))
    g1, g2, g3 = col(G, 0), col(G, 1), col(G, 2)
    nuG = col(mm(H_(al, rho), K_(0.0)), 0)
    nu = [nuG[0] * g1[i] + nuG[1] * g2[i] + nuG[2] * g3[i] for i in range(3)]

    def logf(x):
        a2, a3 = dot(g2, x), dot(g3, x)
        return kap * dot(nu, x) + b * (a2 * a2 - m * a3 * a3)
    return logf, g1


def basis(c):
    a = [1, 0, 0] if abs(c[0]) < 0.9 else [0, 1, 0]
    u = [a[1] * c[2] - a[2] * c[1], a[2] * c[0] - a[0] * c[2], a[0] * c[1] - a[1] * c[0]]
    n = math.sqrt(dot(u, u))
    u = [v / n for v in u]
    w = [c[1] * u[2] - c[2] * u[1], c[2] * u[0] - c[0] * u[2], c[0] * u[1] - c[1] * u[0]]
    return u, w


def cap(c, R, N):
    """N equal-area points in the cap of angular radius R around c (a Fibonacci spiral)."""
    u, w = basis(c)
    ga = math.pi * (3 - math.sqrt(5))
    lo = math.cos(R)
    pts = []
    for i in range(N):
        z = 1 - (1 - lo) * (i + 0.5) / N
        r = math.sqrt(max(0.0, 1 - z * z))
        a = ga * i
        pts.append([z * c[j] + r * math.cos(a) * u[j] + r * math.sin(a) * w[j] for j in range(3)])
    return pts, 2 * math.pi * (1 - lo) / N


def hdr(logf, pts, dA, fracs):
    ls = [logf(p) for p in pts]
    top = max(ls)
    ws = sorted((math.exp(l - top) for l in ls), reverse=True)
    tot = sum(ws)
    out, acc, n, fi = [], 0.0, 0, 0
    for wv in ws:
        acc += wv
        n += 1
        while fi < len(fracs) and acc >= fracs[fi] * tot:
            out.append(math.degrees(math.acos(max(-1, 1 - n * dA / (2 * math.pi)))))
            fi += 1
        if fi == len(fracs):
            break
    return out, pts[ls.index(top)]


def spread(f, N=30000):
    """Radii (degrees) of circles with the areas of the 50% and 90% regions, and the map's peak."""
    logf, g1 = fb8_logpdf(f)
    pts, dA = cap(g1, math.pi, N)
    (r50, r90), mode = hdr(logf, pts, dA, [0.5, 0.9])
    if math.radians(r90) < math.pi / 6:     # small region: zoom in once, to 5 times its size
        pts, dA = cap(mode, math.radians(r90) * 5, N)
        (r50, r90), mode = hdr(logf, pts, dA, [0.5, 0.9])
    return r50, r90, mode


def load_events():
    rows = list(csv.DictReader(DATA.open()))
    ev = []
    for r in rows:
        f = [float(r[f"f{i}"]) for i in range(8)]
        r50, r90, mode = spread(f)
        mjd = float(r["mjd"])
        day = datetime.date(1858, 11, 17) + datetime.timedelta(days=int(mjd))
        ev.append({"id": int(r["id"]), "date": day.isoformat(), "shape": "track" if r["reconstruction"] == "Track" else "cascade",
                   "ra": math.degrees(float(r["ra"])), "dec": math.degrees(float(r["dec"])),
                   "tev": float(r["energy"]) / 1000, "r50": r50, "r90": r90})
    return ev


def mollweide(ra, dec):
    """Sky position to x, y in a 2:1 frame of width 2*sqrt(8): RA increases to the left, 180 in the middle."""
    lam = -math.radians(((ra - 180 + 180) % 360) - 180)
    phi = math.radians(dec)
    th = phi
    for _ in range(30):
        if abs(abs(phi) - math.pi / 2) < 1e-9:
            break
        d = (2 * th + math.sin(2 * th) - math.pi * math.sin(phi)) / (2 + 2 * math.cos(2 * th))
        th -= d
        if abs(d) < 1e-10:
            break
    return 2 * math.sqrt(2) / math.pi * lam * math.cos(th), math.sqrt(2) * math.sin(th)


def ring_paths(ra, dec, rad, px):
    """A circle of angular radius rad on the sky, as projected path pieces (split at the map's edge)."""
    c = [math.cos(math.radians(dec)) * math.cos(math.radians(ra)), math.cos(math.radians(dec)) * math.sin(math.radians(ra)), math.sin(math.radians(dec))]
    u, w = basis(c)
    rr = math.radians(rad)
    pieces, cur, last = [], [], None
    for i in range(97):
        t = 2 * math.pi * i / 96
        p = [math.cos(rr) * c[j] + math.sin(rr) * (math.cos(t) * u[j] + math.sin(t) * w[j]) for j in range(3)]
        pra = math.degrees(math.atan2(p[1], p[0])) % 360
        pdec = math.degrees(math.asin(max(-1, min(1, p[2]))))
        x, y = px(pra, pdec)
        if last and abs(x - last[0]) > 200:
            pieces.append(cur)
            cur = []
        cur.append((x, y))
        last = (x, y)
    pieces.append(cur)
    return ["M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pc_) for pc_ in pieces if len(pc_) > 1]


def sky(ev):
    W, H = 1240, 650
    cx, cy, sc = 620, 325, 212
    px = lambda ra, dec: (cx + sc * mollweide(ra, dec)[0], cy - sc * mollweide(ra, dec)[1])
    T = 10.0
    css = [".ring{transform-box:fill-box;transform-origin:center}"]
    body = []
    # the sky's outline, the equator and a few lines of right ascension and declination
    body.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{sc * 2 * math.sqrt(2):.1f}" ry="{sc * math.sqrt(2):.1f}" fill="none" stroke="{LINE}" stroke-width="2.5"/>')
    for d in (-60, -30, 0, 30, 60):
        a, b = px(180.01, d), px(179.99, d)
        body.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{LINE}" stroke-width="{2.5 if d == 0 else 1.2}" stroke-dasharray="{"" if d == 0 else "3 8"}"/>')
    for r in (60, 120, 240, 300):
        pts = [px(r, dd) for dd in range(-89, 90, 2)]
        body.append(f'<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="3 8"/>')
    grid = len(body)                        # the sky's lines stay put; only the events fade
    tracks = sorted((e for e in ev if e["shape"] == "track"), key=lambda e: e["date"])
    casc = sorted((e for e in ev if e["shape"] == "cascade"), key=lambda e: -e["r50"])
    for i, e in enumerate(casc):
        d = " ".join(ring_paths(e["ra"], e["dec"], e["r50"], px))
        t = 3.6 + 2.6 * i / len(casc)
        body.append(f'<path class="ring c{i}" d="{d}" fill="{BLUE}" fill-opacity=".08" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 6"/>')
        css.append(f"@keyframes c{i}{{0%,{pc(t, T)}{{opacity:0}}{pc(t + 0.5, T)},100%{{opacity:1}}}}.c{i}{{animation:c{i} {T}s linear infinite}}")
    for i, e in enumerate(tracks):
        x, y = px(e["ra"], e["dec"])
        t = 0.6 + 2.4 * i / len(tracks)
        body.append(f'<g class="ring t{i}"><circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="none" stroke="{BG}" stroke-width="6"/>'
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{LAMP}" stroke="{AMBER}" stroke-width="2"/></g>')
        css.append(f"@keyframes t{i}{{0%,{pc(t, T)}{{opacity:0;transform:scale(2)}}{pc(t + 0.4, T)},100%{{opacity:1;transform:scale(1)}}}}.t{i}{{animation:t{i} {T}s ease-out infinite}}")
    css.append(f"@keyframes fadeall{{0%,{pc(T - 1.0, T)}{{opacity:1}}{pc(T - 0.3, T)},100%{{opacity:0}}}}.all{{animation:fadeall {T}s linear infinite}}")
    css.append("@media (prefers-reduced-motion: reduce){.ring,.all{animation:none}}")
    body = body[:grid] + ['<g class="all">'] + body[grid:] + ["</g>"]
    desc = (f"The whole sky, drawn as an oval. {len(tracks)} track events are small pale gold dots: each is a pinprick, "
            f"because a track's direction is known to about a degree. {len(casc)} cascade events are wide blue dashed "
            "rings, many of them tens of degrees across, because a cascade's direction is only roughly known. The rings "
            "overlap so much that they cover large parts of the sky.")
    write_svg("sky", "164 real events: where each one could have come from", desc, body, W, H, "".join(css))


def strip_block(ev, lang="en"):
    W, H = 1000, 250
    x0, x1 = 160, 960
    lo, hi = math.log10(0.2), math.log10(60)
    X = lambda r: x0 + (math.log10(r) - lo) / (hi - lo) * (x1 - x0)
    s = [f'<svg class="strip__svg" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">']
    rows = (("track", "Trazas" if lang == "es" else "Tracks", 70), ("cascade", "Cascadas" if lang == "es" else "Cascades", 150))
    for shape, label, y in rows:
        s.append(f'<text class="strip__label" x="{x0 - 20}" y="{y + 8}" text-anchor="end" font-size="26">{label}</text>')
        s.append(f'<path class="strip__axis" d="M{x0} {y}H{x1}"/>')
        for i, e in enumerate(sorted((e for e in ev if e["shape"] == shape), key=lambda e: e["r50"])):
            jitter = ((i * 7) % 5 - 2) * 6
            if shape == "track":
                s.append(f'<circle class="strip__dot" cx="{X(e["r50"]):.1f}" cy="{y + jitter}" r="6"/>')
            else:
                s.append(f'<circle class="strip__ring" cx="{X(e["r50"]):.1f}" cy="{y + jitter}" r="6"/>')
    for r, lab in ((0.3, "0.3°"), (1, "1°"), (3, "3°"), (10, "10°"), (30, "30°")):
        s.append(f'<path class="strip__tick" d="M{X(r):.1f} 190V204"/>')
        if lang == "es":
            lab = lab.replace(".", ",")              # Spanish: a decimal comma
        s.append(f'<text class="strip__label" x="{X(r):.1f}" y="234" text-anchor="middle" font-size="24">{lab}</text>')
    s.append("</svg>")
    return "\n".join(s)


def table_block(ev):
    rows = []
    for e in sorted(ev, key=lambda e: e["date"]):
        rows.append(f'<tr><th scope="row" data-label="Event">{e["id"]}</th><td data-label="Date">{e["date"]}</td>'
                    f'<td data-label="Shape">{"Track" if e["shape"] == "track" else "Cascade"}</td>'
                    f'<td class="num" data-label="Half-chance radius">{e["r50"]:.1f}°</td>'
                    f'<td class="num" data-label="Nine-in-ten radius">{e["r90"]:.1f}°</td>'
                    f'<td class="num" data-label="Energy seen (TeV)">{e["tev"]:,.0f}</td></tr>')
    return "\n".join(rows)


def table_block_es(ev):
    """table_block in Spanish: Spanish labels, decimal comma, a period between thousands."""
    comma = lambda x: f"{x:.1f}".replace(".", ",")
    thousands = lambda x: f"{x:,.0f}".replace(",", ".")
    rows = []
    for e in sorted(ev, key=lambda e: e["date"]):
        rows.append(f'<tr><th scope="row" data-label="Evento">{e["id"]}</th><td data-label="Fecha">{e["date"]}</td>'
                    f'<td data-label="Forma">{"Traza" if e["shape"] == "track" else "Cascada"}</td>'
                    f'<td class="num" data-label="Radio de media probabilidad">{comma(e["r50"])}°</td>'
                    f'<td class="num" data-label="Radio de nueve en diez">{comma(e["r90"])}°</td>'
                    f'<td class="num" data-label="Energía observada (TeV)">{thousands(e["tev"])}</td></tr>')
    return "\n".join(rows)


def fill_pages(ev):
    """Write the generated blocks into the English page and its Spanish twin."""
    for page, lang in ((PAGE, "en"), (PAGE_ES, "es")):
        if not page.exists():
            continue
        t = page.read_text()
        t = replace_block(t, "depth", depth_block(lang))
        t = replace_block(t, "strip", strip_block(ev, lang))
        t = replace_block(t, "events", table_block_es(ev) if lang == "es" else table_block(ev))
        page.write_text(t)
        print("filled", page.relative_to(ROOT))


def replace_block(text, name, block):
    pat = re.compile(rf"(<!-- {name}:start[^>]*-->\n).*?(<!-- {name}:end -->)", re.S)
    assert pat.search(text), f"markers for {name} not found"
    return pat.sub(lambda m: m.group(1) + block + "\n" + m.group(2), text)


def main():
    OUT.mkdir(exist_ok=True)
    passing()
    n_std, n_deep = floor()
    assert (n_std, n_deep) == (78, 8)
    shapes()
    mystery()
    ev = load_events()
    assert len(ev) == 164, len(ev)
    sky(ev)

    st = {}
    for shape in ("track", "cascade"):
        v = [e for e in ev if e["shape"] == shape]
        r50 = [e["r50"] for e in v]
        st[shape] = {
            "events": len(v),
            "r50_median": round(statistics.median(r50), 2), "r50_min": round(min(r50), 2), "r50_max": round(max(r50), 1),
            "r90_median": round(statistics.median(e["r90"] for e in v), 1),
            "under_2deg": sum(r < 2 for r in r50), "ten_deg_or_more": sum(r >= 10 for r in r50),
            "area50_median_sqdeg": round(statistics.median(2 * math.pi * (1 - math.cos(math.radians(r))) * (180 / math.pi) ** 2 for r in r50), 1),
        }
    # the two events in Step 5's choice: the one nearest each kind's median spread
    pick = {s: min((e for e in ev if e["shape"] == s), key=lambda e: abs(e["r50"] - st[s]["r50_median"])) for s in st}
    stats = {"source": "IceCube HESE 12-year release, doi:10.7910/DVN/PZNO2T (CC0 1.0), data.tab",
             "events": len(ev), "first": min(e["date"] for e in ev), "last": max(e["date"] for e in ev),
             "shapes": st, "picks": {s: {k: (round(v, 2) if isinstance(v, float) else v) for k, v in e.items()} for s, e in pick.items()}}
    JSON_OUT.write_text(json.dumps(stats, indent=1) + "\n")
    print(json.dumps(stats, indent=1))

    fill_pages(ev)


if __name__ == "__main__":
    main()
