---
name: World News Digest
description: Symmetric four-zone broadsheet for a fixed square international news infographic.
colors:
  paper: "#F7F3EB"
  ink: "#1B211F"
  rule: "#C8C0B0"
  maroon: "#8E2424"
  navy: "#0B1F33"
  gold: "#FFD66B"
  date-check: "#F2DFD9"
  status-official: "#145A32"
  status-reported: "#8E2424"
  status-claim: "#6E3B1E"
typography:
  weekday: {fontFamily: "EditorialSerif", fontSize: "92px", fontWeight: 700}
  day: {fontFamily: "EditorialSerif", fontSize: "135px", fontWeight: 700}
  month: {fontFamily: "EditorialSerif", fontSize: "105px", fontWeight: 700, fontStyle: italic}
  year: {fontFamily: "EditorialSerif", fontSize: "95px", fontWeight: 700}
  lead: {fontFamily: "EditorialSerif", fontSize: "34px", lineHeight: "40px", fontWeight: 700}
  lead-summary: {fontFamily: "EditorialSans", fontSize: "23px", lineHeight: "29px"}
  supporting: {fontFamily: "EditorialSerif", fontSize: "25px", lineHeight: "31px", fontWeight: 700}
  brief: {fontFamily: "EditorialSans", fontSize: "21px", lineHeight: "28px"}
  brief-source-attribution: {fontFamily: "EditorialSans", fontSize: "21px", lineHeight: "28px"}
  source-status: {fontFamily: "EditorialSans", fontSize: "21px", lineHeight: "28px"}
  lead-value: {fontFamily: "DisplayCondensed", fontSize: "96px", lineHeight: "100px", fontWeight: 700}
  lead-descriptor: {fontFamily: "DisplayCondensed", fontSize: "60px", lineHeight: "64px"}
spacing:
  page-inset: "32px"
  lead-gap: "24px"
  supporting-column-gap: "24px"
  supporting-row-gap: "15px"
  zone-gap: "15px"
  brief-number-gap: "5px"
  brief-column-gap: "24px"
  brief-row-gap: "4px"
---

# Design System: World News Digest

The symmetric broadsheet presents 33 reports from 28 November 2026 across ten geographic and orbital regions and nineteen subjects. A compact masthead, three equal lead cards, a symmetric 2×4 supporting grid and a lower-left digest balanced by a lower-right map share a 2048 × 2048 master canvas delivered at 1024 × 1024. All existing reports are retained; the 35-report example does not authorize invented filler.

Warm paper, narrow rules and square illustration panels organize the page. Story containers have no offset shadows. Colour belongs to narrative scenes, the geographic locator, region markers and explicit attribution labels.

## Typography

The renderer embeds Playfair Display Bold and Bold Italic as EditorialSerif, Oswald Bold as DisplayCondensed and Inter Regular as EditorialSans. All four faces must load before capture. The centered masthead sets November in maroon italic; report copy is left aligned.

All three lead headlines use 34/40px Playfair in two carefully broken lines; their summaries use 23/29px in two lines. Supporting headlines use 25/31px, at most two lines, with the actual place and a single 21/28px key-fact line derived from the existing ledger. Brief numbers, headlines, sources and short attribution use 21/28px. Every lead uses 96/60px Oswald callouts, with the numeral 1.6 times its descriptor. Supporting scenes have no extra display callouts. These are master-canvas sizes; the final export halves them. At 300px across, 21px master type becomes about 3.08px, so complete brief-text readability is not claimed.

## Layout

| Zone | Master-canvas placement | Structure |
| --- | --- | --- |
| Masthead | y4–170 | Expressive date and ten regional counts |
| UTC timeline | y178–210 | Double top rule and four timed reports |
| Three main cards | y220–620 | Three equal columns, 185px illustrations, two-line headlines and summaries |
| Supporting reports | y635–1350 | Four columns by two 350px rows, 15px gap, fixed 130px panoramas |
| Digest and map | y1365–1940 | 64:36 split after a 24px gutter, compact digest on left, navy map on right |
| Date check | y1955–2032 | Red framed exclusion strip, source/status legend and report census |

The 1984px-wide bottom zone allocates approximately 1254.4px to the digest and 705.6px to the map, maintaining a 64:36 ratio after the 24px gutter. The digest has two approximately 615.2px columns, a thin vertical divider, a 24px column gutter and 4px row gaps. CSS column flow puts reports 12–22 on the left and 23–33 on the right without changing DOM reading order. Each row places its number, headline, middle dot, outlet and short Rep., Off. or Claim status on one line. No headline wraps, ellipsis or scale transforms are used. Footer copy expands the status abbreviations. A 15px gap separates the supporting grid from the lower zone and the lower zone from the footer.

Supporting cards 04–11 lock each scene to height 130px, min-height 130px and flex-shrink 0. They place a solid status badge 12px from the upper-left and the story number in the opposite corner. Event-specific panoramic backdrops span the whole panel while the original vector viewBox fits without cropping. The text body contains a Playfair headline, actual place, one short key fact and the named outlet. Body padding is at least 12px on every side. Source baselines align across each row.

## Illustration and geography

Eleven original SVG scenes combine event-specific silhouettes, tonal depth and subtle turbulence texture. Supporting panoramas add Knesset wings, Taiwan mountains and Taipei architecture, Victorian terrain and a civic building, South African hills and a flag, Manhattan towers and rain, storm/flood scenery, Kamchatka ridges, and the Earth limb with solar arrays. Taiwan and Australia preserve distinct, geographically derived country shapes. No generated or rival raster artwork is imported.

The lower-right navy locator uses 119 checked-in Natural Earth land polygons, 30-degree graticules, ten numbered terrestrial story pins, 22 small white brief dots and a separate numbered orbital inset for story 11. Its caption explicitly links pins to illustrated stories and dots to the brief list, while identifying the orbital inset. Geographic positions share a 2.2px-per-degree equirectangular scale in an 840×350 viewBox. Pin centres stay at stored coordinates. All eleven Inter numerals are centred in their circles with central SVG baselines; there are no offset labels, place names or crossing leaders. Their getBBox bounds do not overlap. `GEOGRAPHY.md` records provenance and projection details.

Region hues identify locations and story markers. Illustrated-story attribution uses a separate solid-fill vocabulary: OFFICIAL green, REPORTED maroon and CLAIM brown. Each illustrated-story badge retains its word as well as its colour. The compact two-column list uses named sources plus short Rep., Off. or Claim words in plain text, expanded by the footer legend. Status remains recorded for every report in stories.json.

## Export and verification

Chromium captures the embedded document at 2048 × 2048. Sharp reproduces the shared helper's Lanczos3 resize/encoding stage before a final explicit 256-colour quantization with no additional dithering. A separate non-indexed resize provides the independent quality reference. The export must remain below 420,000 bytes and preserve measured text-edge contrast against that lossless resize. The entrypoint uses only Node standard-library calls to validate and copy the checked-in PNG.

`audit_broadsheet.py --render` checks deterministic captures, type and layout contracts, SVG and DOM geometry, font loading, zero network requests, entrypoint output hashes and negative regression controls. Its optional `--sources` mode binds reports to saved publisher bodies and dates. Local technical checks do not establish an official grade or a critic score.
