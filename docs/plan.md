# IceCube neutrinos: a learning project plan

**Status: plan only. Nothing is built yet.** Written 4 December 2026 for David to choose a direction.
Working folder: `~/Projects/icecube-neutrinos` (a new git repository with no remote).

This is a separate project from *Two Forecasts, One Sky*. It shares the stance: data is a
source, so use it like one. It also shares the house rules: plain words with scientific terms
glossed, privacy by design, WCAG 2.2 AA, mindful UX, US spelling, a "prototype" label until
the design is set, and no suggestion that IceCube, the NSF or the University of
Wisconsin–Madison endorses it. No logos.

## In one paragraph

IceCube is a neutrino detector: a cubic kilometer of Antarctic ice under the South Pole,
watched by 5,160 light sensors on 86 cables called "strings." A **neutrino** is a tiny particle
with no electric charge that passes through almost everything. Now and then one hits the ice
and makes a fast particle, a **muon**. The muon gives off a faint blue glow, called
**Cherenkov light**, and the sensors record it. From that light, IceCube works out where in
the sky the neutrino came from, about how much energy it had, and when it arrived. Most of
these events come from cosmic rays hitting Earth's own air. Only a few come from deep space.
So every event is a probability, not a fact. That is the lesson this project can teach.

## What IceCube publishes (checked 4 December 2026)

Every source below was opened on its own site today. Sizes, licenses and fields come from the
Harvard Dataverse records, read through Dataverse's public API, and from the read-me files.

### 1. IceTracks-DR2: 14 years of track events (2008 to 2022). The main data set

- **What it is:** the events IceCube itself uses to search for neutrino sources. Each is a
  **track**, the long straight light trail a muon leaves. It runs from 6 April 2008 to
  23 May 2022, in 14 seasons. The first three seasons used a part-built detector (IC40,
  IC59, IC79, named for how many strings were running). The other 11 used all 86 strings
  (IC86-2011 to IC86-2021).
- **How many events:** about 1.64 million. The paper's season table adds up to 1,643,355.
  That figure came through a summary of the paper. Recount it from the files after download.
- **Fields for each event:** run number, event number, sub-event number, time (as a
  **Modified Julian Date**, MJD, a day count used in astronomy; precise to about a
  millisecond), the muon's energy as `log10(E/GeV)`, the angular uncertainty in degrees, sky
  position (**right ascension** and **declination**, the sky's longitude and latitude, J2000),
  and the detector's own azimuth and zenith.
  - The energy is the **muon's** energy, not the neutrino's. The neutrino's energy can only
    be estimated, using the response files and a model.
  - The angular uncertainty never goes below 0.2°.
- **Also included:** "good run" lists (uptime, when the detector was working), effective
  areas (how sensitive the detector is, by energy and sky position), and smearing matrices
  (how its measurements spread out).
- **Format and size:** CSV. Dataverse also serves a tab-separated version. 41 files, 3.65 GB
  in all. **The events alone are about 219 MB.** About 3.4 GB is the four smearing matrices,
  which a general-audience page doesn't need.
- **License:** **CC0 1.0** (public domain dedication) on Dataverse, the same as the earlier
  10-year release.
- **Use rules in the read-me and description:**
  - Don't combine it with other IceCube public releases.
  - It isn't meant for **diffuse** analyses (the overall glow of neutrinos from everywhere).
  - It supersedes the 10-year release.
  - Its event numbers match IceCat-1's, so the same event can be found in both.
- **Cite:** IceCube Collaboration (R. Abbasi et al.), "IceCube Second Track Data Release
  IceTracks-DR2: Data from 2008–2022 for Neutrino Source Searches," arXiv:2605.19040
  (v1 18 May 2026, v2 17 November 2026; submitted to *ApJS* per the news story). Data DOI:
  10.7910/DVN/MMIIZA.
- **Where:**
  - [Dataverse record](https://doi.org/10.7910/DVN/MMIIZA) (dataset version 3.1, released 5 October 2026)
  - [IceCube release page](https://icecube.wisc.edu/data-releases/2026/05/icecube-second-track-data-release-icetracks-dr2-data-from-2008-2022-for-neutrino-source-searches/) (21 May 2026)
  - [News story](https://icecube.wisc.edu/news/research/2026/05/icecubes-14-year-data-release-for-neutrino-source-searches/) (26 May 2026)
  - [arXiv:2605.19040](https://arxiv.org/abs/2605.19040)
- **How to download:** each file by its Dataverse file id, at
  `https://dataverse.harvard.edu/api/access/datafile/<id>?format=original`. For example,
  the IC86-2021 events are id 13597931. No account is needed.
- **Contacts:** analysis@icecube.wisc.edu (named on the IceTracks-DR2 page). The Dataverse record
  also names the five scientists who compiled the release.

### 2. The 10-year sample (2008 to 2018), in NASA's HEASARC archive

- **What it is:** HEASARC's table `ICECUBEPSC`, loaded in July 2021. It is IceTracks-DR1,
  the predecessor of DR2.
- **Extras:** HEASARC adds **Galactic coordinates** (positions measured along the Milky
  Way's plane) and can be searched by position, energy or time in its own tools.
- **Note:** HEASARC's own page warns that the sample is mostly background, from atmospheric
  muons and neutrinos. It says any pattern needs a statistical test. That is a good line to
  teach from.
- **Cite:** the table cites PRL 124, 051103 (2020), and arXiv:2101.09836 for the data. The
  dataset DOI is 10.21234/sxvs-mt83.
- **Where:**
  - [HEASARC table page](https://heasarc.gsfc.nasa.gov/W3Browse/icecube/icecubepsc.html)
  - [Dataverse DR1, CC0](https://doi.org/10.7910/DVN/VKL316): 36 files, 415 MB
  - [IceCube release page](https://icecube.wisc.edu/data-releases/2021/01/all-sky-point-source-icecube-data-years-2008-2018/) (26 January 2021)
- **Verdict:** use DR2 instead. It is newer and four years longer, and IceCube asks that it
  be preferred. HEASARC is still a useful second door for learners who want to query it
  themselves.

### 3. IceCat-1: the catalog of alert tracks

- **What it is:** the rare high-energy tracks that set off, or would have set off, a public
  alert. They are mostly above about 100 TeV.
- **How many:** the paper (*ApJS* 269, 25, 2023; arXiv:2304.01174) lists 275 alerts from
  2011 to 2020. **The Dataverse table now has 348**, from 14 May 2011 to 14 October 2023.
  It has been updated since the paper.
- **Fields, per alert:** name, time, RA/Dec with uneven ±90% error bounds, energy (TeV),
  **false alarm rate** (how often background alone would give one like it), and
  **signalness**.
  - Signalness is IceCube's estimate of the chance the event came from space. It runs from
    0.126 to 0.997, with a median of 0.41.
  - Each alert is also tagged by which kind of alert it was (Gold or Bronze).
- **Size and license:** 323 MB with sky maps; the table alone is 67 KB. **CC0 1.0.**
- **Where:** [Dataverse, CC0](https://doi.org/10.7910/DVN/SCRUCD) and
  [IceCube release page](https://icecube.wisc.edu/data-releases/2023/04/icecat-1-the-icecube-event-catalog-of-alert-tracks/) (24 April 2023).

### 4. HESE 12-year: high-energy starting events

- **What it is:** events that begin inside the detector. That makes them cleaner evidence of
  a neutrino from space.
- **What the release offers:** each event comes as a probability map of its direction (FITS
  files), not a single point. **CC0 1.0**, 4.1 GB.
- **Where:** [Dataverse](https://doi.org/10.7910/DVN/PZNO2T) and [IceCube release page](https://icecube.wisc.edu/data-releases/2023/07/icecube-hese-12-year-data-release/)
  (26 July 2023). The method is in ICRC 2023, arXiv:2307.13878.
- **Verdict:** beautiful material for "where could it have come from?", but heavy. Keep it
  for later.

### 5. Real-time public alerts (yes, they exist)

- **Kinds:**
  - **Gold and Bronze track alerts:** about 10 Gold and 16 Bronze a year. They go out
    within about a minute, then a revised notice and a human-written **GCN Circular**
    follow within hours.
  - **Cascade alerts** (round blobs of light, poorer direction): about 8 a year.
  - Searches that follow up gravitational-wave alerts.
- **What a notice contains:** time, RA/Dec, a 90% error radius, energy (TeV), `p_astro`
  (the new name for signalness; Gold averages about 50% and Bronze about 30%), the false
  alarm rate, and a link to a probability sky map.
- **How it is sent:**
  - Machine notices go over NASA's **GCN** (General Coordinates Network) Kafka stream. That
    needs a free GCN account.
  - Circulars are public on the web, and the full archive can be downloaded.
  - IceCube posts each alert's sky map in a public folder,
    [roc-2.icecube.wisc.edu/public/alerts](https://roc-2.icecube.wisc.edu/public/alerts/).
    Today it lists 24 maps from 2026, the latest **IceCube-261123A** (23 November 2026). That
    alert has a real follow-up story: telescopes found a supernova in its error region and
    classed it as Type Ia, a kind not usually expected to make neutrinos.
  - A public table of past Gold and Bronze alerts:
    [AMON Gold/Bronze table](https://gcn.gsfc.nasa.gov/amon_icecube_gold_bronze_events.html).
- **Terms:**
  - No license is stated on the GCN pages or IceCube's alert page.
  - IceCube asks users to cite IceCat-1 and GCN Circular 38267 (the 2024 reconstruction
    update). Anyone who uses one alert's sky map should cite that alert's notice and circular.
- **Pages read:**
  - [IceCube real-time alerts](https://icecube.wisc.edu/science/real-time-alerts/)
  - [GCN: IceCube](https://gcn.nasa.gov/missions/icecube)
  - [GCN FAQ](https://gcn.nasa.gov/docs/faq)
  - [GCN Circulars search](https://gcn.nasa.gov/circulars?query=IceCube)
- **Privacy note:** a page that connects to GCN or IceCube from the learner's browser would
  share their IP address with a third party. A script run by hand, or on a schedule, should
  pull the public files and save snapshots into the repository instead, the way the Two
  Forecasts nightly archive does. The page then reads only its own files.

### 6. Other pages

- **[Featured releases](https://icecube.wisc.edu/science/data):** lists IceTracks-DR2 as the
  one featured release, then about 40 older releases back to 2008. The site's data policy
  says data are released only after IceCube's own analyses are published. The page still lists
  data@icecube.wisc.edu, but it rejected our email (see "Contacting
  IceCube" below). The page has no license text. Licenses sit on each Dataverse record.
- **[IceCube Public Data Project](https://icecube.umd.edu/PublicData)** (University of
  Maryland, last updated 17 October 2024):
  - It describes an "open data format" for low-level detector data (light hits on each
    sensor, about 10 TB a year).
  - Full access is still described as planned. Today there are two small sample files from
    2013 and Python 2-era tools.
  - No license is stated. It is not ready for a general audience. The neutrino-enriched
    sample could one day drive a "what the detector actually sees" viewer, with IceCube's
    OK.

## The Nobel Prize in Physics 2026, and the people behind it (checked 4 December 2026)

**IceCube's founder won this year's prize.** On 6 October 2026 the Royal Swedish Academy
of Sciences gave the whole prize to **Francis Halzen** (University of Wisconsin–Madison),
"for decisive contributions to the IceCube Neutrino Observatory and the discovery of
high-energy neutrinos of astrophysical origin."
([Summary](https://www.nobelprize.org/prizes/physics/2026/summary/),
[press release](https://www.nobelprize.org/prizes/physics/2026/press-release/),
[popular information](https://www.nobelprize.org/prizes/physics/2026/popular-information/).)

**What the Academy credits him with** (from its popular information):
- He had the idea of using the South Pole's ice to catch neutrinos. He and **John G.
  Learned**, of the DUMAND ocean project off Hawaii, first presented it at a conference in
  Poland in 1988.
- Researchers from many institutions gathered around the idea. In 1992 a team first tried
  lowering light sensors into the ice, after tests in Greenland's ice.
- The first detector, **AMANDA**, was built until January 2000. It worked, but it was too
  small for neutrinos from deep space. **IceCube** was finished in 2011, with 5,160
  sensors on 86 strings.
- The team reported the first evidence of neutrinos from deep space in 2013, and was
  certain of it a couple of years later.
- He has led AMANDA and then IceCube as principal investigator.

**The contributors, in IceCube's own words.** IceCube's
[news story](https://icecube.wisc.edu/news/awards/2026/10/francis-halzen-icecube-principal-investigator-wins-2026-physics-nobel-prize/)
of 6 October 2026 puts the collaboration first:
- Halzen called it the recognition "this great collaboration deserves."
- The collaboration has about 450 scientists at 58 institutions in 14 countries. (The
  Quick Facts page says 59 institutions, as of January 2025. Quote the newer figure, with
  its date.)
- **Erin O'Sullivan**, the collaboration's spokesperson, congratulated him on the prize.
- **Funding:** IceCube is funded and run mainly through a U.S. National Science Foundation
  award to UW–Madison. Agencies in 14 countries fund the research: Australia, Belgium,
  Canada, Denmark, Germany, Italy, Japan, New Zealand, the Republic of Korea, Sweden,
  Switzerland, Taiwan, the United Kingdom and the United States.
- **Construction** also had large contributions from funders in Belgium, Germany, Korea,
  Japan and Sweden, and from Michigan State University and UW–Madison.
- **Winterovers:** two people every year keep the detector running through the polar
  winter.
- A page should credit the collaboration and its many contributors, not only the
  laureate, as Halzen himself does. It should never name individual collaborators beyond
  what IceCube itself publishes.

**To listen: StarTalk, "Neutrinos on Ice with Francis Halzen"** (season 17, episode 70,
24 November 2026), with Neil deGrasse Tyson and Chuck Nice.
[Episode page](https://startalkmedia.com/show/neutrinos-on-ice-with-francis-halzen/),
checked 4 December 2026.
- **What the episode page lists:**
  - why IceCube uses a cubic kilometer of ice;
  - the blue Cherenkov flash;
  - the first events that were too energetic to come from our air;
  - active galaxies and the cosmic-ray mystery;
  - the solar neutrino problem and the three flavors;
  - dark matter;
  - supernova warnings;
  - how AI could help keep rare data.
- **No transcript on the page,** and the audio wasn't listened to. Quote nothing from it
  until someone has listened and noted the time.
- **How to use it:** an "If you want to hear it from him" link on the explainer (idea C),
  never as a source for a fact. Facts come from the papers, IceCube and nobelprize.org.
- It's commercial media (© Curved Light Productions). Link to it; don't copy audio, images
  or text.

**Nobel Prize telephone interview, October 2026**
([nobelprize.org, with transcript](https://www.nobelprize.org/prizes/physics/2026/halzen/interview/)),
read 4 December 2026. It's citable, unlike the StarTalk audio. In it, Halzen:
- says his main feeling over the years was surprise, not pride;
- names the ice's clarity as the lucky break: nobody knew beforehand that blue light could
  travel hundreds of meters through it;
- credits his collaborators, the NSF, UW–Madison and its Physical Sciences Laboratory,
  which designed and built the hot-water drill.
- **Careful:** he calls an active galaxy "the first source we really identified." The
  Academy is more cautious about NGC 1068. Pages keep the cautious wording and may quote
  him only as his own view, with the date.

**Earlier Nobel Prizes this project stands on** (each checked on its nobelprize.org summary page):

| Year | Laureates | What it was for, in plain words | Where it shows up here |
|---|---|---|---|
| 1958 | Pavel Cherenkov, Il'ja Frank, Igor Tamm | Discovering and explaining the Cherenkov effect | The blue light IceCube sees; the 41° cone in the frieze |
| 1988 | Leon Lederman, Melvin Schwartz, Jack Steinberger | Discovering the muon neutrino | The neutrinos that make IceCube's tracks |
| 1995 | Frederick Reines (with Martin Perl, for the tau) | First detecting the neutrino | The particle itself |
| 2002 | Raymond Davis Jr., Masatoshi Koshiba (with Riccardo Giacconi, for X-ray astronomy) | Detecting neutrinos from space (the Sun and a supernova) | The start of neutrino astronomy |
| 2015 | Takaaki Kajita, Arthur B. McDonald | Showing neutrinos change type, so they have mass | Why IceCube sees all three kinds |
| 2026 | Francis Halzen | IceCube, and the discovery of high-energy neutrinos from space | The data in every piece of art here |

**How to use this, and what to keep out:**
- **Where:** idea C (the explainer) gets a short "Who made this possible" part with the
  table above. Ideas A and B get one line and a link.
- **No implied endorsement.** Naming the prize is a fact, not an endorsement. The "not
  affiliated with or endorsed by" line stays on every page.
- **The art fits the prize:** the frieze already circles IC170922A, which led to TXS
  0506+056. IceCube's story names that galaxy and NGC 1068 as sources with evidence, and
  the Academy calls NGC 1068 "not robust enough" yet. Say "evidence," never "found."
- **The Milky Way:** IceCube reported neutrinos from our galaxy in 2023. The sky art still
  doesn't show them (see `docs/data-art.md`), and the caption should keep saying so.
- **Pictures:** the Academy's illustrations (© Johan Jarnestad / The Royal Swedish Academy
  of Sciences) are free for non-commercial use with credit. We'd still rather draw our own.
  Don't use the laureate's portrait without the photographer's terms.
- **Re-check before publishing:** the collaboration's size changes. Quote it with its date.

## Three ideas for a general audience

Each idea follows the concrete → pictorial → abstract order from the course. Each also ends
in the same habit: **one event is a probability, not a fact.**

### A. "Real sky or shuffled sky?" (calibrated trust with the 14-year map)

**Concrete**
- Show two sky maps side by side. One is the real DR2 events. The other is **scrambled**:
  the same events with their right ascension shuffled. That is how IceCube builds a
  background-only sky.
- The learner picks which map is real, and finds they mostly can't.
- Bright spots turn up in shuffled skies too.

**Pictorial**
- Mark NGC 1068 (a nearby active galaxy with evidence of neutrino emission) and the
  Galactic plane.
- Show how many events fall near NGC 1068, against how many a shuffled sky gives there.

**Abstract**
- Background, signal, and **statistical significance** in plain words: "how often would
  chance alone make something this bright?"
- The **look-elsewhere effect**: search enough places and something will look special.

**Why first:**
- It is all CC0 data, static and offline. It makes no live calls.
- It teaches the core lesson directly.
- It needs only the 219 MB of events, reduced by hand to a small file of counts per sky
  patch.

### B. "The alert desk" (what a 50% chance means)

- **Concrete:** real alerts from IceCat-1 and this year's public notices. Each comes with
  its time, error region, energy and signalness.
- **Pictorial:** a calibration picture. Of 100 alerts at about 40% signalness, about 40
  should be from space. No single alert can be labeled.
- **Abstract:** what "probability of astrophysical origin" does and doesn't promise.
- **A story to end on:** the follow-up of IceCube-261123A. Telescopes looked, and found a
  supernova that probably wasn't the source. This is a real "check it like a source" moment.

### C. "Catching a ghost under the ice" (the explainer)

- **What it covers:** what a neutrino is, why ice, Cherenkov light, strings and sensors, and
  tracks against cascades.
- **The ornament:** the detector's own top-down layout, a hexagonal grid of strings. It
  doubles as the site's tile motif (see `docs/theme.md`).
- **Its role:** a good front door for A and B, but on its own it has the least data in it.

### Recommendation

1. **Build A first, as a small prototype.** Keep C as a one-screen introduction to it.
2. **Add B second.** It needs the alert archive and a snapshot script, so it brings in
   GCN's terms.
3. **The first concrete step:** with your OK, write a by-hand script, `scripts/pull_dr2.py`.
   It would:
   - download only the 14 event files (219 MB) and the uptime lists from Dataverse;
   - check the event counts against the paper's table;
   - write a compact, CC0 summary file for the page: event counts on an equal-area sky grid
     (**HEALPix**, a way of cutting the sphere into equal-area tiles), plus a list of the
     highest-energy events.

   The raw files would stay out of git.

## Look and tools (your "DART" note)

"DART" could mean two things. Both are open, so I've written up both:

1. **Dart, the programming language (with Flutter for the web).** It works, but I don't
   recommend it for this site:
   - Flutter's web output draws on a canvas. Screen-reader support needs extra work, and text
     zoom and reflow are weaker than in plain HTML. Those are WCAG risks.
   - By default it fetches its rendering engine from Google's servers, which is a
     third-party request. It can be self-hosted.
   - The download is large for a learning page.
   - Plain HTML, CSS and SVG with a little JavaScript (as in your other sites) meets the
     standard more easily.
   - Dart would suit the data-preparation scripts if you like the language. Python is the
     usual tool in astronomy (astropy, healpy).

   Check the CDN and accessibility details against current Flutter docs before deciding; I
   haven't verified them today.
2. **Data art.** Art drawn from the real events, for example the 1.6 million directions as
   a field of light, or the alerts as Cherenkov cones. I recommend this for the frames and
   headers: real data, made by hand, labeled "made from IceCube's public events." It stays
   out of the reading areas.

**What the connectors in this session could add:**

| Tool | Use it for | Don't use it for |
|---|---|---|
| Figma | Laying out screens and the theme, and handing designs to code | — |
| Canva or Adobe Express | Posters, social cards, a printable classroom handout | The site itself (keep it self-hosted) |
| Adobe Firefly or other generated images | Mood boards only | Anything that looks like data or a real photo of the detector. It could mislead, and real photos would need IceCube's permission |
| Wolfram Alpha | Checking coordinates, unit conversions and astronomy facts while writing | — |
| The `algorithmic-art` skill | Building the data-art frames from the real event file | — |

**No connector is needed for the best look.** That comes from hand-built SVG and a theme of
our own. That theme is in `docs/theme.md`.

## Questions for David

1. **Which "DART" did you mean:** the Dart language, data art, or something else?
2. **Which idea goes first?** I recommend A ("Real sky or shuffled sky?"), with C as its
   introduction.
3. **Audience:** general adults only, or also educators and students? Students would bring
   the children's-data rules: no accounts and no tracking, which the plan already has.
4. **May I download the data?** The 14 DR2 event files and uptime lists come to 219 MB, all
   CC0, from Dataverse, saved outside git. I'd also need the three theme fonts (OFL, from
   Google's GitHub font repository, a few hundred KB each).
5. **The name:** a working title such as "Ghosts Under the Ice" or "One Neutrino, Many
   Maybes"? A title may name IceCube only to describe the data, with a line saying the
   project isn't affiliated with or endorsed by IceCube, the NSF or UW–Madison.
6. **Hosting:** GitHub Pages like Two Forecasts, starting from a private repository?
7. **Languages:** English only at first, or Spanish from the start like Two Forecasts?
   **Decided (9 December 2026):** English and Spanish, everything in one release. Spanish is
   neutral Latin American ("tú" for the reader), with a decimal comma (0,74), a period
   between thousands (1.350 m), and "74 %" with a space that never breaks. The Spanish pages
   live under `es/` with the same layout, styles, scripts and art; every page links to its
   twin and names it with `hreflang`. The shared scripts read their words from the page's
   `lang`, and `make_idea_a.py`, `make_idea_b.py` and `make_explainer.py` write the generated
   blocks in both languages. The drawings in `site/art/` have no words on them, so both
   languages share them; each page describes them in its own language with `alt`. The theme
   specimen (`theme/specimen.html`) stays in English; the Spanish front door says so.

### Contacting IceCube (checked 9 December 2026)

data@icecube.wisc.edu is still listed on IceCube's data pages, but it is a members-only group:
an email to it on 9 December 2026 bounced with "the group you tried to contact (data) may not
exist, or you may not have permission to post". Don't use it. Use these instead, from IceCube's
own pages:

| Address | Purpose | Source |
|---|---|---|
| analysis@icecube.wisc.edu | Data-release questions (IceTracks-DR2) | IceTracks-DR2 release page |
| learn@icecube.wisc.edu | Education and outreach | icecube.wisc.edu/contact-us |
| contact-us@icecube.wisc.edu | General questions; try this if another address bounces | icecube.wisc.edu/contact-us |
| press@icecube.wisc.edu | Images and graphics | IceCube Press Guide |
| roc@icecube.wisc.edu | Realtime alerts and GCN | gcn.nasa.gov/missions/icecube |

Any of these could also be a members-only group, so watch for a bounce.

### Questions to send to analysis@icecube.wisc.edu, Cc learn@icecube.wisc.edu (if you agree)

1. **GCN material.** Are the public alert sky maps at roc-2.icecube.wisc.edu, and the GCN
   notices, free to reuse and redistribute in a teaching site? No license is stated, unlike
   the CC0 Dataverse records.
2. **IceCat-1 count.** The table on Dataverse has 348 alerts through October 2023; the paper
   has 275 through 2020. Is the Dataverse table the one to cite, and is there a citation for
   the update?
3. **DR2 read-me.** The read-me is dated 13 March 2026 and still says "10 year sample" in
   its events section. Dataverse is at version 3.1 (5 October 2026). Does the read-me match
   version 3.1?
4. **Pictures.** May a non-affiliated teaching site show IceCube photographs or the detector
   diagram, credited? If not, we'll draw our own.
5. **Raw-data samples.** Are the Public Data Project's 2013 sample files still meant for
   public use, and under what terms?

## What this plan doesn't settle

- Event counts and the season table are from the paper, through a summary. Recount them
  from the files.
- These came from the agencies' own pages but haven't been cross-checked:
  - the GCN alert rates;
  - the alert latencies;
  - the averages for `p_astro`.

  Re-check them before any of them appears on a page.
