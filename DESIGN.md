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
  lead: {fontFamily: "EditorialSerif", fontSize: "38px", lineHeight: "44px", fontWeight: 700}
  supporting: {fontFamily: "EditorialSerif", fontSize: "26px", lineHeight: "32px", fontWeight: 700}
  brief: {fontFamily: "EditorialSans", fontSize: "22px", lineHeight: "30px"}
  brief-source-status: {fontFamily: "EditorialSans", fontSize: "22px", lineHeight: "30px"}
  source-status: {fontFamily: "EditorialSans", fontSize: "21px", lineHeight: "28px"}
  lead-value: {fontFamily: "DisplayCondensed", fontSize: "96px", lineHeight: "100px", fontWeight: 700}
  lead-descriptor: {fontFamily: "DisplayCondensed", fontSize: "60px", lineHeight: "64px"}
  supporting-value: {fontFamily: "DisplayCondensed", fontSize: "54px", lineHeight: "56px", fontWeight: 700}
  supporting-descriptor: {fontFamily: "DisplayCondensed", fontSize: "33.75px", lineHeight: "36px"}
spacing:
  page-inset: "32px"
  lead-gap: "28px"
  supporting-column-gap: "24px"
  supporting-row-gap: "16px"
  brief-column-gap: "26px"
  brief-row-gap: "16px"
  brief-metadata-gap: "4px"
---

# Design System: World News Digest

The Classic Broadsheet composition presents 33 reports from 28 November 2026 across ten geographic and orbital regions and nineteen subjects. Three lead reports, eight supporting illustrated stories and 22 briefs share a 2048 × 2048 master canvas delivered at 1024 × 1024.

Warm paper, narrow rules and square illustration panels organize the page. Story containers have no offset shadows. Colour belongs to narrative scenes, the geographic locator, region markers and explicit attribution labels.

## Typography

The renderer embeds Playfair Display Bold and Bold Italic as EditorialSerif, Oswald Bold as DisplayCondensed and Inter Regular as EditorialSans. All four faces must load before capture. The centered masthead sets November in maroon italic; report copy is left aligned.

Lead headlines use 38/44px and supporting headlines 26/32px. Brief headlines, outlet names and status words for reports 12–33 use 22/30px; other source/status labels retain 21/28px. Brief numbering uses 23/30px. Oswald callout values are 1.6 times their descriptors: 96/60px for leads and 54/33.75px for supporting scenes. These are master-canvas sizes; the final export halves them.

## Layout

| Zone | Master-canvas placement | Structure |
| --- | --- | --- |
| Masthead | y24, height 204px | Date, census and ten region counts |
| UTC timeline | y244, height 48px | Four timed reports |
| Leads | y312, height 390px | Three columns with 238px scenes |
| Supporting reports | y722, height 414px | Four columns by two rows with 126px scenes |
| Briefs and map | y1158, height 780px | 7:3 split; briefs in three columns of 8, 7 and 7 |
| Date check | y1956, height 60px | Red framed exclusion strip |

Each brief has a headline above a horizontal outlet/status pair, separated by 4px. Eight aligned row tracks replace the previous ten; the row gap is 16px, the column gutter is 26px, and the 30px line height gives the retained briefs more breathing room. Thin vertical and horizontal rules separate reports without enclosing every story in a card. Supporting cards 04–11 contain their headline and outlet/status row without a summary paragraph.

## Illustration and geography

Eleven original SVG scenes combine event-specific silhouettes, tonal depth and subtle turbulence texture. Taiwan and Australia use distinct country and ballot scenes. Kamchatka uses a quake scene; the Tiangong handover uses a station scene.

The navy locator uses 119 checked-in Natural Earth land polygons, 30-degree graticules, ten numbered terrestrial story pins, 22 brief dots and a separate orbital inset for story 11. Geographic positions share a 2.2px-per-degree equirectangular scale. Label leaders move the labels while leaving each pin at its actual stored coordinate. `GEOGRAPHY.md` records provenance and projection details.

Region hues identify locations and story markers. Attribution uses a separate solid-fill vocabulary: OFFICIAL green, REPORTED maroon and CLAIM brown. Each badge retains its word as well as its colour.

## Export and verification

Chromium captures the embedded document at 2048 × 2048. Sharp resizes with Lanczos3 and encodes a 256-colour indexed PNG without dithering. The export must remain below 420,000 bytes and preserve measured text-edge contrast against the lossless resize. The entrypoint uses only Node standard-library calls to validate and copy the checked-in PNG.

`audit_broadsheet.py --render` checks deterministic captures, type and layout contracts, SVG and DOM geometry, font loading, zero network requests, entrypoint output hashes and negative regression controls. Its optional `--sources` mode binds reports to saved publisher bodies and dates. Local technical checks do not establish an official grade or a critic score.
