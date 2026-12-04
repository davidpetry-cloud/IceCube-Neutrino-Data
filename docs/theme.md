# Theme: "Light Under The Ice"

**Status: proposal for David, 4 December 2026.** Files: `theme/tokens.css` (every colour,
size and space), `theme/base.css` (base styles and components), three ornament SVGs, and
`theme/specimen.html`, a static page that shows both themes side by side. Check contrast
with `node tools/contrast.mjs`.

## The idea

**IceCube sees one thing: faint blue light in black ice.** The theme is built from what
is really there at the South Pole:

| Element | What it is | Where it's used |
|---|---|---|
| **Polar night** | The six-month dark at the Pole; a deep blue-black, not grey | The frame (header, footer) in both themes; the dark theme's page |
| **Cherenkov blue** | The glow a muon leaves in ice, the light IceCube records | Accent, links, the "chance it was made in deep space" meter, the sky-map energy ramp |
| **Aurora green** | The aurora australis over the station | The horizon line, eyebrows, the Galactic plane on maps |
| **Sodium amber** | The station's warm lamp in the dark | Focus ring, highlights. Never body text |
| **Gold and bronze** | IceCube's own names for its two kinds of track alert | Alert chips and map markers, always with a shape and a word |
| **Sandstone** | Your warm light background (#EBE1CF page, #F2E9DA cards) | The light theme. No bright white anywhere |

**The Budapest thread:** Zsolnay tiles become the detector's own floor plan. Seen from
above, IceCube's 86 strings stand on a triangular grid about 125 m apart.
`strings-tile.svg` repeats that grid as a faint tile on the dark frame. That makes the
ornament a fact about the detector, not just decoration.

**The flourish under section headings:** a muon track with the cone-shaped front of its
Cherenkov light, like a boat's wake (`cone.svg`).

**The header:** it closes with a curved ice horizon and a thin aurora line, the way the
course's header closes with the Danube wave.

## Type (all OFL, to be self-hosted)

| Role | Typeface | Why |
|---|---|---|
| Display (h1 to h3) | **Bodoni Moda** (Owen Earl; optical sizes) | High contrast and engraved, like the 19th-century star atlases. At display sizes its optical-size axis keeps the hairlines sturdy |
| Reading | **Atkinson Hyperlegible Next** (Braille Institute) | Made for low-vision readers. Letters that are easy to confuse look different |
| Numbers and coordinates | **Atkinson Hyperlegible Mono** | Same family, so RA/Dec, times and energies line up in tables |

Your other science project uses Atkinson Next for reading too. Sharing the reading face
keeps your projects easy to read in the same way. The display face is what gives each
project its character.

**Fonts are self-hosted (4 December 2026).** They came from Google's font repository on
GitHub (`ofl/bodonimoda`, `ofl/atkinsonhyperlegiblenext`, `ofl/atkinsonhyperlegiblemono`).
- They live in `theme/fonts/` with their OFL texts, and `theme/fonts.css` declares them.
- Each is a variable WOFF2, subset to Latin: Bodoni Moda keeps weight 400–900 and optical
  size 6–96; the Atkinsons keep weight 200–800. Italics are included for Bodoni and Next.
- About 237 KB for all five files; a page downloads only the ones it uses.
- `font-display: swap`, so text shows at once in a fallback and then changes face.
- Every character on the specimen is in the subsets (checked with fontTools). Spanish is
  covered too; Greek or Cyrillic would need a wider subset.
- **Alert names are set in the mono font, not Bodoni.** In Bodoni, "1" and "I" look alike,
  so "IC110610A" read as "ICII06I0A". Names like that are data, so they take the data font.

**Scale:** the same as your course.
- `html { font-size: 106.25% }`, so body text is 17px.
- Sizes are xs 13.6, sm 15.3, base 17, md 19.1, lg 21.3 and xl 28.9px, plus a fluid
  display size.
- xs is for labels only. Nothing is under 11px.
- Line height is 1.62.
- Lines of reading text are capped at 66ch.

## Layout and shape

- **Rich frame, calm reading:**
  - Grain, tile and horizon appear only in the dark frame.
  - Reading areas and data are plain sandstone or polar night.
- **Cards** have a hexagon's cut corner:
  - The cut is on two opposite corners (`corner-shape: bevel`, in current Chrome). Other
    browsers show plain rounded corners, which is fine.
  - Each card is outlined at 1.5px in `--edge`, or in its alert colour.
  - On hover a card lifts straight up 6px and its shadow deepens. Nothing tilts or warps.
- **"Chance it was made in deep space"** appears three ways:
  - 20 hexagons in two rows of ten, so 15 filled is easy to count;
  - the number, "75%";
  - a sentence that says what it does and doesn't mean: "We can't tell which this one is."

  That's the calibrated-trust lesson, built into the component.
- **Sky maps:**
  - The projection is equal-area (Hammer), with right ascension increasing to the left, as
    astronomers draw it.
  - Gold alerts are filled diamonds and Bronze alerts are rings, so shape carries the
    meaning as well as colour.
  - Each map has a text alternative and a table.
- **Tables are written twice:**
  - as a table;
  - as a stacked list that a container query swaps in when the space is narrow.

  Nothing scrolls sideways at 320px.
- **The energy ramp:** five steps of Cherenkov blue for event energy. It runs light to dark
  on sandstone and dark to light on polar night, so "more" is always "more contrast."

## Checked so far

- **Contrast:**
  - `tools/contrast.mjs` converts every oklch token to the 8-bit colour the browser paints.
    It rounds ratios down and checks 35 pairings in each theme.
  - All pass. The lowest are `--gold` on the page at 3.33:1 (non-text, needs 3) and
    `--edge` on the light page at 3.58:1.
  - Text runs from 5.88:1 (`--sodium-text` on the light page) to 16.31:1 (the frame).
  - The focus ring is at least 4.76:1 against every surface it can sit on.
- **Layout:** screenshots at 1280px and at 320px (WCAG reflow), in both themes. Nothing
  overflows. At 320px the facts list stacks and buttons wrap.
- **Code and privacy:** no inline scripts or styles. The specimen's Content Security Policy
  allows only its own files, so it makes no third-party requests. Every SVG has a text
  alternative or is `aria-hidden`.
- **Motion:** the hover lift happens only with motion on. With reduce motion on, only the
  shadow changes.

## Not checked yet

- Keyboard pass and visible focus in a real browser.
- Text at 200%.
- Windows rendering.
- Safari and Firefox (the cut corners fall back to round).
- The masked ornaments need the page served over http. On `file://`, Chrome blocks CSS
  masks, so the tile and flourish don't show. They render when the page is served, as the
  site will be.

## Choices for David

1. **Theme name and mood:** "Light Under The Ice" (capitalized by David, 4 December 2026) (polar night, Cherenkov blue,
   aurora, sandstone)?
2. **Display type:** Bodoni Moda (star-atlas engraving), or something warmer? The
   alternative is Bricolage Grotesque (OFL), which is more playful.
3. **Ornament:** is the string-grid tile right for your Zsolnay feel?
4. **Fonts:** done; downloaded and self-hosted on 4 December 2026, with your OK.

## Page background: ice strata (4 December 2026)

David asked for a background that doesn't confuse the data or the icons' shapes.
- **What it is:** the dust layers of deep Antarctic ice, drawn as long, soft, gently wavy
  horizontal bands (`theme/strata.svg`, made by `scripts/make_strata.py`, no randomness).
- **What it avoids:** dots (events, sensors), circles (wavefronts), cones (alerts), hexagons
  (the odds icons) and lattice lines (the string grid). Nothing in it has an edge, a point or
  a closed shape.
- **How it's drawn:** a fixed layer behind the content, filled with `--paper-band` through
  the SVG as a mask. Every figure sits on its own card or dark window above it, so data never
  appears over the bands.
- **Contrast:** `--paper-band` is the darkest point of a band (light) or the brightest
  (dark). Every text and UI token is checked on it in `tools/contrast.mjs`, and all pass.
- **Print:** hidden.
