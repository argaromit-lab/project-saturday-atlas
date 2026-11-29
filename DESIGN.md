---
name: World News Digest
description: Modern Bento Editorial for a fixed square international news infographic.
colors:
  paper: "#F6F5F0"
  ink: "#141619"
  navy: "#0B1F33"
  gold: "#FFD66B"
  muted: "#474B50"
  white: "#FFFFFF"
  emerald: "#073E32"
  oxblood: "#4A1722"
  status-official: "#145A32"
  status-reported: "#8E2424"
  status-claim: "#6E3B1E"
typography:
  date: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "128px", fontWeight: 900, lineHeight: "128px", letterSpacing: "-0.02em"}
  main: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "52px", fontWeight: 800, lineHeight: "56px", letterSpacing: "-0.02em"}
  highlight: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "38px", fontWeight: 800, lineHeight: "43px", letterSpacing: "-0.6px"}
  bento: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "42px", fontWeight: 800, lineHeight: "46px", letterSpacing: "-0.35px"}
  brief: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "34px", fontWeight: 700, lineHeight: "38px", letterSpacing: "-0.6px"}
  source: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "32px", fontWeight: 600, lineHeight: "38px"}
  highlight-detail: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "30px", fontWeight: 400, lineHeight: "36px"}
  status: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "28px", fontWeight: 700, lineHeight: "32px"}
  footer-key: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "28px", fontWeight: 400, lineHeight: "32px"}
  map-place: {fontFamily: "Arial", fontSize: "28px", fontWeight: 700}
  label: {fontFamily: "Arial, Helvetica, sans-serif", fontSize: "24px", fontWeight: 700, lineHeight: "30px"}
  callout-main: {fontFamily: "Anton Editorial, sans-serif", fontSize: "112px", fontWeight: 400, lineHeight: 1, letterSpacing: "-0.02em"}
  callout-highlight: {fontFamily: "Anton Editorial, sans-serif", fontSize: "80px", fontWeight: 400, lineHeight: 1, letterSpacing: "-0.02em"}
  callout-metric-label: {fontFamily: "Anton Editorial, sans-serif", fontSize: "0.625em", fontWeight: 400, lineHeight: 1, letterSpacing: "-0.02em"}
  callout-bento: {fontFamily: "Anton Editorial, sans-serif", fontSize: "48px", fontWeight: 400, lineHeight: 1, letterSpacing: "-0.02em"}
  header-display-value: {fontFamily: "Anton Editorial, sans-serif", fontSize: "64px", fontWeight: 400, lineHeight: "56px", letterSpacing: "-0.02em"}
  header-display-label: {fontFamily: "Anton Editorial, sans-serif", fontSize: "40px", fontWeight: 400, lineHeight: "42px", letterSpacing: "-0.02em"}
rounded:
  card: "16px"
  scene: "13px"
  pill: "20px"
  status: "5px"
  date-check: "12px"
spacing:
  page-inset: "32px"
  column-gap: "20px"
  stack-gap: "16px"
  body-inline: "24px"
  body-block: "22px"
  chip-gap: "8px"
components:
  main-report: {backgroundColor: "{colors.white}", textColor: "{colors.ink}", rounded: "{rounded.card}", typography: "{typography.main}"}
  side-report: {backgroundColor: "{colors.white}", textColor: "{colors.ink}", rounded: "{rounded.card}", typography: "{typography.highlight}"}
  bento-report: {backgroundColor: "{colors.white}", textColor: "{colors.ink}", rounded: "{rounded.card}", typography: "{typography.bento}"}
  region-chip: {textColor: "{colors.white}", rounded: "{rounded.pill}", padding: "2px 13px", typography: "{typography.label}"}
  brief-row: {textColor: "{colors.ink}", typography: "{typography.brief}"}
  world-locator: {backgroundColor: "{colors.navy}", textColor: "{colors.white}", rounded: "{rounded.card}", padding: "15px 20px 10px"}
  metric-tile: {backgroundColor: "{colors.ink}", textColor: "{colors.white}", rounded: "{rounded.card}", padding: "17px 15px 18px"}
  date-check: {backgroundColor: "{colors.gold}", textColor: "{colors.ink}", rounded: "{rounded.date-check}", padding: "8px 16px", typography: "{typography.label}"}
  status-official: {backgroundColor: "{colors.status-official}", textColor: "{colors.white}", rounded: "{rounded.status}", padding: "1px 10px", typography: "{typography.status}"}
  status-reported: {backgroundColor: "{colors.status-reported}", textColor: "{colors.white}", rounded: "{rounded.status}", padding: "1px 10px", typography: "{typography.status}"}
  status-claim: {backgroundColor: "{colors.status-claim}", textColor: "{colors.white}", rounded: "{rounded.status}", padding: "1px 10px", typography: "{typography.status}"}
---

# Design System: World News Digest

## Overview

**Creative North Star: "Modern Bento Editorial"**

The user-pinned world combines Swiss editorial hierarchy with outlined modular cards on warm paper. A dominant emerald illustration leads the main report; two stacked dark side reports and six illustrated bento cards carry gold callouts above white text bodies. Seven briefs and a navy world locator with nine named places complete the composition.

This is a fixed square infographic for reading, authored at 2048 × 2048 and delivered at half scale. The dated census remains exactly 16 stories, 10 geographic/orbital regions, 15 fields and 9 scenes, with story truth retained in `stories.json`.

**Key Characteristics:**
- Asymmetric lead hierarchy, then a regular three-by-two bento grid.
- Solid ink outlines and offset shadows, softened by rounded corners.
- Large sans-serif type, dark vector scenes and gold callouts.
- Distinct geographic and attribution encodings on a fixed square canvas.

## Colors

Primary emerald anchors the main scene; secondary gold emphasizes callouts and the date check. Oxblood and navy distinguish the side scenes, with navy reused by the locator. Neutral paper, ink, white and muted text hold the editorial structure. The six supporting scene grounds and ten region hues remain defined in `artwork.html`; they are not interchangeable accent variants.

**The Separate Encodings Rule.** Region hues belong to region chips, numbered story markers and map pins. Attribution uses the separate OFFICIAL, REPORTED and CLAIM word-and-fill vocabulary; preserve both the word and its assigned fill.

The YAML owns the extracted primitives. Sidecar tonal ramps are generated inspection aids, not additional approved artwork colors.

## Typography

Arial with Helvetica and sans-serif fallbacks carries the narrative composition; SVG place labels explicitly use Arial. The nine illustrated-story callouts and the first three header figures use the checked-in Anton font, embedded as a data URL by the renderer. Its heavy condensed letterforms use their native weight 400 without synthetic bold and tracking of -0.02em. Lead values and descriptors share a baseline with an exact 1.6:1 font-size ratio: 112/70px in the main scene and 80/50px in the highlights. The corresponding header values and labels use 64/40px; their source captions retain Arial at 24px. Bento callouts use 48px Anton. The frontmatter records the headline hierarchy, semibold source lines, side-report details, bold status badges, footer-key text and map place labels. Narrative content is left aligned. Footer-key badges use the status role, while its explanatory text uses the footer-key role. Source lines retain the darker secondary text treatment present in the artwork.

**The Half-Scale Rule.** Treat all documented pixel sizes as 2048-canvas values. Final raster sizes are half those values; retain the authored 24px minimum rather than shrinking type to fit content.

## Layout

Absolute poster zones sit inside the shared page inset; there is no responsive breakpoint or alternate mobile composition. Header: y24–310, with a 1080px identity column, remaining dashboard column and 28px gap. Leads: y325–910, a 46/54 split with two stacked side reports. Bento grid: y925–1470, three columns by two rows with 90px illustrated headers. Briefs and locator: y1485–1945, a 55/45 split. Footer: y1960–2032, aligned to that same split.

Column and stack gaps follow the frontmatter. Main and side text bodies use the recorded body padding; bento bodies tighten to 10px 24px 12px. The two side-report illustrations retain their size and move 30px upward inside their scenes to leave room for the larger display values. Nine numbered locator pins correspond only to illustrated stories; each now has an explicit SVG place label connected by a gold leader line through the original anchor and pin. The header contains ten region chips, four metric tiles and a UTC rail.

## Elevation & Depth

Depth is structural: story cards, metric tiles and the locator use a crisp ink offset shadow (`4px 4px 0 var(--ink)`) and solid outline (`2px solid var(--ink)`). Scene fills provide tonal contrast within the cards. The date-check strip has an outline without a shadow.

**The Solid Offset Rule.** Preserve the hard offset shadow with zero blur on the existing elevated components.

## Shapes

Use the frontmatter's card radius for outer containers and scene radius for the illustrated corners that meet them. Region chips, UTC labels and story markers use pill/circular geometry; status badges use the smaller status radius. The date-check strip retains its own radius. These are existing roles, not one universal rounding treatment.

## Components

- **Main report:** emerald illustration above a white body; 264px scene, dominant headline, supporting sentence, source and status.
- **Side reports:** oxblood then navy scenes occupy 38% of each horizontal card; the white body holds the smaller headline, sentence and attribution. The drone total retains its CLAIMED callout and CLAIM badge.
- **Bento reports:** six dark illustrated headers with prominent gold callouts; white bodies show complete headlines, sources and statuses. Their supporting summaries remain in the data rather than appearing in these cards.
- **Region chips and markers:** ten counted region chips use the same region mapping as numbered story markers and locator pins. They are static labels.
- **Briefs:** seven divider-separated rows, each with a numbered marker, single-line headline, source and status.
- **World locator:** navy outlined container, pale Natural Earth coastline geometry, subtle30degreegraticules, nine numbered pins, nine white SVG place labels, gold leader lines and a map note. One equirectangular projection positions coastlines, grid and pin centres from longitude/latitude; circle centres are not displaced for label fitting. Place labels use a 5px navy stroke with `paint-order: stroke` to preserve contrast over land. Story coordinates and region colors are preserved; `GEOGRAPHY.md` records the cartographic data and projection.
- **Header and footer:** four metric tiles use ink, gold, pale blue and white surfaces; the UTC rail, date-check strip and attribution legend finish the reading structure. These are static editorial elements with no hover, focus or motion states.

## Do's and Don'ts

- Do preserve the user-pinned Modern Bento Editorial world and its asymmetric lead hierarchy.
- Do keep the fixed 2048 × 2048 composition, three-by-two bento grid, seven briefs and nine illustrated-story locator pins.
- Do preserve the authored type hierarchy and 24px minimum before half-scale export.
- Do retain complete headlines, source lines and explicit attribution words from the immutable story data.
- Do preserve the nine named SVG place labels and their gold leader lines, retaining every story coordinate and region color; position pin centres through the shared geographic projection.
- Do keep layered scene details inside the existing illustration SVG viewports. Keep Taiwan and Australia distinct, with paper entering their ballot boxes and country silhouettes rather than matching checkmarks.
- Don't repurpose region hues as attribution states or add pins for the seven unillustrated briefs.
- Don't introduce responsive app navigation, controls or motion into this static raster composition.
- Don't treat this documentation as visual approval, independent source verification or a passed critic target.
