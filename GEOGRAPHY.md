# Geographic artwork data

Made with Natural Earth.

`world-land.json` contains compact WGS84 longitude/latitude rings derived from Natural Earth's 1:110m physical-land GeoJSON. This cartographic data is public domain under the provider's published terms; the original editorial illustrations and rendering code are authored in this repository.

- Data source: https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson
- Provider terms: https://www.naturalearthdata.com/about/terms-of-use/
- Downloaded source SHA-256: `9e0729ee253ca7d7a5c4ae9395fb1902264c5377c52e224d13dd85010e2835d9`.
- Prepared asset: 119 land polygons, 4,474 vertices, coordinates rounded to 0.001 degree. Antarctica is outside the displayed extent, which is longitude −180…180 and latitude −60…85. The unmodified raw download stays outside the repository in the development kit.

Normal rendering uses the checked-in compact asset and makes no network request. To regenerate it from the original external GeoJSON, run `python prepare_map.py <path-to-ne_110m_land.geojson>`. The authored converter validates polygonal input and rejects an unsplit antimeridian crossing before writing the prepared data.

The world-map projection is equirectangular, using the same 2.2 pixels/degree for longitude and latitude in SVG coordinates. It maps longitude/latitude to `(24+(longitude+180)*2.2, 16+(85-latitude)*2.2)` within the broadsheet's `840×350` SVG viewBox. The lower-right locator scales this viewBox uniformly inside its 36% share of the bottom zone. Graticules are drawn every 30 degrees. Ten numbered terrestrial circles and 22 small white brief dots are centred directly on each story's stored coordinates, with no hidden positional offset applied to a pin or numeral. All eleven numeric labels use Inter with a central baseline, including the nearby Russia and Israel pins; their visible glyph ink does not overlap. The complete getBBox is retained for clipping, while Canvas TextMetrics excludes empty font ascent/descent when comparing visible ink. A deliberately overprinted-number probe verifies that real collisions still fail. Story 11 uses an explicitly separate orbital inset. Pin numbers match the illustrated story numbers; place names, label leaders and decorative orbit shapes are omitted from the map. The caption links pins to illustrated cards and dots to briefs.

Taiwan and Australia/Tasmania illustration silhouettes are cropped from the same land polygons and scaled uniformly to their existing illustration viewports. All other illustration shapes are original authored vector compositions. These are editorial location graphics, not surveying, navigation or boundary determinations; 1:110m coastlines are generalized for this output scale.
