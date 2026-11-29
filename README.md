# Saturday 28 November 2026: 16 stories, 10 regions, 15 fields, 9 drawn scenes, UTC timeline and a date check

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

An original Modern Bento Editorial infographic covering 16 dated reports across 10 geographic and orbital bands and 15 subjects. The image itself is the entry: `main.ts` copies its checked-in PNG to the requested output directory without network access or runtime dependencies.

## Reproduce

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The checked-in output is `entry.png` (1024×1024, PNG). To rebuild it locally, run `python render.py` with Pillow, Playwright and its Chromium installed. The renderer combines the authored `artwork.html` and `stories.json`, captures 2048×2048 pixels in Chromium, and downsamples with Lanczos3. `entry.provenance.json` records the artifact and source hashes. None of those development dependencies is needed by the entry program.

## Sources and method

The visible image distinguishes outlet reports, authorities' records and one side's claims. Every report has a source URL, event date and date rationale in `stories.json`. An asymmetric main card covers civilian harm in Myanmar; two stacked highlights cover the Afghan school explosion and Russia's attributed drone tally. Six illustrated bento cards and seven additional briefs complete the sixteen-story census. Six secondary summaries remain in the data while their complete headlines, sources and status badges receive the visible space. The Victoria report is explicitly a poll-closing snapshot. The date check separates Spain's following-day election from Saturday's news.

The authored canvas is 2048×2048 on warm alabaster. Headlines are 52 px for the main story, 38 px for the two highlights, 42 px for the six bento stories and 34 px for the seven briefs. Source labels are 32 px and status badges are 28 px; visible text is never smaller than 24 px before downsampling. Nine numbered map pins share their region colors with the corresponding story markers and have explicit place labels. `DESIGN.md` records the implemented visual system.

The nine scene callouts use local Anton with -0.02em tracking. The three lead values are exactly 1.6× their descriptors: 112/70 px for the main report and 80/50 px for the highlights; the first three header figures use 64/40 px. Supporting callouts use 48 px. `assets/fonts/Anton-Regular.ttf` is embedded during rendering, and its license is retained in `assets/fonts/OFL-Anton.txt`.

The nine original vector scenes use layered editorial silhouettes, with distinct Taiwan and Australian election artwork. The locator uses checked-in Natural Earth coastline coordinates, subtle30degreegraticules and numbered pins centred on the stored story coordinates. Taiwan and Australia/Tasmania silhouettes use the same geographic asset. `GEOGRAPHY.md` records the source, public-domain terms, projection and reproducible conversion; no network access is required to render the checked-in data.

Local verification evidence is retained in the ignored `.makefun-kit/` directory. It is not an official make.fun score. Transcript packaging and the platform's authorship checks occur at the submission checkpoint.

Local checks cover isolated Linux Node 22 execution without a network, image integrity, deterministic rendering, Chromium text geometry including SVG `getBBox()`, and blind OCR/thumbnail transcription. Their current results and independent critique logs are retained in `.makefun-kit/`. A technical pass is distinct from meeting the requested critic threshold or beating other entries; no official score is claimed for an unsubmitted local revision.

This image was authored for [make.fun's 28 November 2026 news-image competition](https://make.fun/bounty/news-image-20261128). It is not an official publication of any cited outlet.
