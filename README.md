# Saturday 28 November 2026: 23 stories, 10 regions, 21 fields, 11 drawn scenes, UTC timeline and a date check

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/argaromit-lab/project-saturday-atlas/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

An original editorial infographic covering 23 dated reports across 10 geographic and orbital bands and 21 subjects. The image itself is the entry: `main.ts` copies its checked-in PNG to the requested output directory without network access or runtime dependencies.

## Reproduce

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The checked-in output is `entry.png` (1024×1024, PNG). To rebuild it locally, run `python render.py` with Pillow, Playwright and its Chromium installed. The renderer combines the authored `artwork.html` and `stories.json`, captures 2048×2048 pixels in Chromium, and downsamples with Lanczos3. None of those development dependencies is needed by the entry program.

## Sources and method

The visible image attributes reported claims and distinguishes official statements from independent findings. Every report has a source URL, event date and date rationale in `stories.json`. The three equal leads cover civilian harm in Myanmar, the Afghan school explosion and Russia's attributed drone tally; eight support scenes and twelve briefs broaden the coverage. The Victoria report is explicitly a poll-closing snapshot. The date check separates Spain's following-day election from Saturday's news.

Local verification evidence is retained in the ignored `.makefun-kit/` directory. It is not an official make.fun score. Transcript packaging and the platform's authorship checks occur at the submission checkpoint.

The local technical checks pass, including isolated Linux Node 22 runs, image integrity, deterministic rendering, text geometry and blind OCR. The comparative visual target remains unmet; this is a local review checkpoint.

This image was authored for [make.fun's 28 November 2026 news-image competition](https://make.fun/bounty/news-image-20261128). It is not an official publication of any cited outlet.
