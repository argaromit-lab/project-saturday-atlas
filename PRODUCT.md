# World News Digest

One dated international news infographic for Saturday 28 November 2026. Its purpose is to make the date, story hierarchy, attributed reporting and geographic coverage readable in a single square image.

## Platform

web

## Purpose and constraints

- **Platform:** a fixed-size web-authored composition using HTML, CSS and inline SVG. The deliverable is a static raster, with no interactive application flow.
- **Content authority:** `stories.json` is immutable for this handoff. It supplies the 16 stories, 10 geographic/orbital regions, 15 fields and 9 illustrated reports, including source URLs, attribution, event dates and date rationales. Seven additional stories appear as briefs.
- **Production:** the documented renderer combines `artwork.html` with the data, captures a 2048 × 2048 Chromium canvas and downsamples with Lanczos3 to a 1024 × 1024 PNG. The output requirement is under 900 KB; the local plan uses the stricter 900,000-byte ceiling. `main.ts` copies the checked-in PNG offline; rebuilding uses the development dependencies listed in `README.md`.
- **Visual commitment:** user-pinned Modern Bento Editorial with Swiss editorial influence. `DESIGN.md` records the implemented system; `.impeccable/design.json` supplies its extension metadata and component examples.

This handoff documents repository content, not independent verification of reporting or a fresh renderer test. Renderer provenance in `entry.provenance.json` remains with the main agent. The critic target of >90 is currently unmet; no visual approval, official score or source verification is claimed.
