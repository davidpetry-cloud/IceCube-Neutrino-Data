# Data art: "Each event as wide as its doubt"

**First piece, 4 December 2026: the sky of IceTracks-DR2.** It sits in the header of
`theme/specimen.html`. Made by `scripts/make_sky_art.py` from the real data, which
`scripts/pull_data.py` downloads.

## The rule

**Nothing is invented.** Every mark is one or more real events. There's no random
placement, no generated imagery and no AI picture.

**Each event gives the same amount of light, spread over its own angular uncertainty.**
- A sharply measured event is a pinpoint.
- An uncertain one is a faint haze.

The picture shows what IceCube knows and how well it knows it. That's the project's
lesson, "a probability, not a fact," drawn into the image itself.

## What's drawn

- **The sky:** an equal-area Hammer projection, drawn the way astronomers draw it. Right
  ascension increases to the left, with RA 180° at the center. The faint rim marks the
  edge of the sky.
- **The haze:** all 1,643,355 events (14 seasons, 6 April 2008 to 23 May 2022), in
  Cherenkov blue. The scale is absolute, not stretched, so the real difference between
  north and south survives.
- **The sparks:** about 3,000 events, the most energetic (by muon energy) in each of 18
  equal-area strips of sky.
  - Their colour runs from aurora green toward lamplight as energy rises.
  - They're chosen strip by strip because the most energetic events overall are almost all
    in the south. There, IceCube keeps only very energetic muons, to cut out the flood
    coming down from the air.
  - Most sparks still come from our own air, and the caption says so.

## What the picture shows (checked against the data)

| Declination band | Events per unit of sky |
|---|---|
| −90° to −5° (south) | about 0.55 to 0.60 million |
| −5° to +30° (around the horizon) | about 1.2 million, the densest |
| +30° to +90° (far north) | about 0.72 to 0.84 million |

- **63% of events are in the northern sky.** There IceCube looks through the Earth, which
  blocks muons from air showers, so it can keep fainter events.
- **The soft line just below the middle** is where IceCube's event selection changes at
  the horizon.
- **The Milky Way doesn't show.** IceCube's 2023 evidence for neutrinos from the
  Galactic plane needed statistics and a different kind of event, not a picture like
  this. So the art makes no such claim.
- **Uncertainty:** the median is 0.58°, and 72% of events are under 1°.

## Checks

- **The data:**
  - All 28 downloaded DR2 files and the IceCat-1 table matched Dataverse's MD5 checksums.
  - Event counts per season match the paper's table exactly (1,643,355 in total).
  - Dataset versions: DR2 3.1, IceCat-1 4.0. Both are CC0 1.0 and recorded in
    `data/raw/SOURCES.json`.
- **Raw data stays out of git** (`data/raw/` is in `.gitignore`). Only the finished images
  and `theme/art/sky-dr2.json` (the counts the caption quotes) are committed.
- **Size:** 800px is 172 KB and 1600px is 506 KB, both WebP with transparency. The browser
  picks one by screen width.
- **Accessibility:**
  - The image has a full text alternative.
  - Its caption is visible and says what it does and doesn't show.
  - The art sits beside the text on wide screens and below it on narrow ones, never behind
    text, so text contrast never depends on where a spark lands.
  - Checked at 1440px and 320px.
  - Nothing moves.
- **Privacy:** the page loads only its own files. The data was downloaded once, by hand.

## To redo it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -I scripts/pull_data.py
.venv/bin/python -I scripts/make_sky_art.py
```

If Python reports a certificate error on this Mac, point it at the system's trusted
certificates. Don't turn verification off:

```bash
security find-certificate -a -p /System/Library/Keychains/SystemRootCertificates.keychain /Library/Keychains/System.keychain > /tmp/roots.pem
SSL_CERT_FILE=/tmp/roots.pem .venv/bin/python -I scripts/pull_data.py
```

## Next pieces (from the plan)

- **The alert-cone frieze** (IceCat-1, already downloaded): 348 alerts as small Cherenkov
  cones, sized by energy and filled by chance-from-space.
- **The season ribbon:** 14 bands showing the detector growing from 40 strings to 86.
