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
  supporting: {fontFamily: "EditorialSerif", fontSize: "28px", lineHeight: "32px", fontWeight: 700}
  brief: {fontFamily: "EditorialSans", fontSize: "32px", lineHeight: "38px"}
  brief-source-attribution: {fontFamily: "EditorialSans", fontSize: "22px", lineHeight: "38px"}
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
  brief-number-gap: "14px"
  brief-line-track: "40px"
---

# Design System: World News Digest

The Classic Broadsheet composition presents 33 reports from 28 November 2026 across ten geographic and orbital regions and nineteen subjects. A main report beside the upper-right world locator, two compact leads, eight supporting illustrated stories and 22 full-width brief lines share a 2048 × 2048 master canvas delivered at 1024 × 1024.

Warm paper, narrow rules and square illustration panels organize the page. Story containers have no offset shadows. Colour belongs to narrative scenes, the geographic locator, region markers and explicit attribution labels.

## Typography

The renderer embeds Playfair Display Bold and Bold Italic as EditorialSerif, Oswald Bold as DisplayCondensed and Inter Regular as EditorialSans. All four faces must load before capture. The centered masthead sets November in maroon italic; report copy is left aligned.

The main headline uses 48/54px, two compact leads use 32/34px and supporting headlines use 28/32px, at most two lines. Brief headlines use 32/38px, a 45.45% increase from the former list; their inline source and attribution use 22/38px. Brief numbering uses 28/38px. Oswald callout values remain 1.6 times their descriptors: 96/60px in story 01 and 54/33.75px in stories 02–03. Supporting scenes 04–11 contain no display callouts. These are master-canvas sizes; the final export halves them.

## Layout

| Zone | Master-canvas placement | Structure |
| --- | --- | --- |
| Masthead | y24, height 204px | Date, census and ten region counts |
| UTC timeline | y244, height 48px | Four timed reports |
| Main report and map | y304, height 250px | 1.9:1 split; hero text beside its image, locator in upper-right |
| Further leads | y566, height 126px | Stories 02–03 in two columns, image beside copy |
| Supporting reports | y704, height 304px | Four columns by two rows with 52px clean illustration bands |
| Briefs | y1024, height 914px | Full-page width; 22 single-line rows below a 34px heading |
| Date check | y1956, height 60px | Red framed exclusion strip |

Each brief spans the 1984px page width. Number, headline and right-aligned smaller source share one baseline; no headline wraps, ellipsis or scale transforms are used. Repeated boxed status labels are removed from the list. Official and Claim remain inline words and the footer explains how ordinary named-source reporting is attributed. Thin row rules support scanning.

Supporting cards 04–11 place a solid status badge in the upper-left of the illustration band and the story number in the opposite corner. A clean event illustration sits between them, followed by a concise Playfair headline and outlet. These cards have no summary paragraph or large numeral panel. Their text bodies retain 12px horizontal insets.

## Illustration and geography

Eleven original SVG scenes combine event-specific silhouettes, tonal depth and subtle turbulence texture. Taiwan and Australia use distinct country and ballot scenes. Kamchatka uses a quake scene; the Tiangong handover uses a station scene.

The upper-right navy locator uses 119 checked-in Natural Earth land polygons, 30-degree graticules, ten numbered terrestrial story pins, 22 brief dots and a separate numbered orbital inset for story 11. The orbit explanation sits below the SVG in the map caption. Geographic positions share a 2.2px-per-degree equirectangular scale in a compact 840×350 viewBox. Pin centres stay at their stored coordinates; the nearby Russia and Israel numeral labels are offset vertically to avoid glyph overlap. Numbered pins correspond directly to story numbers, without place-label leader lines. `GEOGRAPHY.md` records provenance and projection details.

Region hues identify locations and story markers. Illustrated-story attribution uses a separate solid-fill vocabulary: OFFICIAL green, REPORTED maroon and CLAIM brown. Each illustrated-story badge retains its word as well as its colour. The full-width list uses named sources plus explicit Official/Claim words in plain text; status remains recorded for every story in stories.json.

## Export and verification

Chromium captures the embedded document at 2048 × 2048. Sharp resizes with Lanczos3 and encodes a 256-colour indexed PNG without dithering. The export must remain below 420,000 bytes and preserve measured text-edge contrast against the lossless resize. The entrypoint uses only Node standard-library calls to validate and copy the checked-in PNG.

`audit_broadsheet.py --render` checks deterministic captures, type and layout contracts, SVG and DOM geometry, font loading, zero network requests, entrypoint output hashes and negative regression controls. Its optional `--sources` mode binds reports to saved publisher bodies and dates. Local technical checks do not establish an official grade or a critic score.
