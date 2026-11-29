# Saturday 28 November 2026: 33 world reports and 11 illustrated stories

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

An original Classic Broadsheet infographic covering 33 dated reports across 10 geographic and orbital regions and 19 subjects. A main report beside a top-right world locator, two further leads, eight supporting illustrated stories and 22 full-width brief rows share one square canvas. The image itself is the entry: `main.ts` validates and copies its checked-in PNG to the requested output directory without network access or runtime dependencies.

## Reproduce

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The checked-in output is `entry.png` (1024×1024, indexed PNG, below 420,000 bytes). To rebuild it locally, run `python render.py` with Pillow, Playwright, its Chromium and Node's Sharp installed. The renderer combines the authored `artwork.html` and `stories.json`, embeds local fonts and coastline data, captures 2048×2048 pixels in Chromium, then uses `compress.mjs` for a Lanczos3 resize and a 256-colour PNG without dithering. `entry.provenance.json` records the artifact hash, source hashes with text newlines normalized to LF, and measured compression quality. None of those development dependencies is needed by the entry program.

## Sources and method

The visible image distinguishes outlet reports, authorities' records and one side's claims. Every report has a source URL, event date and date rationale in `stories.json`. Three lead stories cover civilian harm in Myanmar, the Afghan school explosion and Russia's attributed drone tally. Stories 04–11 use a clean illustration band, solid attribution badge in its upper-left corner, a headline of at most two lines and the named outlet. Their illustration bands have no large display callout or summary paragraph. The 22 briefs each occupy one full-width line with their number, headline and smaller source; Official and Claim remain explicit inline words, while ordinary reports use their outlet name. Repeated boxed badges are omitted from the list. Six secondary briefs were removed while retaining every region and subject; `original_id` preserves evidence bindings when reports are renumbered. The Victoria report is a poll-closing snapshot. The date check separates Spain's 29 November election and the 30 November Duterte trial from Saturday's news.

The authored canvas is 2048×2048 on warm newspaper paper. Playfair headlines are 48 px for story 01, 32 px for stories 02–03 and 28 px for stories 04–11. Brief headlines are 32 px, 45.45% larger than the former 22 px list, with a 38 px line height; sources and inline attribution are 22 px. These are master-canvas sizes before half-scale export. The 22 lower rows each span 1984 px. `DESIGN.md` records the implemented visual system.

Four local font faces are embedded during rendering: Playfair Display Bold and Bold Italic, Oswald Bold and Inter Regular. Oswald callouts appear only in stories 01–03: 96/60 px for the main report and 54/33.75 px for the two compact leads. Font files and their licences are retained in `fonts/`.

The eleven original vector scenes use layered editorial silhouettes and textures, with distinct Taiwan and Australian election artwork, a quake scene and a space-station scene. The upper-right locator uses checked-in Natural Earth coastline coordinates, 30-degree graticules, ten numbered terrestrial pins and 22 brief markers centred on stored coordinates. Story 11 has a separate orbital inset. Numbered pins correspond directly to the illustrated-story numbers, without crossing place-label leaders. Taiwan and Australia/Tasmania silhouettes use the same geographic asset. `GEOGRAPHY.md` records the source, public-domain terms, projection and reproducible conversion; no network access is required to render the checked-in data.

Local verification evidence is retained in the ignored `.makefun-kit/` directory. It is not an official make.fun score. Transcript packaging and the platform's authorship checks occur at the submission checkpoint.

Run `python audit_broadsheet.py --render` to check two deterministic renders, image integrity, compression effects on text edges, Chromium text geometry including SVG `getBBox()`, font loading, source/status alignment and deliberate layout regressions. `--sources` additionally checks saved publisher evidence and fetches uncached pages when available. Local evidence and earlier critique logs are retained in `.makefun-kit/`. A technical pass is distinct from an official grade or meeting a critic threshold; no official score is claimed for an unsubmitted revision.

This image was authored for [make.fun's 28 November 2026 news-image competition](https://make.fun/bounty/news-image-20261128). It is not an official publication of any cited outlet.
