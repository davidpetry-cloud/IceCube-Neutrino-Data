"""The Cherenkov shockwave: how a muon made by a neutrino lights up the ice. Writes theme/art/shockwave.svg.

Drawn from the physics, not invented. Nothing in it is random:
  - The neutrino (dashed, because it makes no light of its own) hits a nucleus in the ice and
    makes a muon, which carries on in almost the same direction.
  - The muon moves at nearly the speed of light in a vacuum. Light waves in ice move slower, at
    c/n, with n = 1.319: the phase index of ice at 400 nm, from Price and Woschnagg (2001),
    Astropart. Phys. 15:97, eq. 3. (Light *pulses* travel at the group index, about 1.356; that
    sets when a sensor sees the flash, not the angle.)
  - Each point the muon passes sends out a sphere of light (a Huygens wavefront). By the time
    the muon has moved a distance d further on, that sphere's radius is d / n.
  - The spheres pile up on a cone, the shock front, like a sonic boom: its half-angle against the
    track is asin(1/n), about 49 degrees. The light itself leaves at the Cherenkov angle,
    acos(1/n), about 41 degrees to the track, at right angles to the front.
  - Everything is to one scale, 1 m = 3.2 px: three strings 125 m apart with a sensor every
    17 m (IceCube's own figures), and 281 m of muon track.
  - Sensors light up where the light has already reached them (inside at least one sphere), dimmer the further they are
    from the track. That is simplified: dust scatters blue light every 5 to 90 m and absorbs
    it over 20 to 280 m, depending on depth (IceCube, NIM A 711:73, 2013), so real sensors see
    a blurred, late version of the cone, not this sharp one. The caption says so.
The SVG carries its own colours (the frame is polar night in both themes) and a gentle
animation that stops when the device asks for reduced motion.
Run: .venv/bin/python -I scripts/make_shockwave.py
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "theme" / "art" / "shockwave.svg"
N = 1.319
CHER = math.degrees(math.acos(1 / N))      # light direction against the track
CONE = math.degrees(math.asin(1 / N))      # shock front against the track

W, H = 1200, 640
# colours from theme/tokens.css (sRGB of the frame tokens)
INK = "#E9EEF7"         # --frame-ink
SOFT = "#B9C5D6"        # --frame-ink-soft
BLUE = "#499FE3"        # --frame-cherenkov
AURORA = "#73DBB9"      # --frame-accent
LAMP = "#F5E6C8"        # lamplight
LINE = "#3E4E63"        # --frame-line


def main():
    # the track: upward through the ice (IceCube's best tracks come up through the Earth)
    ang = math.radians(-18)                       # direction of travel, on screen (y down)
    ux, uy = math.cos(ang), math.sin(ang)
    vx, vy = -uy, ux                              # the track's normal
    start = (130, 540)                            # where the neutrino hits a nucleus
    length = 640                                  # the muon's head at the moment drawn
    hx, hy = start[0] + ux * length, start[1] + uy * length
    P = lambda s, t=0: (start[0] + ux * s + vx * t, start[1] + uy * s + vy * t)

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
           '<title id="t">A muon\'s shockwave of light in the ice</title>',
           ('<desc id="d">A neutrino, drawn dashed because it makes no light, enters from the lower left and hits '
            'a nucleus in the ice. From that point a muon runs up to the right. It moves faster than light can move '
            'through ice, so the light it gives off piles up into a cone trailing behind it, like the sonic boom of a '
            'jet. Circles show the light spreading from points along the track; the cone is where they meet. Short '
            f'arrows show the light leaving at about {CHER:.0f} degrees to the track. Sensors on three vertical strings '
            'glow where the cone has already reached them, brightest near the track.</desc>'),
           '<style>',
           f'.nu{{stroke:{SOFT};stroke-width:3;stroke-dasharray:10 12;fill:none}}',
           f'.mu{{stroke:{LAMP};stroke-width:4;stroke-linecap:round;fill:none}}',
           f'.wave{{fill:none;stroke:{BLUE};stroke-width:2}}',
           f'.front{{stroke:{AURORA};stroke-width:3.5;fill:none;stroke-linecap:round}}',
           f'.ray{{stroke:{AURORA};stroke-width:2.5;fill:none}}',
           f'.string{{stroke:{LINE};stroke-width:2}}',
           f'.dom{{fill:#0B1630;stroke:{SOFT};stroke-width:1.5}}',
           f'.lit{{fill:{BLUE}}}',
           f'.head{{fill:{LAMP}}}',
           f'.vertex{{fill:none;stroke:{LAMP};stroke-width:2.5}}',
           '@keyframes flow{to{stroke-dashoffset:-44}}',
           '@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}',
           '.nu{animation:flow 2.4s linear infinite}',
           '.lit{animation:glow 4s ease-in-out infinite}',
           '@media (prefers-reduced-motion: reduce){.nu,.lit{animation:none}}',
           '</style>',
           f'<defs><filter id="soft" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="5"/></filter><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{AURORA}"/></marker></defs>']

    # sensor strings (behind everything)
    strings = [200, 600, 1000]              # 125 m apart at 3.2 px per meter
    for sx in strings:
        out.append(f'<path class="string" d="M{sx} 20V{H - 20}"/>')

    # the neutrino, coming in along (almost) the same line
    nx, ny = P(-260)
    out.append(f'<path class="nu" d="M{nx:.1f} {ny:.1f}L{start[0]:.1f} {start[1]:.1f}"/>')

    # Huygens wavefronts from points along the track: radius = distance still to run / n
    for s in range(0, length, 90):
        cx, cy = P(s)
        r = (length - s) / N
        if r > 4:
            out.append(f'<circle class="wave" cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" opacity="{0.25 + 0.6 * (s / length):.2f}"/>')

    # the shock front: tangent lines from the head, at asin(1/n) to the track, back to the vertex's sphere
    reach = length / N                              # the oldest sphere's radius
    back = math.sqrt(length ** 2 - reach ** 2)      # tangent length from the head
    for side in (1, -1):
        fa = ang + math.pi + side * math.radians(CONE)   # pointing back from the head
        ex, ey = hx + back * math.cos(fa), hy + back * math.sin(fa)
        out.append(f'<path class="front" d="M{hx:.1f} {hy:.1f}L{ex:.1f} {ey:.1f}"/>')
        # light rays: leaving the track at the Cherenkov angle, perpendicular to the front
        for s in (300, 560):
            px, py = P(s)
            ra = ang + side * math.radians(CHER)
            L = (length - s) / N * 0.72
            out.append(f'<path class="ray" marker-end="url(#arrow)" d="M{px:.1f} {py:.1f}l{L * math.cos(ra):.1f} {L * math.sin(ra):.1f}"/>')

    # sensors: one every 17 m; scale 1 m = 3.2 px; lit where the front has passed
    m = 3.2
    for sx in strings:
        y = 40.0
        while y < H - 30:
            # position along and across the track
            dx, dy = sx - start[0], y - start[1]
            along = dx * ux + dy * uy
            across = abs(dx * vx + dy * vy)
            # reached = inside at least one sphere of light: some point the muon passed is close
            # enough that its light has had time to get here (radius = distance still run / n)
            reached = any(math.hypot(sx - P(t)[0], y - P(t)[1]) <= (length - t) / N for t in range(0, length + 1, 2))
            if reached:
                level = math.exp(-across / (100 * m))        # simplified: dimmer with distance
                out.append(f'<circle class="dom" cx="{sx}" cy="{y:.1f}" r="8"/>')
                out.append(f'<circle class="lit" cx="{sx}" cy="{y:.1f}" r="{10 + 12 * level:.1f}" opacity="{0.25 + 0.55 * level:.2f}" filter="url(#soft)"/>')
                out.append(f'<circle class="lit" cx="{sx}" cy="{y:.1f}" r="{3 + 4 * level:.1f}" opacity="{0.5 + 0.5 * level:.2f}"/>')
            else:
                out.append(f'<circle class="dom" cx="{sx}" cy="{y:.1f}" r="8"/>')
            y += 17 * m

    # the muon track and its head; the vertex where the neutrino struck
    out.append(f'<path class="mu" d="M{start[0]:.1f} {start[1]:.1f}L{hx:.1f} {hy:.1f}"/>')
    out.append(f'<circle class="vertex" cx="{start[0]}" cy="{start[1]}" r="11"/>')
    out.append(f'<circle class="head" cx="{hx:.1f}" cy="{hy:.1f}" r="7"/>')
    out.append("</svg>")
    OUT.write_text("\n".join(out))
    print(f"n={N}: light at {CHER:.1f} deg to the track, shock front at {CONE:.1f} deg; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
