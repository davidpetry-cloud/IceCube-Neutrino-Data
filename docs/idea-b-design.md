# Idea B: "The alert desk" — design for David's OK

**Status: built 4 December 2026** (`site/alert-desk.html`, `site/alert-desk.js`,
`scripts/make_idea_b.py`, `site/data/idea-b.json`). David chose idea B on 4 December 2026 and
asked to build it without answering the questions below, so the defaults were used: the four
objectives as written, twelve cards and four picks, and the live 261123A story, re-checked on
4 December 2026 (nine circulars). **Re-check the circulars before each publish.**

## What the learner leaves with (objectives first)

1. **Explain** what an alert's "chance it was made in deep space" describes: alerts *like this
   one*, not this one event.
2. **Estimate** how many alerts in a group came from space, by adding up their chances.
3. **Describe** two things the chance depends on: where in the sky the alert came from, and
   an assumption about how bright cosmic neutrinos are at each energy.
4. **Judge** whether something telescopes find near an alert is evidence, using a real
   follow-up from November 2026.

## What the sources say (checked 4 December 2026)

**From the IceCat-1 paper** (IceCube Collaboration, *ApJS* 269, 25, 2023; arXiv:2304.01174,
read in its own text):
- **Signalness** is the expected share of signal among all events at that energy and
  declination: N_signal / (N_signal + N_background), from simulations. It's a property of
  the *kind* of alert, not a verdict on one event.
- It "assigns a probability of being an astrophysical neutrino to each alert event, assuming
  the same E^−2.19 astrophysical neutrino spectrum." So a different assumption gives a
  different number.
- **Gold** alerts are 50% astrophysical and **Bronze** 30%, on average.
- **False alarm rate:** "the annual rate of background events in IceCube with a direction and
  energy similar to the issued alert."

**From the IceCat-1 table** (348 alerts, 14 May 2011 to 14 October 2023, CC0):

| Fact | Value |
|---|---|
| Add up every alert's chance | about **156 from space, 192 from our air**. Nobody can say which ones |
| Gold alerts | 126, average chance 59% |
| Bronze alerts | 222, average chance 37% |
| Alerts at 90% or more | 8 |
| The most energetic alert (IC171108A, about 20,000 TeV) | an 18% chance |
| Energy and chance | only loosely related (correlation 0.29) |
| By sky (median chance) | south 26%, around the equator 40%, far north 49% |
| Alerts at 40–60% | 125. About 61 of them are expected from space |

**The follow-up story, IceCube-261123A** (GCN Circulars, read 4 December 2026):
- **Circular 46345, 23 November 2026:** a Bronze track, "a moderate probability of being of
  astrophysical origin". Its false alarm rate is 1.2 a year. The 90% region is about 3° across,
  near RA 320°, Dec +25°. No known gamma-ray source is in it.
- **Circular 46370:** ZTF covered 83% of the region and found one candidate, AT 2026ahvn. It
  said a supernova of a certain kind would be "a promising neutrino counterpart".
- **Circular 46386:** a first spectrum. It said "type I SN", but couldn't settle which kind.
- **Circular 46398, 2 December 2026:** a second spectrum. A Type Ia supernova, "therefore
  unrelated to the neutrino."
- **Circular 46402, 4 December 2026 (today):** Fermi-LAT found no catalogued gamma-ray source
  in the region and no significant new emission at the best-fit position. But in 18 years of
  integrated data it found a new 6.0σ excess, Fermi J2125.5+2439, 0.85° from the best
  direction; its likely counterpart is the flat-spectrum radio source CRATES J2125+2442. It
  was not detected in the day or month before the alert. **The story is still open.**
- Also read at build time: 46346 (GRB 261123A, a gamma-ray burst more than 30° away that
  shares the date-name only), 46358 (MASTER robotic telescopes began within hours), 46367
  (IceCube: no further tracks within ±500 s), 46392 (Einstein Probe: no X-rays from
  AT 2026ahvn).

**How we use them:** the GCN pages state no license. So the page tells the story in its own
words, with each circular linked and numbered. It copies no maps or text. A note says it was
checked on 4 December 2026 and may have moved on.

## How the page works (concrete → pictorial → abstract)

**Concrete: "Your shift at the alert desk"**
- Twelve real IceCat-1 alerts arrive as cards. Each card shows:
  - the date;
  - Gold or Bronze, with a shape and a word, never colour alone;
  - the energy and the sky region;
  - the chance it came from space, drawn as a hexagon filled to that level.

  The twelve are chosen to cover a range of chances, in a mixed order with no pattern.
- **The task:** the telescopes have time for four follow-ups. Pick the four to send.
- **The tally:** adds up the chances of the four you picked: "you can expect about 2.6 of
  these to be from space". The chance that *all four* are from space is also shown, and it's
  small. It updates as you pick (a small script); without JavaScript, the numbers sit on each
  card and the page explains how to add them.
- **The surprise:** the most energetic card is one of the least likely.

**Pictorial: "348 alerts, about 156 from space"**
- All 348 alerts as small hexagons, each filled to its chance, sorted into five bands from
  low to high.
- Each band shows its count and its expected number from space: "125 alerts here; about 61
  from space."
- The filled parts are each alert's own chance, not a label. The caption says so: no alert
  can be marked "real".
- **A second view, by sky:** the same alerts split south, equator and north, with each part's
  median chance, to show that where it came from matters.
- Both views are drawn twice: as SVG, and as a table plus list for 320px.

**Abstract: three ideas**
- **A chance describes a kind of event.** "40%" means that about 40 in 100 alerts like this
  come from space. It doesn't mean this one is 40% from space.
- **Chances rest on assumptions.** This one assumes how bright cosmic neutrinos are at each
  energy (E^−2.19). Change the assumption and the number changes.
- **Finding something isn't proof.** A telescope will often find *something* in a region
  3° across. Ask whether it's the right kind of thing, and whether it would be there anyway.
  The 261123A story is the worked example, ending with today's open question.
- **Use it this week:** a forecast's "60% chance of rain", a medical test's result, or an AI
  tool's "90% confident". Ask: 60% of *what*, and assuming what?

**Credits:** the IceCube Collaboration, the telescope teams named in the circulars, and the
GCN at NASA. The no-endorsement line stays.

## Motion that explains (David, 4 December 2026)

David liked the drifting dashes on the shockwave, which show which way the neutrino travels,
and asked for more motion like it. Every motion here means something, plays gently and
only where it helps.
- **When the device asks for reduced motion,** each one becomes a fade or a still picture.
  The information is always there without the motion.

| Where | Motion | What it shows |
|---|---|---|
| Each alert card | A dashed path drifts in from the edge to the card's patch of sky | Where the neutrino came from. Like the shockwave, dashes mean "no light of its own" |
| Each card's hexagon | Fills once, like a glass, up to the alert's chance | The chance as a level, read at a glance |
| Picking a card | A short dashed thread flows from the card to the tally | Picked chances being added together |
| 348 alerts | The hexagons settle into their five bands, then into south, equator and north | Sorting by chance, then by where in the sky. A plain fade with reduced motion |
| The 261123A story | A dashed thread runs from the alert to each follow-up, one step at a time, at the learner's pace | How a follow-up unfolds over days. Each step waits for a click, with no autoplay |

**For idea A as well,** a small "how a shuffle works" figure: a dozen events slide sideways
along their own band of sky to new places, then settle. Sliding sideways *is* the shuffle:
each event keeps its height and changes only its place around the sky. With reduced motion,
the figure shows before and after side by side.

## Build plan (after OK)

1. `scripts/make_idea_b.py` reads IceCat-1 and writes `site/data/idea-b.json` and the
   generated blocks of `site/alert-desk.html`: the cards, the hexagon bands and the tables.
2. One small script for the tally, which only adds numbers on the page and sends nothing.
3. The same checks as idea A:
   - contrast in both themes;
   - 320px and 1440px;
   - text at 200%;
   - keyboard and focus;
   - reduced motion;
   - a readability check.
4. A link from the front page and from the end of idea A.
5. Show you before pushing. The site is public, so a push publishes it.

## Questions for David

1. **Objectives:** are these four right?
2. **The live story:** keep IceCube-261123A as the worked example, even though it's still
   unfolding (re-checked before each publish)? Or use a settled one, such as IC170922A and
   TXS 0506+056 in 2017?
3. **Twelve cards and four picks:** is that the right size for a 15-minute lesson?

## One Panel per Step (4 December 2026)

David asked for steps a reader can take in as wholes, not small bits, for pattern recognition,
learnability and enjoyment while scrolling. Every lesson page now repeats one shape:

- each step is one panel (card surface, a cherenkov top line, lift);
- a badge above the title: a small hexagon and "Step N";
- the step's work, then a **Keep this** box (aurora edge, on `--card-sunk`) with its one idea;
- one closing panel, "Take It With You" (aurora top line, badge "Your turn"), holding
  "Use It This Week", "Try It From Memory" and "Next";
- sources stay quiet, outside any panel.

Grounding: Gestalt common region; Mayer's segmenting and signaling principles; Nielsen's
learnability. New pages follow the same shape.

On the Alert Desk, Step 3 tells IceCube-261123A in three parts (the alert; the search,
25 to 30 November; the answer so far, 2 to 4 December), each with one "Is it evidence?"
question, instead of six small dated steps.

## The chance's name (4 December 2026)

David found "chance it came from space" vague: in a sense everything came from space, and
the neutrinos made in our air start with a cosmic ray from space. What the number measures is
where the neutrino was *made*. We weighed "recently arrived from space" (no: deep-space
neutrinos are the old ones, and air-made ones arrive milliseconds after they're made) and
"trackable to deep space" (no: every alert has a direction, and most deep-space neutrinos
still can't be traced to a source). David chose **"made in deep space"**, against "made in
our air". Step 1 says once, in plain words, what the two mean. IceCube's own term is
*signalness*; the physics terms are astrophysical and atmospheric.

David also asked (4 December 2026) that the page say why these neutrinos are worth observing,
and that they can be traced back. Step 1's box now has three parts: what the chance means;
why those few matter (a neutrino goes straight, so one made in deep space points back to where
it was made, and can lead telescopes to where the most energetic cosmic rays are made, open
since cosmic rays were found in 1912); and why the rush (the direction is a patch of sky, so
telescopes must look while a source is still bright). "Try It From Memory" asks it back.

David then added (4 December 2026): "they travel through the earth to get to the detector,
that means something." A fourth part, "Through the whole Earth": 274 of 348 alerts came from
north of the sky's equator, so up through the Earth at the South Pole; half crossed more than
2,800 km of rock (the middle value is 2,866 km), the longest about 12,700 km (chord 2R sin Dec, computed in
make_idea_b.py, `through_earth` in idea-b.json). Crossing the Earth shows the track was made
by a neutrino and that its path stayed straight; it doesn't show where the neutrino was made,
since air-made neutrinos from the far side come through too.

Then (David, 4 December 2026): "I forgot about the energy." Step 1 now gives a one-line
definition, then "Why These Neutrinos Matter" as four short cards: a straight line home;
through the whole Earth; energy beyond any machine (typical alert about 150 TeV, over ten
times CERN's 13.6 TeV, "the highest energy ever reached in a Lab"); and too much for the
Earth (of 12 alerts above 1,000 TeV, 3 came up through it; IceCube, Nature 551, 596, 2017,
doi:10.1038/nature24459, checked on Crossref). By energy, the middle chance is 34% below
150 TeV, 51% at 150–300, 81% at 300–1,000 and 28% above 1,000 TeV (`energy_bands` in
idea-b.json). That explains Step 1's surprise: IC171108A, 20,310 TeV, came from Dec −20.7°,
down through the air, at 18%.
