# Idea A: "Real sky or shuffled sky?" — design for David's OK

**Status: approved by David and built, 4 December 2026** (`site/real-or-shuffled.html`, made by `scripts/make_idea_a.py`). The page counts events in square patches 2° across, not 1° circles, so its numbers differ from the table below (NGC 1068: 336 against about 276; TXS 0506+056: 304 against about 294, reached by 276 of 1,000 shuffles). The conclusions are the same. The page's numbers are in `site/data/idea-a.json`.

**Original status: proposed, 4 December 2026.** David chose idea A on
4 December 2026. This page sets out what it teaches, what the data says, and how the page
would work. It goes no further until he approves it.

## What the learner leaves with (objectives first)

Each objective has a verb you can watch someone do.

1. **Tell apart** a spot named before looking from a spot found by looking everywhere,
   and say which one deserves more trust.
2. **Explain** in plain words what "how often would chance alone make this?" means, using
   shuffled skies.
3. **Describe** why one bright spot on a map isn't a discovery (the look-elsewhere effect).
4. **Apply** the habit to a claim outside physics: "Where did they decide to look, and
   when?"

## What the data says (checked 4 December 2026, from all 1,643,355 DR2 events)

These numbers come from `scripts/probe_idea_a.py` and `scripts/probe_idea_a_lee.py`, not yet from the page's own build script. The build
script will recompute them, and the page will quote only what it computes.

**A shuffled sky** keeps every event's declination and gives it a random right ascension.
That's how IceCube builds a sky with no sources in it. Over 14 years the Earth's turning
spreads the detector evenly in right ascension, so a shuffled sky is a fair "chance only"
sky.

| Test | Real sky | Shuffled skies | What it means |
|---|---|---|---|
| Events within 1° of NGC 1068 | 278 | 217 on average, give or take 15 | None of 1,000 shuffles reached 278 |
| Events within 1° of TXS 0506+056 | 242 | 230, give or take 15 | About 1 shuffle in 4 does as well |
| The brightest spot anywhere on the sky | about 4.8 in our brightness score, at Dec +41°, RA 29°: no known source | The brightest spot on each shuffled sky: 4.3 to 5.8 | Half of 60 shuffled skies beat the real one |
| NGC 1068's spot, in the same score | 3.2 | Every one of 60 shuffled skies has a brighter spot somewhere | Brightness alone wouldn't pick it out |

So the page's lesson is in the data itself:
- **Looking where you said beforehand,** NGC 1068 stands out from chance.
- **Looking everywhere,** the real sky's brightest spot is no brighter than chance makes.

**Honest limits, said on the page:**
- **NGC 1068 isn't an independent test here.** IceCube named it in 2022 from data that
  overlaps this release. We're checking a known claim, not making a new one.
- **Our count is simpler than IceCube's method.** IceCube weighs each event by its energy
  and its uncertainty. We only count events in a circle. The page says "a simple count,"
  and never quotes a sigma as if it were IceCube's result.
- **TXS 0506+056** was found from one alert plus a burst of events in 2014–15. A 14-year
  count around it doesn't show that, and the page says why.
- The Nobel Committee calls the NGC 1068 evidence "not robust enough" yet. The page says
  "evidence," never "found."

## How the page works (concrete → pictorial → abstract)

**Concrete: "Which sky is real?"**
- Two sky maps of the same events, side by side: one real, one shuffled. They're labelled
  "Sky 1" and "Sky 2." The real one's position changes between rounds and doesn't follow a
  pattern.
- The learner picks one and gets told the answer. They do three rounds.
- Expected result: they can't tell. That's the point, and the page says so kindly: "Nobody
  can, by eye."
- The shuffled skies are made ahead of time with a fixed seed and published as images, so
  the page has no randomness and makes no live calls.

**Pictorial: "Name it first, or look everywhere"**
- **Step 1:** the learner chooses where to look before seeing anything. The choice is
  NGC 1068, TXS 0506+056, or "anywhere: show me the brightest spot."
- **Step 2:** a counter shows the real count in that circle, against a strip of 1,000
  shuffled counts (a dot plot, no bars), with the real count marked.
- With "anywhere," the strip compares the real sky's brightest spot with each shuffled
  sky's brightest spot. The real one sits in the middle of the pile.
- Each figure is drawn twice: as SVG and as a table, the house rule for 320px.

**Abstract: three ideas in plain words**
- **Background:** what you'd see if nothing were there.
- **Significance:** "How often would chance alone make something this bright?" It's a
  fraction of shuffled skies, not a feeling.
- **Look-elsewhere:** search enough places and something will look special. That's why
  physicists say where they'll look before they look, or pay for every extra place.
- **Use it this week:** one everyday claim to try it on (a "hot streak," a cluster of
  cases on a map, a stock that "always" rises in December). Ask: did they choose the place
  first?

**Who made this possible:** a short credit for the IceCube Collaboration and the 2026
Nobel Prize, from `docs/plan.md`, with the no-endorsement line.

## Build plan (after OK)

1. `scripts/make_shuffled_skies.py`: from the raw events, write the counts the page needs
   to `site/data/idea-a.json` (small, CC0) and the sky images (real plus a few seeded
   shuffles), in the sky art's style. It records the seed and the numbers above.
2. `site/real-or-shuffled.html` with its CSS and one small script file (no inline code, the
   same CSP as the specimen). It works without JavaScript as a plain page with the answers
   shown.
3. Checks:
   - contrast in both themes;
   - 320px and 1440px;
   - keyboard and focus;
   - text at 200%;
   - reduced motion;
   - a readability check like the course's.
4. Then show David before anything is public.

## Questions for David

1. **Objectives:** are these four right?
2. **The fourth objective's examples:** keep them everyday (streaks, maps, stocks), or tie
   them to AI claims, as in the literacy course?
3. **Audience:** general adults, as in the plan, or students too?

## Model note

The shuffle tool and its figures are a new interactive tool. Building them is worth a
higher effort setting, or Fable.
