# Catching a Ghost Under the Ice: design

**Status: built 5 December 2026, at David's request ("Yes, build it"), not yet pushed.**
His four questions had no separate answers, so the build takes the design's own choices:
the title as written, six steps, an evenly drawn grid with a line saying so, and the page
first on the home page as the front door.

**What changed from the design while building:**
- **Step 3 has no string picker.** Every standard string looks the same from the side,
  so picking one taught nothing. Instead, Step 2's to-scale depth drawing shows a
  standard string and a DeepCore string side by side, with the dust layer between.
- **Step 2's drawing keeps only numbers inside it.** It is an inline SVG, narrow enough
  that its depth numbers stay at 16px on a 320px phone. What each depth means is an HTML
  list beside it (below it on a phone), so it zooms with the text.
- **Step 4 gained a check:** "what shape is this event?", one still event and three radio
  choices, with feedback for each choice by CSS `:has()`. No script.
- **Step 5's telescope maths was corrected** before anything shipped: a 1° patch covers only
  about a quarter of a typical track's half-chance area (about 4 looks), and a typical
  cascade's needs over 400.
Planned page: `site/ghost-under-the-ice.html`. Figures and numbers:
`scripts/make_explainer.py` writes `site/art/explainer-*.svg` and `site/data/explainer.json`.

This is idea C in `docs/plan.md`: the front door to the other lessons. The plan worried that
it "has the least data in it". This design fixes that with one real data set, IceCube's
12-year high-energy starting events (HESE), so the key idea, *tracks point and cascades
don't*, is shown with real events and not only with drawings.

## What the learner leaves with

1. **Describe** what a neutrino is, and why a detector has to be huge to catch one.
2. **Explain** why IceCube sits in deep Antarctic ice and not somewhere else.
3. **Read** the detector's layout: strings in a hexagonal grid, sensors down each string.
4. **Tell** a track from a cascade, and say what each is good for: a track points back to
   the sky, while a cascade keeps its energy inside the detector but points only roughly.
5. **Judge** which kind of event is worth sending a telescope after, using the real
   spread of 164 events. This leads into the Alert Desk.

## How the page works

The page uses the same shape as the other lessons: one panel per step, a "Keep this" box
in each, and a closing "Take It With You" panel (see `docs/journey-design.md`).

| Step | Title (APA title case) | What the learner does | Figure |
|---|---|---|---|
| 1 | A Particle That Passes Through You | Reads two numbers and the comparison between them | **Passing through:** dashes run straight through a hand; one in a great many stops. Motion is on, with a Pause button |
| 2 | Why a Cubic Kilometre of Ice | Follows the depth down, to scale | **Going down:** a depth column from the surface to 2,450 m, with a tall building for scale. Air bubbles shrink and vanish with depth, and the sensors start where the ice is clear |
| 3 | The Grid Seen From Above | Picks a string and sees its 60 sensors from the side | **The floor plan:** a hexagonal grid of 86 strings (78 plus 8 DeepCore), 125 m apart. Picking a string shows its column of sensors, 17 m apart. This grid is also the site's tile motif |
| 4 | Two Shapes of Light | Watches each shape light up, then names it | **Track, cascade, double cascade:** sensors light in time order. A track lights along a line, a cascade spreads as a round glow, and a tau's double cascade shows two glows. Size gives the amount of light and a number gives the time order, so colour is never the only cue |
| 5 | Which One Points Home? | Compares the spread of 55 real tracks and 109 real cascades, then chooses | **Real events, real spread:** each event's 50% region drawn as a ring on the sky. Tracks are pinpricks and cascades are wide blots. A strip below plots each event's radius on a log scale |
| 6 | Who Made This Possible | Reads; there is no task | No figure. A short table: the collaboration, the funders, the winterovers, and the Nobel Prizes this rests on (from `docs/plan.md`). It ends with "If you want to hear it from him" (StarTalk, as a link only) |
| — | Take It With You | Use It This Week · Try It From Memory · Next: the Alert Desk | — |

**Step 1 numbers:** about 100 trillion neutrinos pass through your body each second. You'd
wait about 100 years for one to interact in a person-sized detector. IceCube's answer is
size: a cubic kilometre of ice.

**Step 5 numbers.** These are this design's own calculation from the HESE release, in a
pure-Python prototype. `make_explainer.py` will repeat the calculation and test it.

| Shape | Events | Half the chance falls within (median radius) | Range | Under 2° | 10° or more |
|---|---|---|---|---|---|
| Track | 55 | 0.93° | 0.30°–10.8° | 41 | 1 |
| Cascade | 109 | 10.2° | 2.3°–45.6° | 0 | 55 |

That is about 2.7 square degrees for a typical track against about 330 for a typical
cascade, over 100 times more sky. The full Moon covers about 0.2 square degrees.

**Step 5's choice.** "A telescope can look at a patch of sky about 1° wide. Which of these
two events would you send it after?" The reveal explains why most of IceCube's real-time
alerts are tracks, and links to the Alert Desk.

**Use it this week:** a source can be loud but vague, or quiet but precise. Before you act
on a report, ask: does this point somewhere, or only say something big happened?

**Try it from memory:**
1. Why does a neutrino detector have to be so big?
2. Why deep ice and not shallow ice?
3. Which shape points back to the sky, and which one keeps its energy inside?

## Motion that explains

| Figure | Motion | What it shows |
|---|---|---|
| Passing through | Dashes pass straight through. Once per loop, one dash stops and makes a small flash | They almost never interact |
| Going down | Bubbles shrink and vanish as the eye moves down | The pressure squeezes the air out, so the deep ice is clear |
| Two shapes of light | Sensors light in time order, using the same hit-time physics as the journey's ice figure | How the shape of the light tells the event apart |
| Real events | Rings fade in, tracks first and then cascades | Seeing the difference before reading about it |

Every moving figure gets a still twin and a Pause button (`figure-pause.js`, WCAG 2.2.2).
With reduced motion, a figure shows its last frame still and fades in place. Each figure is
a dark window with no words inside. An HTML key below names every mark, and every mark has
its own shape. The floor plan works by keyboard: strings are buttons in a grid with arrow-key
movement, and each one's accessible name is "String 36, 60 sensors" or similar. The
sky figure has a table twin (event, shape, radius, energy), shown by a container query on
phones like the Singapore Math grids.

## Data

- **HESE 12-year release:** IceCube Collaboration (2023), Harvard Dataverse,
  doi:10.7910/DVN/PZNO2T, version 2 (7 September 2023). The record's licence is CC0 1.0.
  We use only `data.tab`: 164 events, 4 June 2010 to 1 August 2022. It is kept in
  `data/raw/HESE-12/`, which git ignores. The page credits the release and the method
  paper anyway.
  - **Licence note:** the release also ships a `LICENSE` file under LGPL-3. It most likely
    covers the included script (`create_fits.py`), which we don't use. The doc and the
    credits say so.
  - **What we don't do:** the release warns against using it in forward-folding spectral
    fits. We don't fit spectra; we only show each event's direction spread.
- **Direction spread:** each event carries an 8-parameter Fisher–Bingham (FB8) map,
  columns f0–f7 = θ, φ, ψ, κ, β, η, α, ρ. The order and the density
  κ ν·x + β[(γ₂·x)² − η(γ₃·x)²] come from the FB8 package's own code
  (`tianluyuan/sphere`, MIT). The paper names FB8 (arXiv:2307.13878). The script
  integrates each map on the sphere. It reports the radius of a circle with the same area
  as the 50% and 90% highest-density regions, zooming in until the grid is fine enough.
  This approach handles the asymmetric maps, where a 1/√κ shortcut would be wrong.
  - **Check at build:** the build must reproduce the release's own 50% and 90% contours
    for a few events (the method paper plots some).
- **"Track" and "cascade"** follow the release's `reconstruction` column (Track or Shower).
  That is how the reconstruction classed each event, not a certainty.
- **Energy:** the `energy` column (GeV) is the reconstructed energy left in the ice. Its
  exact definition has to be confirmed in the release notes before the page states it.

## What the sources say (checked 5 December 2026, each on its own page)

| Claim on the page | Source |
|---|---|
| 86 strings, 5,160 sensors (60 per string), 1,450–2,450 m deep, 125 m between strings in a hexagonal grid, 17 m between sensors, about a cubic kilometre | IceCube, "IceCube" science page (icecube.wisc.edu/science/icecube/); Aartsen et al., *JINST* 12, P03012 (2017), arXiv:1612.05093, §1.1.1 |
| 78 strings in the main grid; 8 DeepCore strings packed closer in the middle, for energies down to about 10 GeV | arXiv:1612.05093 §1.1.2; IceCube science page |
| Last string lowered 18 December 2010; commissioning finished in 2011 | IceCube science page; arXiv:1612.05093 §1 |
| Each sensor: a glass sphere holding a 10-inch photomultiplier tube and electronics | arXiv:1612.05093 §2.1; IceCube science page |
| IceTop on the surface: 81 stations, 162 tanks | IceCube science page; arXiv:1612.05093 §1.1.3 |
| Tracks are pointed to "typically 0.6°" (through-going muons) | arXiv:1612.05093 §1.1.1 (starting tracks are shorter, hence our ~0.9°) |
| About 100 trillion neutrinos pass through your body each second; about 100 years to see one interact in a person-sized detector | IceCube Quick Facts (icecube.wisc.edu/about-us/facts/) |
| No electric charge, nearly no mass, felt only by the weak force (and gravity); three types | IceCube FAQ and "IceCube and Neutrinos" (icecube.wisc.edu/outreach/neutrinos/) |
| The deep ice is "ultra-transparent" because pressure forced the air bubbles out; the ice above shields the detector | IceCube FAQ (icecube.wisc.edu/about-us/faq/) |
| Air bubbles turn into clear crystals (clathrates) below about 1,350 m; the ice is described in 10 m layers | Chirkin and Rongen, ICRC2025, arXiv:2507.06341 |
| "The least optically absorbent solid known" | IceCube research page (icecube.wisc.edu/science/research/) |
| Nobody knew beforehand that blue light could travel hundreds of metres through the ice (his view) | Halzen, Nobel Prize telephone interview, October 2026 (nobelprize.org) |
| Tau neutrinos leave a double cascade: one glow where the tau is made, one where it decays; seven candidates in 9.7 years | IceCube Collaboration, *PRL* 132, 151001 (2024), arXiv:2403.02516 |
| HESE directions re-made with the newest ice model (DirectFit); each event's map is an FB8 distribution | Yuan and Chirkin, ICRC2023, arXiv:2307.13878 |
| The IceCube Upgrade: five new strings in the middle, deployed in the 2025/26 austral summer | Eimer, arXiv:2609.24387 (21 September 2026, for IceCube) |

## Open checks, closed at build (5 December 2026)

- **How far light travels in the clearest ice:** no number of ours. The page gives
  Halzen's "hundreds of metres" as his own words (Nobel interview).
- **The dust layer:** 2,000–2,100 m, "not instrumented" by DeepCore because scattering and
  absorption rise there (arXiv:1612.05093 §1.1.2). The same section gives DeepCore's
  10 sensors above 2,000 m at 10 m, its lowest 50 at 7 m from 2,100 to 2,450 m, and
  strings 41–105 m apart (72 m on average); §1 says the ice is about three kilometres thick.
- **Cascade alerts:** real. GCN lists IceCube cascade alerts at about 8 a year with circles of
  2–20° in radius; Gold and Bronze are track alerts at 0.25–0.75° (gcn.nasa.gov/missions/icecube,
  read 5 December 2026). They began in 2020 (Sommani and Yuan, ICRC2025, arXiv:2507.06957,
  from its abstract only).
- **The Upgrade:** left off the page. The status paper says five strings; news stories say six.
- **The energy column:** the release calls it "the most-probable visible energy". It gives no
  unit. The values run from about 19,700 to 4.8 million, which only make sense as GeV
  (HESE events run from tens of TeV to a few PeV), so the page divides by 1,000 and shows
  TeV as "Energy seen". Confirm with IceCube if the page is ever cited for energies.
- **The real string positions:** not public in any release used here; the grid is drawn
  evenly and says so.

## Limits the page states

- The grid is drawn evenly; the real one is slightly irregular.
- Each ring is the release's own best map for that event, and it rests on a model of the ice.
- HESE events start inside the detector, so they are a different sample from the
  through-going tracks behind most alerts.
- "Track" and "cascade" are how the reconstruction classed each event.

## UX and design checks, planned

- **Principles:** hierarchy (one idea per panel, Keep this), context (the front door links
  to all three lessons), user control (pause, reveal, string picker), accessibility (below),
  and wellbeing (no counters, timers or scores).
- **Mayer:** segmenting (one panel per step), signaling (Keep this), and coherence (step 6
  is short and has no task).
- **Access:** WCAG 2.2 AA, with contrast checked by `tools/contrast.mjs` in both themes.
  Pause buttons; the string picker works by keyboard and has visible focus; every figure has
  a text key and a table twin. Text is 17px, targets are 44px, and the page reflows at
  320px and works at 200% text.
- **Budapest:** the hexagonal floor plan is the Zsolnay-tile thread from `docs/theme.md`.
  Figures are dark windows with Cherenkov blue and aurora light, and the lesson text stays
  calm.
- **Privacy:** no third-party requests and the same strict Content Security Policy; the
  StarTalk link is a plain link.

## Questions for David

1. **Title:** "Catching a Ghost Under the Ice", or another?
2. **Six steps,** with step 5 (real events) as the heart. Is that the right size?
3. **The even grid:** is drawing it evenly, with a line saying so, all right? The other way
   is to ask IceCube for the real positions.
4. **Where it sits:** should it be first on the home page, as the front door, ahead of the
   three lessons?
