# A neutrino's journey: design

**Status: built 4 December 2026, at David's request ("build the neutrino journey first").**
Page: `site/neutrino-journey.html`. Figures: `scripts/make_journey.py` writes `site/art/journey-*.svg`.

## What the learner leaves with

1. **Describe** how a neutrino from space is made: a cosmic ray hits gas or light, and the
   neutrino is born together with a gamma ray.
2. **Explain** why a neutrino points back to where it was made, when a cosmic ray doesn't.
3. **Estimate** how long ago a neutrino set out, from how far away its source is.
4. **Explain** why most neutrinos IceCube catches were made in our own air.

## What the sources say (checked 4 December 2026, each read on its own page)

| Claim on the page | Source |
|---|---|
| NGC 1068: an excess of about 79 neutrinos at 4.2σ; the neutrino flux is at least ten times the possible TeV gamma-ray flux | IceCube Collaboration, *Science* 378, 538 (2022), arXiv:2211.09972 (abstract) |
| NGC 1068 is about 47 million light-years away; gamma rays are absorbed in a dense region near the core | Uppsala University press release, 8 November 2022 (quoting IceCube's Chad Finley and Hans Niederhausen) |
| TXS 0506+056: a 290 TeV neutrino on 22 September 2017 matched a flaring blazar; "suggests that blazars may be a source" | IceCube et al., *Science* 361, eaat1378 (2018), arXiv:1807.08816 (abstract) |
| TXS 0506+056 is about 4 billion light-years away; the neutrino travelled about 3.7 billion years | NSF and NASA stories on the 2018 result |
| The Milky Way: emission from the Galactic plane at 5.7σ, 12 years of data, all three flavours | IceCube Collaboration, arXiv:2607.25966 (submitted 28 July 2026; a preprint, not yet reviewed) |
| Cosmic rays hitting interstellar gas make pions, which decay into neutrinos and gamma rays; cosmic rays are bent by magnetic fields, so they don't point back | IceCube Galactic-plane papers (arXiv:2307.04427) and their introductions |
| The three kinds of neutrino arrive mixed about evenly: 0.30 : 0.37 : 0.33 | IceCube Collaboration, arXiv:2510.24957 (submitted 28 October 2025) |
| Where they start, pion decay gives about 1 : 2 : 0 (electron : muon : tau) | Learned and Pakvasa, *Astroparticle Physics* 3, 267 (1995), doi:10.1016/0927-6505(94)00043-3 (the original; the 2025 measurement shows the arriving mix) |
| Above about 40 TeV, the Earth starts to absorb neutrinos; IceCube measured it with 10,784 upward muons | IceCube Collaboration, *Nature* 551, 596 (2017), arXiv:1711.08119 |
| Most events are background from cosmic rays hitting our air | IceCat-1 and IceTracks-DR2 papers; this site's "Real sky or shuffled sky?" |

Plain facts used without a special source: the Sun is about 8 light-minutes away; the
middle of the Milky Way is about 26,000 light-years away; the dinosaurs (other than birds)
died out about 66 million years ago; Earth is about 4.5 billion years old.

## How the page works

- **Follow one neutrino:** the learner picks NGC 1068, TXS 0506+056 or the Milky Way. The
  "space and time" step then shows that neutrino's trip and what Earth was like when it set
  out. Radios and CSS `:has()`; without `:has()`, all three show.
- **Steps:** where it starts → three travellers part ways (with how it changes kind on the
  way) → space and time → through the Earth (and the twist: the air makes neutrinos too) →
  into the ice (the shockwave) → three ideas, limits, "Use it this week", credits.
- **Use it this week:** information that reaches you, like a cosmic ray, may have been bent
  on the way. Can you trace it straight back to where it started?

## Motion that explains

| Figure | Motion | What it shows |
|---|---|---|
| Where it starts | A cosmic ray runs in; a neutrino (dashes) and a gamma ray (wave) run out | One collision, two messengers |
| Three travellers | Each runs along its own path: straight, curled, cut off | Only the neutrino keeps its direction |
| Space and time | Dashes flow along the ruler | The trip, at almost the speed of light |
| On the way, it changes kind (added at David's request) | A marker travels the dashed line and changes shape: circle, square, triangle | Each neutrino keeps changing kind; bars show the mix at the start and on arrival |
| Through the Earth | Dashes pass through the Earth; air muons stop at the ground | The Earth as a filter, and why it isn't enough |
| Into the ice (added at David's request) | The neutrino strikes; the muon runs 200 m; circles of light grow at c/n from each point it passes; the cone grows from the strike point; each sensor lights at the moment the light first reaches it; arrows show the 41° light at the end | The physics, drawn to scale and slowed about nine million times; a Pause button shows the last frame still (WCAG 2.2.2), and reduced motion shows it from the start |

Each figure is a dark window with no words inside; a key in HTML below names every line, and
every line has its own shape (dashed, wavy, solid, curled), never colour alone. With reduced
motion, the paths are drawn whole and nothing moves.

## Limits the page states

- Most of IceCube's cosmic neutrinos still have no known source.
- NGC 1068 (4.2σ) and TXS 0506+056 (about 3σ) are evidence, not discovery. The Milky Way
  result (5.7σ) is a preprint.
- The pictures aren't to scale, and real gamma rays don't always get absorbed: TXS 0506+056's
  were seen in 2017.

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

## Pause (4 December 2026)

Every moving figure on the page has a Pause button (`site/figure-pause.js`), because motion
that runs longer than five seconds needs a way to stop it (WCAG 2.2.2). Pause swaps the
picture for its `-still` twin, which `svg()` in `scripts/make_journey.py` writes from the same
drawing with its reduced-motion rules always on; Play starts the motion again from the
beginning. With reduced motion the figures are still already and the buttons stay hidden.
