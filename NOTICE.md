# Notices and credits

*IceCube Neutrino Data* (a learning prototype): copyright (c) 2026 David Petry.
- Code: MIT License ([LICENSE](LICENSE)).
- Words and drawings: CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).

## Thanks

**The spark.** This project began with an episode-sized nudge from **Neil deGrasse Tyson**
and **Chuck Nice** (known around here as Chuck NiceCube) on *StarTalk*. They make the
universe so much fun to talk about that I went looking for ghost particles under the
South Pole. Thank you both for the inspiration. *StarTalk* isn't affiliated with or
endorsing this project: the curiosity is theirs, the mistakes are mine.

## Not affiliated

This project is not affiliated with or endorsed by the IceCube Collaboration, the IceCube
Neutrino Observatory, the National Science Foundation or the University of
Wisconsin–Madison. "IceCube" is used only to name the source of the data. The project
uses no IceCube logos or text. It shows three photographs from IceCube's gallery, under
IceCube's own terms (below).

## Data (CC0 1.0, from the IceCube Collaboration, via Harvard Dataverse)

- **IceTracks-DR2:** IceCube Collaboration (R. Abbasi et al.), *IceCube Second Track
  Data Release IceTracks-DR2: Data from 2008–2022 for Neutrino Source Searches*,
  arXiv:2605.19040.
  - Data: https://doi.org/10.7910/DVN/MMIIZA (version 3.1).
- **IceCat-1:** IceCube Collaboration (R. Abbasi et al.), *IceCat-1: The IceCube Event
  Catalog of Alert Tracks*, ApJS 269, 25 (2023), arXiv:2304.01174.
  - Data: https://doi.org/10.7910/DVN/SCRUCD (version 4.0).
- **HESE 12-year release:** IceCube Collaboration, *IceCube HESE 12-year data release*,
  with directions from T. Yuan and D. Chirkin, ICRC2023 (PoS 1030), arXiv:2307.13878.
  - Data: https://doi.org/10.7910/DVN/PZNO2T (version 2), file `data.tab` only, saved by
    hand into `data/raw/HESE-12/` on 5 December 2026. The record is CC0 1.0. The release
    also ships an LGPL-3 `LICENSE` file, most likely for its fitting script, which this
    project doesn't use.
- **FB8 code (MIT):** the order and meaning of each HESE event's eight direction numbers
  were read from https://github.com/tianluyuan/sphere (MIT, (c) 2019 Tianlu Yuan and
  2021 Eric Daniël Fraenkel). `scripts/make_explainer.py` reimplements the density in its
  own code; no code from that package is copied here.

The exact versions and file checksums used are recorded in `data/raw/SOURCES.json` when
`scripts/pull_data.py` runs.

## Photographs (IceCube's gallery terms, not CC BY)

Three photos on the front page come from IceCube's Detector gallery,
https://icecube.wisc.edu/gallery/detector/, used under its terms,
https://icecube.wisc.edu/press-guidelines/ (read 4 December 2026):
- personal, educational, informational and nonprofit or noncommercial use only;
- the credit from each photo's caption must go with it;
- permission to use them doesn't mean IceCube endorses this site;
- works using them, original or adapted, should be released under the same conditions.

So these photos are **not** covered by this project's CC BY 4.0 license. Anyone reusing
them follows IceCube's terms.

| File in `site/photos/` | Gallery title | Credit |
|---|---|---|
| `lab-800.webp`, `lab-1600.webp` | The IceCube Lab under the stars – 2013 | Felipe Pedreros, IceCube/NSF |
| `sensor-down-hole-800.webp`, `sensor-down-hole-1600.webp` | Inside an IceCube string | Mark Krasberg, IceCube/NSF |
| `last-sensor-800.webp`, `last-sensor-1600.webp` | The last DOM | Robert Schwarz, NSF |

What was changed: each was resized to 800 and 1600 pixels wide and saved as WebP, with the
camera metadata dropped. The page shows them cropped to 3:2. Captions are written in this
project's own words from the facts in IceCube's captions.

## Fonts (SIL Open Font License 1.1)

In `theme/fonts/`, each with its license text:
- Bodoni Moda, copyright 2020 The Bodoni Moda Project Authors (`OFL-BodoniModa.txt`).
- Atkinson Hyperlegible Next, copyright 2020–2024 The Atkinson Hyperlegible Next Project
  Authors (`OFL-AtkinsonHyperlegibleNext.txt`).
- Atkinson Hyperlegible Mono, copyright 2020–2024 The Atkinson Hyperlegible Mono Project
  Authors (`OFL-AtkinsonHyperlegibleMono.txt`).

Downloaded on 4 December 2026 from Google's font repository on GitHub (`ofl/bodonimoda`,
`ofl/atkinsonhyperlegiblenext`, `ofl/atkinsonhyperlegiblemono`). They were subset to Latin
and converted to WOFF2 with fontTools; the fonts' own names are kept, since no Reserved
Font Name is declared. The OFL lets them be bundled and served with this site; they may
not be sold on their own.

## Tools used to make the art (not included)

`scripts/make_sky_art.py` uses NumPy (BSD 3-Clause) and Pillow (MIT-CMU), and `cwebp`
(BSD). They are installed separately and not distributed with this project.

## Not legal advice

These licenses match David's other projects (MIT for code, CC BY 4.0 for content) and
IceCube's own choice for its data (CC0). An adopter should have its own counsel check them.
