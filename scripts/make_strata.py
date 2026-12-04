"""Page background: the dust layers of deep Antarctic ice, as faint horizontal bands.

Writes theme/strata.svg, a mask (white = band) that theme/base.css fills with --paper-band.
Chosen so it can't be mistaken for data: no dots (events, sensors), circles (wavefronts),
cones (alerts), hexagons (odds icons) or lattice lines (strings). Only long, soft, gently
wavy horizontal bands with blurred edges. Deterministic: no randomness.
Run: .venv/bin/python -I scripts/make_strata.py
"""
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "theme" / "strata.svg"
W, H = 1600, 1000
# (center y, thickness, strength, wave amplitude, wavelength, phase): uneven, like real layers
BANDS = [(70, 26, 0.55, 9, 1400, 0.0), (180, 60, 0.9, 14, 1900, 1.1), (300, 14, 0.45, 7, 1200, 2.3),
         (430, 90, 1.0, 18, 2300, 0.6), (560, 22, 0.5, 10, 1500, 2.9), (690, 44, 0.75, 12, 1700, 1.7),
         (820, 16, 0.4, 8, 1300, 0.3), (920, 52, 0.85, 15, 2100, 2.0)]


def edge(y0, amp, wl, ph, step=40):
    return [(x, y0 + amp * math.sin(2 * math.pi * x / wl + ph) + 0.4 * amp * math.sin(2 * math.pi * x / (wl * 0.37) + ph * 1.7))
            for x in range(-40, W + 41, step)]


def main():
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="none">',
         '<defs><filter id="b" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="0 9"/></filter></defs>',
         '<g filter="url(#b)" fill="#fff">']
    for cy, th, k, amp, wl, ph in BANDS:
        top = edge(cy - th / 2, amp, wl, ph)
        bot = edge(cy + th / 2, amp * 0.8, wl, ph + 0.4)[::-1]
        d = "M" + " L".join(f"{x:.0f} {y:.1f}" for x, y in top + bot) + "Z"
        p.append(f'<path d="{d}" fill-opacity="{k}"/>')
    p.append("</g></svg>")
    OUT.write_text("\n".join(p))
    print("wrote", OUT.name)


if __name__ == "__main__":
    main()
