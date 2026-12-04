# Notices and credits

*IceCube Neutrino Data* (a learning prototype): copyright (c) 2026 David Petry.
- Code: MIT License ([LICENSE](LICENSE)).
- Words and drawings: CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).

## Not affiliated

This project is not affiliated with or endorsed by the IceCube Collaboration, the IceCube
Neutrino Observatory, the National Science Foundation or the University of
Wisconsin–Madison. "IceCube" is used only to name the source of the data. The project
uses no IceCube logos, photographs or text.

## Data (CC0 1.0, from the IceCube Collaboration, via Harvard Dataverse)

- **IceTracks-DR2:** IceCube Collaboration (R. Abbasi et al.), *IceCube Second Track
  Data Release IceTracks-DR2: Data from 2008–2022 for Neutrino Source Searches*,
  arXiv:2605.19040.
  - Data: https://doi.org/10.7910/DVN/MMIIZA (version 3.1).
- **IceCat-1:** IceCube Collaboration (R. Abbasi et al.), *IceCat-1: The IceCube Event
  Catalog of Alert Tracks*, ApJS 269, 25 (2023), arXiv:2304.01174.
  - Data: https://doi.org/10.7910/DVN/SCRUCD (version 4.0).

The exact versions and file checksums used are recorded in `data/raw/SOURCES.json` when
`scripts/pull_data.py` runs.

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
