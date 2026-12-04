"""Data art: "Each event as wide as its doubt."

Draws all 1,643,355 IceTracks-DR2 events (2008-2022) on an equal-area Hammer sky, the way
astronomers draw it (right ascension increasing to the left, RA 180 deg at the center).
No randomness, no invented points: every speck of light is one real event.

The rule that makes it art and keeps it honest: every event gives the same amount of light,
spread over its own angular uncertainty (AngErr). A sharply measured event is a pinpoint;
an uncertain one is a faint haze.
  - The haze: all 1,643,355 events in Cherenkov blue, on an absolute (unstretched) scale,
    so the real difference between the northern and southern sky survives.
  - The sparks: about 3,000 events, the most energetic (by muon energy) within each of 18
    equal-area strips of sky, aurora green warming toward lamplight as energy rises.
    Most of them still come from our own air, not deep space.

Inputs: data/raw/IceTracks-DR2/events/*.csv (run scripts/pull_data.py first).
Outputs: theme/art/sky-dr2-{1600,800}.webp (transparent, for the dark frame) and
         theme/art/sky-dr2.json (the counts the caption quotes).
Run: .venv/bin/python -I scripts/make_sky_art.py
"""
import json
import pathlib
import subprocess

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVENTS = ROOT / "data" / "raw" / "IceTracks-DR2" / "events"
OUT = ROOT / "theme" / "art"

W, H = 2400, 1200                 # the Hammer ellipse fills this box (2:1)
PAD = 24                          # room for the glow at the rim
RX, RY = (W - 2 * PAD) / 2, (H - 2 * PAD) / 2
PX_PER_RAD = (W - 2 * PAD) / (4 * np.sqrt(2))   # Hammer scale at the center

# Palette from theme/tokens.css (sRGB of the oklch tokens), all on the polar-night frame
DEEP = np.array([0x1A, 0x67, 0xC2]) / 255     # --cherenkov (light theme value: deeper blue)
ICE = np.array([0x80, 0xC7, 0xF8]) / 255      # --cherenkov-text (dark theme)
AURORA = np.array([0x73, 0xDB, 0xB9]) / 255   # --frame-accent

DEEP_HAZE = np.array([0x49, 0x9F, 0xE3]) / 255  # --cherenkov (dark theme)
WARM = np.array([0xF5, 0xE6, 0xC8]) / 255       # the brightest sparks warm toward lamplight
N_SPARKS = 3000                                  # the highest-energy events, about 1 in 550

# Uncertainty bands (degrees); each band is blurred by its own median width
ERR_EDGES = [0.2, 0.3, 0.45, 0.7, 1.0, 1.5, 2.5, 4.0, 90.0]


def load():
    cols = []
    for f in sorted(EVENTS.glob("*_exp.csv")):
        a = np.loadtxt(f, comments="#")
        # run, event, subevent, MJD, log10(E/GeV), AngErr, RA, Dec, Azimuth, Zenith
        cols.append(a[:, [4, 5, 6, 7]])
    return np.vstack(cols)


def hammer(ra_deg, dec_deg):
    lam = np.radians(180.0 - ra_deg)          # RA increases to the left
    phi = np.radians(dec_deg)
    d = np.sqrt(1 + np.cos(phi) * np.cos(lam / 2))
    x = 2 * np.sqrt(2) * np.cos(phi) * np.sin(lam / 2) / d
    y = np.sqrt(2) * np.sin(phi) / d
    return W / 2 + x * RX / (2 * np.sqrt(2)), H / 2 - y * RY / np.sqrt(2)


def gaussian_blur(img, sigma):
    """Blur by FFT with a periodic-safe pad (the ellipse sits inside a padded box)."""
    if sigma < 0.4:
        return img
    p = int(4 * sigma) + 1
    big = np.pad(img, p)
    fy = np.fft.fftfreq(big.shape[0])[:, None]
    fx = np.fft.rfftfreq(big.shape[1])[None, :]
    kernel = np.exp(-2 * (np.pi * sigma) ** 2 * (fx ** 2 + fy ** 2))
    out = np.fft.irfft2(np.fft.rfft2(big) * kernel, s=big.shape)
    return out[p:-p, p:-p]


def main():
    ev = load()
    loge, err, ra, dec = ev.T
    n = len(ev)
    x, y = hammer(ra, dec)
    # 1. The haze: every event, as wide as its doubt, in Cherenkov blue.
    haze = np.zeros((H, W))
    for lo, hi in zip(ERR_EDGES[:-1], ERR_EDGES[1:]):
        m = (err >= lo) & (err < hi)
        if not m.any():
            continue
        sigma = float(np.median(err[m])) * np.pi / 180 * PX_PER_RAD
        h2, _, _ = np.histogram2d(y[m], x[m], bins=(H, W), range=((0, H), (0, W)))
        haze += gaussian_blur(h2, sigma)
    # absolute (not stretched) scale, so the real north/south difference survives
    ref = np.quantile(haze[haze > 0], 0.995)
    haze_a = 0.34 * np.clip(haze / ref, 0, 1) ** 1.4

    # 2. The sparks: the highest-energy events, each a glow as wide as its own uncertainty.
    # chosen within each of 18 equal-area strips of sky (by declination), so the sparks
    # mark "the most energetic events in their own stretch of sky", not just the south,
    # where only very energetic muons pass the cut against air showers
    strip = np.minimum(((np.sin(np.radians(dec)) + 1) / 2 * 18).astype(int), 17)
    top = np.concatenate([
        idx[np.argsort(loge[idx])[-max(1, round(N_SPARKS * len(idx) / n)):]]
        for idx in (np.flatnonzero(strip == k) for k in range(18)) if len(idx)
    ])
    rank_e = np.zeros(n)
    rank_e[top] = np.argsort(np.argsort(loge[top])) / max(1, len(top) - 1)
    spark = np.zeros((2, H, W))           # [light, energy-weighted light]
    for lo, hi in zip(ERR_EDGES[:-1], ERR_EDGES[1:]):
        m = top[(err[top] >= lo) & (err[top] < hi)]
        if not len(m):
            continue
        sigma = max(1.2, float(np.median(err[m])) * np.pi / 180 * PX_PER_RAD)
        h1, _, _ = np.histogram2d(y[m], x[m], bins=(H, W), range=((0, H), (0, W)))
        te = rank_e[m]
        h2, _, _ = np.histogram2d(y[m], x[m], bins=(H, W), range=((0, H), (0, W)), weights=te)
        # same total light per event, whatever its width: a sharp event is a bright pinpoint
        spark[0] += gaussian_blur(h1, sigma)
        spark[1] += gaussian_blur(h2, sigma)
    sl = spark[0] * (2 * np.pi * 1.2 ** 2)   # the sharpest possible event peaks at 1
    spark_a = 1 - np.exp(-sl * 2.4)
    t = np.clip(spark[1] / np.maximum(spark[0], 1e-12), 0, 1)[..., None]
    spark_rgb = AURORA * (1 - t) + WARM * t

    # composite: sparks over haze, in straight (not premultiplied) alpha
    a = spark_a + haze_a * (1 - spark_a)
    rgb = (spark_rgb * spark_a[..., None] + DEEP_HAZE * (haze_a * (1 - spark_a))[..., None]) / np.maximum(a, 1e-6)[..., None]

    # a faint rim so the sky reads as a whole sphere
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / RX) ** 2 + ((yy - H / 2) / RY) ** 2)
    rim = np.exp(-((r - 1) / 0.0022) ** 2) * 0.5
    inside = np.clip((1 - r) / 0.004 + 0.5, 0, 1)      # light stays inside the sky's edge
    a = a * inside
    rgb = np.where((rim > a)[..., None], ICE, rgb)
    alpha = np.clip(np.maximum(a, rim), 0, 1)

    OUT.mkdir(parents=True, exist_ok=True)
    rgba = np.dstack([np.clip(rgb, 0, 1), alpha])
    img = Image.fromarray((rgba * 255 + 0.5).astype(np.uint8), "RGBA")
    for width in (1600, 800):
        png = OUT / f"sky-dr2-{width}.png"
        img.resize((width, width // 2), Image.LANCZOS).save(png)
        subprocess.run(["cwebp", "-quiet", "-q", "78", "-alpha_q", "90", str(png), "-o", str(png.with_suffix(".webp"))], check=True)
        png.unlink()

    north = int((dec > 0).sum())
    stats = {
        "events": n,
        "seasons": 14,
        "first": "2008-04-06", "last": "2022-05-23",
        "north_fraction": round(north / n, 3),
        "median_angerr_deg": round(float(np.median(err)), 2),
        "share_angerr_under_1deg": round(float((err < 1).mean()), 3),
        "sparks": N_SPARKS,
        "spark_rule": "most energetic ~0.18% within each of 18 equal-area declination strips",
        "source": "IceCube Collaboration, IceTracks-DR2 (doi:10.7910/DVN/MMIIZA), CC0 1.0",
    }
    (OUT / "sky-dr2.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))
    # dec profile, to describe the picture honestly in its caption
    hist, edges = np.histogram(dec, bins=[-90, -60, -30, -5, 5, 30, 60, 90])
    for a, b, c in zip(edges[:-1], edges[1:], hist):
        area = np.sin(np.radians(b)) - np.sin(np.radians(a))
        print(f"dec {a:+4.0f} to {b:+4.0f}: {c:8d} events, {c / area / 1e3:6.1f}k per unit sky area")


if __name__ == "__main__":
    main()
