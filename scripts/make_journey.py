"""A Neutrino's Journey: animated figures. Writes site/art/journey-{birth,travellers,earth,flavours,ice}.svg, each with a -still twin.

No words inside the drawings: the page gives each figure a key in HTML, so nothing shrinks
past reading size on a phone. Every traveller has its own line shape as well as its own colour:
  neutrino   dashed, pale         (no charge, makes no light: it goes straight)
  gamma ray  wavy, blue           (light)
  cosmic ray solid, amber         (a charged proton: magnetic fields bend it)
  muon       solid, lamplight     (made in the air or the ice)
Motion means travel: dashes flow along a neutrino's path, and a short bright piece runs along
each other path. With reduced motion, every path is drawn whole and nothing moves.
Pictures, not to scale. The physics behind them is in docs/journey-design.md.
Run: .venv/bin/python -I scripts/make_journey.py
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "art"
W, H = 1200, 560
# frame colours (sRGB of theme/tokens.css frame tokens), as in make_shockwave.py
BG = "#0B1630"
INK = "#E9EEF7"
SOFT = "#B9C5D6"
BLUE = "#499FE3"
AMBER = "#E0A24E"
LAMP = "#F5E6C8"
AURORA = "#73DBB9"
LINE = "#3E4E63"

STYLE = f"""<style>
.nu{{fill:none;stroke:{INK};stroke-width:7;stroke-dasharray:22 16;stroke-linecap:round}}
.gam{{fill:none;stroke:{BLUE};stroke-width:6;stroke-linecap:round}}
.cr{{fill:none;stroke:{AMBER};stroke-width:7;stroke-linecap:round}}
.mu{{fill:none;stroke:{LAMP};stroke-width:7;stroke-linecap:round}}
.ghost{{opacity:.38}}
.run{{fill:none;stroke-linecap:round;stroke-dasharray:70 1070;stroke-dashoffset:70}}
.run.cr{{stroke:{LAMP}}}
.field{{fill:none;stroke:{LINE};stroke-width:3;stroke-dasharray:2 12;stroke-linecap:round}}
@keyframes flow{{to{{stroke-dashoffset:-76}}}}
@keyframes run{{0%{{stroke-dashoffset:70;opacity:1}}88%{{opacity:1}}100%{{stroke-dashoffset:-1000;opacity:0}}}}
@keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
.nu.flow{{animation:flow 1.6s linear infinite}}
.run{{animation:run 3.6s ease-in infinite}}
.d1{{animation-delay:.6s}}.d2{{animation-delay:1.2s}}
.pulse{{animation:pulse 3.2s ease-in-out infinite}}
@media (prefers-reduced-motion: reduce){{.nu.flow,.run,.pulse{{animation:none}}.run{{display:none}}}}
</style>"""

DEFS = """<defs>
<filter id="blur" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="soft" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="4"/></filter>
<radialGradient id="disk"><stop offset="0" stop-color="#000"/><stop offset=".45" stop-color="#000"/><stop offset=".55" stop-color="#F5E6C8"/><stop offset=".75" stop-color="#E0A24E" stop-opacity=".7"/><stop offset="1" stop-color="#E0A24E" stop-opacity="0"/></radialGradient>
</defs>"""


def svg(name, title, desc, body, h=H):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">',
           f"<title id=\"t\">{title}</title>", f'<desc id="d">{desc}</desc>', STYLE, DEFS,
           f'<rect width="{W}" height="{h}" fill="{BG}"/>', *body, "</svg>"]
    text = "\n".join(out)
    (OUT / f"journey-{name}.svg").write_text(text)
    # The still version, for the Pause button: the same drawing with its reduced-motion rules
    # always on, so it shows exactly what a reader with reduced motion sees.
    still = text.replace("@media (prefers-reduced-motion: reduce){", "@media all{")
    assert still != text, f"{name}: no reduced-motion rules to make a still version from"
    (OUT / f"journey-{name}-still.svg").write_text(still)
    print("wrote", f"site/art/journey-{name}.svg and its still version")


def wave(x0, y0, x1, y1, amp=14, period=46):
    """A wavy line from (x0, y0) to (x1, y1): light."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    vx, vy = -uy, ux
    pts = []
    for i in range(int(L / 4) + 1):
        s = i * 4
        o = amp * math.sin(2 * math.pi * s / period)
        pts.append(f"{x0 + ux * s + vx * o:.1f} {y0 + uy * s + vy * o:.1f}")
    return "M" + "L".join(pts)


def path(cls, d):
    """pathLength only where a piece runs along the path, so neutrino dashes keep one size."""
    pl = ' pathLength="1000"' if cls.startswith("run") else ""
    return f'<path class="{cls}" d="{d}"{pl}/>'


def traveller(kind, d, delay=""):
    """A path drawn faintly whole, with motion along it on top."""
    if kind == "nu":
        return [path("nu flow", d)]
    return [path(f"{kind} ghost", d), path(f"run {kind} {delay}".strip(), d)]


def source(cx, cy, r=60):
    """A black hole feeding on gas: a dark middle in a glowing disk, gas around it."""
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{r * 2.6}" ry="{r * 1.4}" fill="{AMBER}" opacity=".16" filter="url(#blur)"/>',
            f'<ellipse class="pulse" cx="{cx}" cy="{cy}" rx="{r * 1.6}" ry="{r * 0.55}" fill="url(#disk)"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.42}" fill="#000" stroke="{LAMP}" stroke-width="2" stroke-opacity=".5"/>']


def birth():
    hit = (690, 300)
    body = source(330, 300, 70)
    # gas and light near the source: soft blobs and short rays
    for x, y, r in [(600, 250, 46), (720, 340, 54), (660, 300, 30)]:
        body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOFT}" opacity=".10" filter="url(#soft)"/>')
    # a cosmic ray (proton) curls out of the source and into the gas
    cr = f"M330 300C420 420 520 440 600 380S{hit[0] - 30} {hit[1] + 10} {hit[0]} {hit[1]}"
    body += [path("cr ghost", cr), path("run cr", cr)]
    # the collision
    body.append(f'<circle class="pulse" cx="{hit[0]}" cy="{hit[1]}" r="20" fill="{LAMP}" filter="url(#soft)"/>')
    body.append(f'<circle cx="{hit[0]}" cy="{hit[1]}" r="8" fill="{LAMP}"/>')
    # out come a neutrino (straight on) and a gamma ray (wavy, off at an angle)
    body += traveller("nu", f"M{hit[0] + 24} {hit[1]}L1170 {hit[1]}")
    body += traveller("gam", wave(hit[0] + 18, hit[1] - 18, 1150, 90), "d1")
    desc = ("A black hole sits in a glowing disk of gas. A cosmic ray, drawn as a solid amber line, curls out "
            "from near it and hits gas and light. From that collision, two things leave: a neutrino, drawn "
            "dashed, going straight on, and a gamma ray, drawn as a wavy blue line, going off at an angle.")
    svg("birth", "Where a neutrino starts", desc, body)


def travellers():
    src = (150, 280)
    earth = (1090, 280)
    body = source(*src, 46)
    # magnetic fields between the galaxies: faint dotted loops
    for cx, cy, rx, ry in [(470, 210, 130, 70), (640, 360, 150, 80), (800, 200, 120, 60)]:
        body.append(f'<ellipse class="field" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>')
    # the absorber: dust, gas and old light that can stop a gamma ray
    body.append(f'<ellipse cx="600" cy="150" rx="90" ry="70" fill="{SOFT}" opacity=".16" filter="url(#soft)"/>')
    # Earth
    body.append(f'<circle cx="{earth[0]}" cy="{earth[1]}" r="34" fill="#1E4F86" stroke="{AURORA}" stroke-width="3"/>')
    # neutrino: straight to Earth
    body += traveller("nu", f"M{src[0] + 40} {src[1]}L{earth[0] - 40} {earth[1]}")
    # gamma ray: heads the same way, ends in the absorber
    body += traveller("gam", wave(src[0] + 30, src[1] - 26, 590, 158), "d1")
    body.append(f'<path d="M574 136l32 32M606 136l-32 32" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>')
    # cosmic ray: bent by the fields, wanders, reaches Earth from the wrong side
    cr = ("M190 300C300 420 420 470 470 380S380 240 480 230S700 330 640 420S560 520 760 500"
          "S980 420 1000 330S1000 160 1100 200S1140 300 1110 300")
    body += traveller("cr", cr, "d2")
    desc = ("Three paths leave a black hole on the left, heading for Earth on the right. The neutrino, dashed, "
            "goes in a straight line and arrives from the source's direction. The gamma ray, wavy, is stopped "
            "partway by a cloud of dust and gas, marked with a cross. The cosmic ray, solid amber, is bent this way "
            "and that by magnetic fields, drawn as faint dotted loops, and reaches Earth from the wrong side.")
    svg("travellers", "Three travellers part ways", desc, body)


def earth():
    cx, cy, r = 600, 290, 210
    det = (cx, cy + r - 26)             # IceCube, at the South Pole (the bottom of this Earth)
    body = [f'<circle cx="{cx}" cy="{cy}" r="{r + 16}" fill="none" stroke="{AURORA}" stroke-width="2" opacity=".5"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#132B4D" stroke="{SOFT}" stroke-width="2"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.55}" fill="#1B3A63"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.25}" fill="#24497A"/>',
            f'<rect x="{det[0] - 18}" y="{det[1] - 18}" width="36" height="36" rx="4" fill="none" stroke="{LAMP}" stroke-width="4"/>']
    # 1. a neutrino from space: from far away, straight through the Earth into the detector
    sx, sy = 260, -10
    ang = math.atan2(det[1] - sy, det[0] - sx)
    body += traveller("nu", f"M{sx} {sy}L{det[0] - 20 * math.cos(ang):.1f} {det[1] - 20 * math.sin(ang):.1f}")
    # 2. a cosmic ray hits the air on the far side of the Earth
    ax, ay = cx + 120, cy - r - 16 + 8           # a point in the air near the top
    body += traveller("cr", f"M1010 -20L{ax} {ay}", "d1")
    body.append(f'<circle class="pulse" cx="{ax}" cy="{ay}" r="12" fill="{LAMP}" filter="url(#soft)"/>')
    # ... making muons, which fan out into the ground and stop there (a short bar marks the stop)
    base = math.atan2(cy - ay, cx - ax)
    for k in (-0.38, 0, 0.38):
        a = base + k
        ex, ey = ax + 58 * math.cos(a), ay + 58 * math.sin(a)
        bx, by = -math.sin(a) * 10, math.cos(a) * 10
        body.append(f'<path class="mu" d="M{ax} {ay}L{ex:.1f} {ey:.1f}"/>')
        body.append(f'<path d="M{ex - bx:.1f} {ey - by:.1f}L{ex + bx:.1f} {ey + by:.1f}" stroke="{LAMP}" stroke-width="5" stroke-linecap="round"/>')
    # ... and a neutrino, which passes through like the one from space
    ang2 = math.atan2(det[1] - ay, det[0] - ax)
    body += traveller("nu", f"M{ax} {ay}L{det[0] - 20 * math.cos(ang2):.1f} {det[1] - 20 * math.sin(ang2):.1f}")
    desc = ("A cut through the Earth, with IceCube marked as a small square at the South Pole, at the bottom. "
            "On the left, a neutrino from deep space, dashed, passes straight through the whole Earth into IceCube. "
            "On the right, a cosmic ray, solid amber, hits the air on the far side of the Earth. That makes muons, "
            "short solid lines that the ground stops within a short way, and a neutrino, dashed, that passes through "
            "the Earth into IceCube just like the one from deep space.")
    svg("earth", "Through the Earth", desc, body)


def flavours():
    """The three kinds swap on the way: a marker changes shape as it travels.
    Left bar: expected at the source from pion decay, about 1 : 2 : 0 (Learned and Pakvasa, 1995).
    Right bar: measured on arrival, 0.30 : 0.37 : 0.33 (IceCube, arXiv:2510.24957)."""
    y, x0, x1 = 230, 200, 1000
    colors = {"e": BLUE, "m": AMBER, "t": AURORA}

    def shape(k, cx, cy, r=17, cls=""):
        c = f' class="{cls}"' if cls else ""
        if k == "e":
            return f'<circle{c} cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{colors[k]}" stroke="{BG}" stroke-width="3"/>'
        if k == "m":
            return f'<rect{c} x="{cx - r:.1f}" y="{cy - r:.1f}" width="{2 * r}" height="{2 * r}" rx="3" fill="{colors[k]}" stroke="{BG}" stroke-width="3"/>'
        h = r * 1.15
        return (f'<path{c} d="M{cx:.1f} {cy - h:.1f}L{cx + h:.1f} {cy + h * 0.8:.1f}L{cx - h:.1f} {cy + h * 0.8:.1f}Z" '
                f'fill="{colors[k]}" stroke="{BG}" stroke-width="3"/>')

    def bar(x, shares):
        top, height, w = 60, 340, 90
        out, yb = [], top + height
        out.append(f'<rect x="{x}" y="{top}" width="{w}" height="{height}" rx="8" fill="none" stroke="{LINE}" stroke-width="3"/>')
        for k, f in shares:
            hgt = height * f
            if hgt < 1:
                continue
            yb -= hgt
            out.append(f'<rect x="{x + 6}" y="{yb + 3:.1f}" width="{w - 12}" height="{hgt - 6:.1f}" rx="4" fill="{colors[k]}" opacity=".3"/>')
            out.append(shape(k, x + w / 2, yb + hgt / 2, 14))
        return out

    body = [f'<style>@keyframes travel{{from{{transform:translateX(0)}}to{{transform:translateX({x1 - x0}px)}}}}'
            '@keyframes k0{0%,31%{opacity:1}34%,97%{opacity:0}100%{opacity:1}}'
            '@keyframes k1{0%,31%{opacity:0}34%,64%{opacity:1}67%,100%{opacity:0}}'
            '@keyframes k2{0%,64%{opacity:0}67%,97%{opacity:1}100%{opacity:0}}'
            '.mover{animation:travel 7.5s linear infinite}.k0{animation:k0 2.5s linear infinite}'
            '.k1{animation:k1 2.5s linear infinite}.k2{animation:k2 2.5s linear infinite}'
            '.trail{opacity:.4}'
            '@media (prefers-reduced-motion: reduce){.mover{display:none}.trail{opacity:1}}</style>']
    body += bar(60, [("e", 1 / 3), ("m", 2 / 3), ("t", 0)])
    body += bar(1050, [("e", 0.30), ("m", 0.37), ("t", 0.33)])
    body += traveller("nu", f"M{x0} {y}L{x1} {y}")
    # a still trail of changing shapes along the way (what the moving marker does, drawn whole)
    order = "emt" * 6
    for i, k in enumerate(order[:11]):
        body.append(f'<g class="trail">{shape(k, x0 + 40 + i * 72, y)}</g>')
    body.append(f'<g class="mover">{shape("e", x0, y - 62, 22, "k0")}{shape("m", x0, y - 62, 22, "k1")}{shape("t", x0, y - 62, 22, "k2")}</g>')
    desc = ("A neutrino travels along a dashed line from left to right, changing kind as it goes: a circle for "
            "the electron kind, a square for the muon kind, a triangle for the tau kind. A bar on the left shows "
            "the mix expected where it starts: about one third electron, two thirds muon and no tau. A bar on the "
            "right shows the mix measured on arrival: 30 electron, 37 muon and 33 tau in every 100.")
    svg("flavours", "On the way, it changes kind", desc, body)


def ice():
    """Into the ice, drawn to scale and set moving (David, 4 December 2026).
    The physics is make_shockwave.py's: n = 1.319 (phase index of ice at 400 nm, Price and
    Woschnagg 2001), light leaves at acos(1/n), about 41 degrees to the track; the front sits at
    asin(1/n), about 49 degrees. 1 m = 3.2 px: strings 125 m apart, a sensor every 17 m, and
    200 m of muon track. The motion is the physics run slowly:
      - at every moment the track and the cone are the final picture scaled down about the
        vertex, so they grow from it in a straight line, at a steady speed;
      - each circle of light starts when the muon passes its point and grows at c/n;
      - each sensor lights at the first moment any circle reaches it (computed, not placed).
    The muon's 200 m take about 0.67 microseconds; here they take 6 seconds, slowed about nine
    million times. Dust in real ice blurs and delays the light; the caption says so.
    Its still version (the last frame) comes from svg(), like every figure's."""
    Hh = 640
    N = 1.319
    CHER, CONE = math.acos(1 / N), math.asin(1 / N)
    ang = math.radians(-18)
    ux, uy = math.cos(ang), math.sin(ang)
    vx, vy = -uy, ux
    x0, y0 = 130, 540                       # the vertex: where the neutrino strikes
    L = 640                                 # 200 m of track at 3.2 px per metre
    P = lambda s: (x0 + ux * s, y0 + uy * s)
    hx, hy = P(L)
    T = 11.0                                # one loop, seconds
    t_in, t_run = 1.2, 6.0                  # the neutrino arrives; the muon runs
    t_end = t_in + t_run
    pc = lambda t: f"{100 * t / T:.2f}%"
    body, css = [], []

    # strings and the scene's resting parts
    strings = [200, 600, 1000]
    for sx in strings:
        body.append(f'<path d="M{sx} 20V{Hh - 20}" stroke="{LINE}" stroke-width="3"/>')
    nx, ny = x0 - ux * 300, y0 - uy * 300
    body.append(f'<path class="nu flow" d="M{nx:.1f} {ny:.1f}L{x0} {y0}"/>')
    body.append(f'<circle cx="{x0}" cy="{y0}" r="13" fill="none" stroke="{LAMP}" stroke-width="3"/>')

    scene = ['<g class="scene">']
    # circles of light: from points along the track, each starting when the muon passes
    for i, s0 in enumerate(range(0, L, 64)):
        cx, cy = P(s0)
        r = (L - s0) / N
        if r < 6:
            continue
        op = 0.3 + 0.55 * s0 / L
        te = t_in + t_run * s0 / L
        scene.append(f'<circle class="wv w{i}" cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.5" opacity="{op:.2f}"/>')
        css.append(f"@keyframes w{i}{{0%,{pc(te)}{{transform:scale(0);opacity:0}}{pc(te + 0.05)}{{opacity:{op:.2f}}}"
                   f"{pc(t_end)},100%{{transform:scale(1);opacity:{op:.2f}}}}}"
                   f".w{i}{{animation:w{i} {T}s linear infinite}}")

    # sensors: the moment the light first reaches each one
    m = 3.2
    for sx in strings:
        y = 40.0
        while y < Hh - 30:
            # earliest time: min over track points of (when the muon passes) + (distance / light speed)
            tau = min((s0 + N * math.hypot(sx - P(s0)[0], y - P(s0)[1])) / L for s0 in range(0, L + 1, 2))
            scene.append(f'<circle cx="{sx}" cy="{y:.1f}" r="10" fill="{BG}" stroke="{SOFT}" stroke-width="2"/>')
            if tau <= 1:
                dx, dy = sx - x0, y - y0
                across = abs(dx * vx + dy * vy)
                lv = math.exp(-across / (100 * m))
                th = t_in + t_run * tau
                k = f"s{sx}_{int(y)}"
                o1, o2 = 0.25 + 0.55 * lv, 0.5 + 0.5 * lv
                scene.append(f'<g class="lit {k}"><circle cx="{sx}" cy="{y:.1f}" r="{12 + 12 * lv:.1f}" fill="{BLUE}" opacity="{o1:.2f}" filter="url(#soft)"/>'
                             f'<circle cx="{sx}" cy="{y:.1f}" r="{4 + 4 * lv:.1f}" fill="{BLUE}" opacity="{o2:.2f}"/></g>')
                css.append(f"@keyframes {k}{{0%,{pc(th)}{{opacity:0;transform:scale(.4)}}{pc(th + 0.12)}{{opacity:1;transform:scale(1.6)}}"
                           f"{pc(th + 0.7)},100%{{opacity:1;transform:scale(1)}}}}"
                           f".{k}{{animation:{k} {T}s linear infinite}}")
            y += 17 * m

    # the track and the cone, grown from the vertex
    reach = L / N
    back = math.sqrt(L ** 2 - reach ** 2)
    grow = [f'<g class="grow"><path d="M{x0} {y0}L{hx:.1f} {hy:.1f}" stroke="{LAMP}" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/>']
    for side in (1, -1):
        fa = ang + math.pi + side * CONE
        ex, ey = hx + back * math.cos(fa), hy + back * math.sin(fa)
        grow.append(f'<path d="M{hx:.1f} {hy:.1f}L{ex:.1f} {ey:.1f}" stroke="{AURORA}" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>')
    grow.append("</g>")
    scene += grow
    css.append(f"@keyframes grow{{0%,{pc(t_in)}{{transform:scale(.001)}}{pc(t_end)},100%{{transform:scale(1)}}}}"
               f".grow{{transform-box:view-box;transform-origin:{x0}px {y0}px;animation:grow {T}s linear infinite}}")

    # where the light goes: arrows at the Cherenkov angle, shown once the cone is whole
    rays = ['<g class="rays">']
    for side in (1, -1):
        for s0 in (300, 540):
            px, py = P(s0)
            ra = ang + side * CHER
            ln = (L - s0) / N * 0.75
            rays.append(f'<path d="M{px:.1f} {py:.1f}l{ln * math.cos(ra):.1f} {ln * math.sin(ra):.1f}" stroke="{AURORA}" stroke-width="3" marker-end="url(#ahead)"/>')
    rays.append("</g>")
    scene += rays
    css.append(f"@keyframes rays{{0%,{pc(t_end + 0.2)}{{opacity:0}}{pc(t_end + 0.9)},100%{{opacity:1}}}}"
               f".rays{{animation:rays {T}s linear infinite}}")

    # the muon's head, running from the vertex
    scene.append(f'<circle class="head" cx="{x0}" cy="{y0}" r="10" fill="{LAMP}"/>')
    dxh, dyh = hx - x0, hy - y0
    css.append(f".head{{transform:translate({dxh:.1f}px,{dyh:.1f}px)}}"
               f"@keyframes head{{0%,{pc(t_in)}{{transform:translate(0,0);opacity:0}}{pc(t_in + 0.01)}{{opacity:1}}"
               f"{pc(t_end)},100%{{transform:translate({dxh:.1f}px,{dyh:.1f}px);opacity:1}}}}"
               f".head{{animation:head {T}s linear infinite}}")
    scene.append("</g>")
    body += scene

    # the neutrino arriving, and the flash where it strikes (motion only)
    body.append(f'<circle class="nuhead" cx="{nx:.1f}" cy="{ny:.1f}" r="9" fill="{INK}"/>')
    body.append(f'<circle class="flash" cx="{x0}" cy="{y0}" r="13" fill="none" stroke="{LAMP}" stroke-width="4"/>')
    css.append(f".nuhead,.flash{{opacity:0}}"
               f"@keyframes nuhead{{0%{{transform:translate(0,0);opacity:1}}{pc(t_in)}{{transform:translate({x0 - nx:.1f}px,{y0 - ny:.1f}px);opacity:1}}{pc(t_in + 0.05)},100%{{opacity:0}}}}"
               f".nuhead{{animation:nuhead {T}s linear infinite}}"
               f"@keyframes flash{{0%,{pc(t_in)}{{transform:scale(.6);opacity:0}}{pc(t_in + 0.05)}{{opacity:1}}{pc(t_in + 0.8)},100%{{transform:scale(3.2);opacity:0}}}}"
               f".flash{{transform-box:fill-box;transform-origin:center;animation:flash {T}s ease-out infinite}}")
    # the whole picture fades, then starts again
    css.append(f"@keyframes scene{{0%,{pc(T - 1.0)}{{opacity:1}}{pc(T - 0.3)},100%{{opacity:0}}}}"
               f".scene{{animation:scene {T}s linear infinite}}"
               ".wv,.lit{transform-box:fill-box;transform-origin:center}")

    head = [f'<defs><marker id="ahead" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{AURORA}"/></marker></defs>']
    head.append("<style>" + "".join(css) +
                "@media (prefers-reduced-motion: reduce){.scene,.scene *,.grow,.head,.rays,.wv,.lit{animation:none}"
                ".nuhead,.flash{display:none}}</style>")
    desc = ("Drawn to scale. Three sensor strings stand upright, 125 metres apart, with a sensor every 17 metres. "
            "A neutrino, dashed, comes in from the lower left and strikes the ice. A muon, a solid pale line, runs "
            "from that point up to the right, faster than light can travel through ice. Circles of light spread "
            "from each point it passes, and pile up into a cone that trails behind it, like a sonic boom. Sensors "
            "light up, brightest near the track, as the cone reaches them; the string ahead of the muon stays dark. "
            "Arrows show the light leaving at about 41 degrees to the track.")
    svg("ice", "Into the ice: a muon's cone of light", desc, head + body, h=Hh)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    birth()
    travellers()
    earth()
    flavours()
    ice()
