# IceCube Neutrino Data (a learning prototype)

A learning project by David Petry (started 4 December 2026). It uses the IceCube
Neutrino Observatory's public data to teach one habit: **a detection is a probability,
not a fact.**

IceCube is a cubic kilometer of Antarctic ice watched by light sensors. Most of what it
sees comes from cosmic rays hitting our own air; only a few events come from deep space.

The Nobel Prize in Physics 2026 went to Francis Halzen, IceCube's principal investigator,
for IceCube and the discovery of high-energy neutrinos from space. He credits the
collaboration of about 450 scientists at 58 institutions in 14 countries. See
`docs/plan.md` for the sources and the earlier neutrino prizes this work stands on.

**Status: public prototype.**
- **Live (prototype):** https://davidpetry-cloud.github.io/IceCube-Neutrino-Data/
- **En español:** https://davidpetry-cloud.github.io/IceCube-Neutrino-Data/es/ (every page, in neutral Latin American Spanish)
- What exists: a plan, a theme with self-hosted fonts, three pieces of data art, a drawing of the Cherenkov shockwave, the front door, "Catching a Ghost Under the Ice" (what a neutrino is, why ice, the grid of strings, and why tracks point when cascades don't, shown with IceCube's 164 high-energy starting events), the first lesson, "Real Sky or Shuffled Sky?", "A Neutrino's Journey", an animated explainer of where cosmic neutrinos start and how they reach the ice (with a to-scale moving picture of the muon's cone of light), and "The Alert Desk", a lesson on what an alert's chance of being made in deep space means, why those neutrinos matter, and one real alert followed in three parts. Every lesson step is one panel ending in a "Keep this" line, and every moving figure has a Pause button
- This project is not affiliated with or endorsed by the IceCube Collaboration, the NSF or
  UW–Madison.
- The data is IceCube's, released as CC0.

## What's here

| Path | What it holds |
|---|---|
| `docs/plan.md` | What IceCube publishes and under what terms (checked 4 December 2026), three project ideas, and open questions |
| `docs/theme.md` | The "Light Under The Ice" theme: colours, type, layout, contrast results |
| `docs/data-art.md` | How the data art is made, and what it does and doesn't show |
| `docs/explainer-design.md`, `docs/journey-design.md`, `docs/idea-a-design.md`, `docs/idea-b-design.md` | Each lesson's design: objectives, steps, figures, checked sources and limits |
| `theme/` | Tokens, base styles, self-hosted OFL fonts (`theme/fonts/`), ornaments, the data art, and `specimen.html`, which shows both themes |
| `scripts/` | `pull_data.py` (downloads the CC0 data, checks checksums), `make_sky_art.py`, `make_alert_frieze.py`, `make_season_ribbon.py`, `make_shockwave.py`, and one script per lesson: `make_explainer.py`, `make_idea_a.py`, `make_journey.py`, `make_idea_b.py` |
| `site/for-teachers.html`, `site/student-handout.html` | The teacher pack: a two-period plan for ages 15 to 18 with standards, timings and answer keys, and a printable student handout |
| `site/` | The four lessons, their figures (`site/art/`, each moving figure with a `-still` twin), `figure-pause.js`, `choice-announce.js` and `alert-desk.js` (each reads its words from the page's `lang`, in English or Spanish) |
| `es/` | The Spanish site: the front door (`es/index.html`) and the six pages of `site/` (`es/site/`), in Spanish. The theme specimen stays in English. They share the English pages' styles, scripts, fonts and art. The generator scripts write their blocks in both languages |
| `tools/contrast.mjs` | Contrast check for every colour pairing, in both themes |

## The data art

- **The sky of IceTracks-DR2:** all 1,643,355 track events from 2008 to 2022, each drawn
  as wide as its uncertainty.
- **The alert frieze:** all 348 IceCat-1 alerts as cones of light. Each is filled up to its
  chance of being made in deep space.
- **The season ribbon:** fourteen years as one woven ribbon. It widens as the detector grew
  from 40 strings to 86.

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -I scripts/pull_data.py        # about 213 MB into data/raw/ (not in git)
.venv/bin/python -I scripts/make_sky_art.py
.venv/bin/python -I scripts/make_alert_frieze.py
.venv/bin/python -I scripts/make_season_ribbon.py
.venv/bin/python -I scripts/make_explainer.py   # needs data/raw/HESE-12/data.tab (doi:10.7910/DVN/PZNO2T, CC0)
node tools/contrast.mjs
```

Serve `theme/` over http to view `specimen.html` (CSS masks don't load from `file://`).

The generator scripts fill both `site/…` and `es/site/…`, so a rebuild keeps the Spanish. When you change
an English sentence in a page or script, change its Spanish twin too.

## Licenses

| What | License | Where |
|---|---|---|
| Code | MIT | [LICENSE](LICENSE) |
| Words and drawings | CC BY 4.0 | [LICENSE-CONTENT.md](LICENSE-CONTENT.md) |
| IceCube's data (IceTracks-DR2, IceCat-1, HESE 12-year) | CC0 1.0 | [NOTICE.md](NOTICE.md) |
| Three photos in `site/photos/` | IceCube's gallery terms: noncommercial, with credit | [NOTICE.md](NOTICE.md) |
