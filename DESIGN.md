---
name: World News Digest
description: Classic Broadsheet for a fixed square international news infographic.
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
  weekday: {fontFamily: "EditorialSerif", fontSize: "100px", fontWeight: 700}
  day: {fontFamily: "EditorialSerif", fontSize: "132px", fontWeight: 700}
  month: {fontFamily: "EditorialSerif", fontSize: "118px", fontWeight: 700, fontStyle: italic}
  year: {fontFamily: "EditorialSerif", fontSize: "110px", fontWeight: 700}
  main: {fontFamily: "EditorialSerif", fontSize: "48px", lineHeight: "54px", fontWeight: 700}
  lead: {fontFamily: "EditorialSerif", fontSize: "32px", lineHeight: "34px", fontWeight: 700}
  supporting: {fontFamily: "EditorialSerif", fontSize: "26px", lineHeight: "31px", fontWeight: 700}
  brief: {fontFamily: "EditorialSans", fontSize: "22px", lineHeight: "28px"}
  brief-source-attribution: {fontFamily: "EditorialSans", fontSize: "22px", lineHeight: "28px"}
  source-status: {fontFamily: "EditorialSans", fontSize: "21px", lineHeight: "28px"}
  lead-value: {fontFamily: "DisplayCondensed", fontSize: "96px", lineHeight: "100px", fontWeight: 700}
  lead-descriptor: {fontFamily: "DisplayCondensed", fontSize: "60px", lineHeight: "64px"}
  compact-lead-value: {fontFamily: "DisplayCondensed", fontSize: "54px", lineHeight: "56px", fontWeight: 700}
  compact-lead-descriptor: {fontFamily: "DisplayCondensed", fontSize: "33.75px", lineHeight: "36px"}
spacing:
  page-inset: "32px"
  lead-gap: "24px"
  supporting-column-gap: "24px"
  supporting-row-gap: "12px"
  brief-number-gap: "8px"
  brief-column-gap: "36px"
  brief-row-gap: "10px"
---

# Design System: World News Digest

The Classic Broadsheet composition presents 33 reports from 28 November 2026 across ten geographic and orbital regions and nineteen subjects. A main report beside the upper-right world locator, two compact leads, eight supporting illustrated stories and 22 brief lines in two parallel columns share a 2048 × 2048 master canvas delivered at 1024 × 1024.

Warm paper, narrow rules and square illustration panels organize the page. Story containers have no offset shadows. Colour belongs to narrative scenes, the geographic locator, region markers and explicit attribution labels.

## Typography

The renderer embeds Playfair Display Bold and Bold Italic as EditorialSerif, Oswald Bold as DisplayCondensed and Inter Regular as EditorialSans. All four faces must load before capture. The centered masthead sets November in maroon italic; report copy is left aligned.

The main headline uses 48/54px, two compact leads use 32/34px and supporting headlines use the requested 26/31px, at most two lines. Brief numbers, headlines, sources and attribution use 22/28px. Oswald callout values remain 1.6 times their descriptors: 96/60px in story 01 and 54/33.75px in stories 02–03. Supporting scenes 04–11 contain no display callouts. These are master-canvas sizes; the final export halves them. At 300px across the 22px master type becomes about 3.2px, so the thumbnail preserves hierarchy, not complete brief-text readability.

## Layout

| Zone | Master-canvas placement | Structure |
| --- | --- | --- |
| Masthead | y24, height 204px | Date, census and ten region counts |
| UTC timeline | y244, height 48px | Four timed reports |
| Main report and map | y304, height 250px | 1.9:1 split; hero text beside its image, locator in upper-right |
| Further leads | y566, height 126px | Stories 02–03 in two columns, image beside copy |
| Supporting reports | y704, height 490px | Four columns by two 239px rows with fixed 125px illustration panels |
| Briefs | y1206, height 732px | Full-page width; two columns of 11 single-line rows below a 34px heading |
| Date check | y1956, height 60px | Red framed exclusion strip |

The brief grid spans the complete 1984px content width, with equal 974px columns, a 36px gutter and 10px row gaps. CSS column flow puts reports 12–22 on the left and 23–33 on the right without changing DOM reading order. Each row places its number, headline, middle dot, outlet and short status on one line; no headline wraps, ellipsis or scale transforms are used. Status is plain text, never a boxed badge. Thin rules extend across each entire column. Only 12px separates the supporting-card grid from the brief section.

Supporting cards 04–11 lock each scene to height 125px, min-height 125px and flex-shrink 0. They place a solid status badge 12px from the upper-left and the story number in the opposite corner. The complete SVG viewBox is fitted without cropping, followed by a concise Playfair headline and outlet. These cards have no summary paragraph or large numeral panel. Their text bodies retain 12px padding on every side.

## Illustration and geography

Eleven original SVG scenes combine event-specific silhouettes, tonal depth and subtle turbulence texture. Taiwan and Australia use distinct country and ballot scenes. Kamchatka uses a quake scene; the Tiangong handover uses a station scene.

The upper-right navy locator uses 119 checked-in Natural Earth land polygons, 30-degree graticules, ten numbered terrestrial story pins, 22 small white brief dots and a separate numbered orbital inset for story 11. The orbit explanation sits below the SVG in the map caption. Geographic positions share a 2.2px-per-degree equirectangular scale in a compact 840×350 viewBox. Pin centres stay at their stored coordinates. All eleven Inter numerals are centred in their circles with central SVG baselines; there are no offset labels, place names, leader lines or decorative orbit shapes over the coastlines. Their getBBox bounds do not overlap. `GEOGRAPHY.md` records provenance and projection details.

Region hues identify locations and story markers. Illustrated-story attribution uses a separate solid-fill vocabulary: OFFICIAL green, REPORTED maroon and CLAIM brown. Each illustrated-story badge retains its word as well as its colour. The two-column list uses named sources plus explicit Reported, Official or Claim words in plain text; status remains recorded for every story in stories.json.

## Export and verification

Chromium captures the embedded document at 2048 × 2048. Sharp reproduces the shared helper's Lanczos3 resize/encoding stage before a final explicit 256-colour quantization with no additional dithering. A separate non-indexed resize provides the independent quality reference. The export must remain below 420,000 bytes and preserve measured text-edge contrast against that lossless resize. The entrypoint uses only Node standard-library calls to validate and copy the checked-in PNG.

`audit_broadsheet.py --render` checks deterministic captures, type and layout contracts, SVG and DOM geometry, font loading, zero network requests, entrypoint output hashes and negative regression controls. Its optional `--sources` mode binds reports to saved publisher bodies and dates. Local technical checks do not establish an official grade or a critic score.
