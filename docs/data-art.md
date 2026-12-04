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

## Second piece: the alert frieze (4 December 2026)

**What it is:** all 348 IceCat-1 alert tracks (14 May 2011 to 14 October 2023), each drawn
as a cone of light, in a dark band below the specimen's panels. Made by
`scripts/make_alert_frieze.py`, which writes the SVG straight into `theme/specimen.html`
between the `frieze` markers. To change it, edit the script, not that block.

**How each alert is drawn:**

| What you see | What it means |
|---|---|
| Position across | When the alert happened |
| Position up and down | Where in the sky it came from, north at the top (by the sine of declination, so equal areas get equal space) |
| Size | Energy, on a log scale |
| How full the cone is | The chance it came from space. Each cone is filled from its base up to that chance, so a half-full cone is a 50% chance |
| Gold outline and a diamond at the tip | A Gold alert |
| Bronze outline and a ring at the tip | A Bronze alert |

The shape carries the alert type, so it never depends on colour alone. Every cone has the
same shape, because light leaves a muon at about 41° in ice.

**What it shows (from the data):**
- There are 126 Gold and 222 Bronze alerts. Half of all alerts had a chance of 41% or less.
- The most energetic alert, IC171108A (about 20,000 TeV), had only an 18% chance:
  **more energy doesn't mean more likely.**
- The circled cone is IC170922A (63%), the 2017 alert that led telescopes to the blazar
  TXS 0506+056.

**Accessibility and layout:**
- The frieze is drawn twice: one row for wide screens, and three rows (2011–14, 2015–18,
  2019–23) when it's narrow. A container query swaps them, so nothing scrolls sideways at
  320px.
- Year labels reach at least 12.8px on screen at the narrowest width each version is used.
- Each SVG has a title and a description that carry the same information as the picture.
- The numbers by year are one click away, in "The numbers behind the frieze." There they
  appear as a table and as a stacked list.
- New frame tokens (`--frame-gold`, `--frame-bronze`, `--frame-cherenkov`, `--frame-line`)
  are in the contrast check. All pass. `--frame-line` is a faint guide at 2.29:1 and never
  the only cue.
- The numbers are saved in `theme/art/alert-frieze.json`.

## Third piece: the season ribbon (4 December 2026)

**What it is:** fourteen years of IceCube as one woven ribbon, below the frieze. Made by
`scripts/make_season_ribbon.py`, which writes the images to `theme/art/` and the labelled
SVG into `theme/specimen.html` between the `ribbon` markers.

**How it's drawn:**

| What you see | What it means |
|---|---|
| Along the ribbon | Time, 6 April 2008 to 23 May 2022, in 1,600 columns of about 3.2 days each |
| The ribbon's width | How many strings were running: 40, 59, 79, then all 86 from May 2011. The ribbon widens as the detector was built |
| Across the ribbon | Muon energy, from 10² to 10⁷ GeV, on a log scale |
| Brightness | Events per day of detector running, in that column and energy band |

- **Columns with no good running time are dark,** so a gap shows as a gap, not as quiet
  sky.
- **Running time is measured exactly.** It comes from the good-run lists, with each run
  split across the columns it spans.

**What it shows (from the data):**
- **The detector grew:**
  - 98 events a day with 40 strings (2008);
  - 303 with 59;
  - 326 with 79;
  - about 355 to 360 a day once all 86 were running.
- **The selection changed.** The first two seasons kept fewer, more energetic events.
  Their median muon energy is about 10^4.9 GeV, against about 10^3.1 GeV from 2010 on. So
  their weave sits higher and splits in two.
- **What we looked for and left out:**
  - The atmospheric muon rate is known to rise and fall with the Antarctic seasons. In
    this selection there's no clean yearly wave. There's a December dip of about 8% in
    both halves of the sky, which we can't explain. The caption claims neither.
  - Most IC86 seasons overlap the next by 14 to 26 days in the published dates. They
    share no runs. The ribbon simply adds each event at its own time, so nothing is
    counted twice.

**Accessibility and layout:**
- The ribbon is drawn twice: wide for wide screens, and tall (time running down) for
  phones. A container query swaps them.
- Each SVG has a title and a description.
- "The numbers behind the ribbon" gives a table and a list by season: strings, dates,
  events, days running and events per day.
- Labels reach at least 12.8px on screen.
- Checked at 1440px and 320px.

## Next pieces (from the plan)

- Data-art ideas still open: the detector as tilework (all 5,160 sensors from above), for
  the explainer page.
