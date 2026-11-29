"""Render the authored poster in Chromium at 2048 px, then reduce with Lanczos3."""

import base64
import hashlib
import json
from pathlib import Path
import sys

from PIL import Image
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / ".makefun-kit"


def render():
    EVIDENCE.mkdir(exist_ok=True)
    data = json.loads((ROOT / "stories.json").read_text(encoding="utf-8"))
    template = (ROOT / "artwork.html").read_text(encoding="utf-8")
    font = (ROOT / "assets/fonts/Anton-Regular.ttf").read_bytes()
    if font[:4] != b"\x00\x01\x00\x00" or "/*DISPLAY_FONT*/" not in template:
        raise RuntimeError("The local Anton font or its template marker is invalid")
    template = template.replace("/*DISPLAY_FONT*/", base64.b64encode(font).decode("ascii"))
    document = template.replace("/*NEWS_DATA*/null", json.dumps(data, ensure_ascii=False))
    document = document.replace("/*WORLD_LAND*/null", (ROOT / "world-land.json").read_text(encoding="utf-8"))
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 2048, "height": 2048}, device_scale_factor=1)
        requests, errors = [], []
        page.on("request", lambda request: requests.append(request.url))
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("**/*", lambda route: route.abort())
        page.set_content(document, wait_until="load")
        page.evaluate("document.fonts.ready")
        display_font_loaded = page.evaluate('''() => [...document.fonts].some(
            face => face.family === 'Anton Editorial' && face.status === 'loaded')''')
        if not display_font_loaded:
            raise RuntimeError("The local Anton display font did not load")
        audit = page.evaluate("auditPoster()")
        audit["display_font_loaded"] = display_font_loaded
        audit["network_requests"] = requests
        audit["runtime_errors"] = errors
        audit["browser"] = browser.version
        audit["raster_size"] = [2048, 2048]
        (EVIDENCE / "geometry.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
        (EVIDENCE / "artwork.html").write_text(document, encoding="utf-8")
        page.screenshot(path=str(EVIDENCE / "poster-2048.png"), animations="disabled")
        browser.close()
    if errors or requests:
        raise RuntimeError(f"Unexpected browser activity: {errors}, {requests}")
    if audit["clipped"] or audit["overlaps"] or audit["outside"] or audit["pinCollisions"]:
        raise RuntimeError("Poster geometry failed; see .makefun-kit/geometry.json")
    if audit["min_body_px"] < 24 or audit["body_padding_min"] < 24:
        raise RuntimeError("Poster type or padding is below the editorial floor")
    with Image.open(EVIDENCE / "poster-2048.png") as original:
        final = original.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
        final.save(ROOT / "entry.png", optimize=True, compress_level=9)
        final.resize((300, 300), Image.Resampling.LANCZOS).save(EVIDENCE / "thumbnail-300.png")
    if (ROOT / "entry.png").stat().st_size >= 900_000:
        raise RuntimeError("entry.png must remain below 900 KB")
    provenance = {
        "artifact": "entry.png",
        "origin": "Original authored HTML, CSS and layered SVG with local story data and attributed Natural Earth coastline coordinates; no generated or sourced raster artwork.",
        "direction": "User-requested Modern Bento Editorial for Saturday 28 November 2026.",
        "canvas": [2048, 2048],
        "output": [1024, 1024],
        "downsample": "Pillow Lanczos3, RGB PNG",
        "image_sha256": hashlib.sha256((ROOT / "entry.png").read_bytes()).hexdigest(),
        "source_sha256": {
            name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            for name in ("artwork.html", "stories.json", "render.py", "world-land.json", "prepare_map.py", "assets/fonts/Anton-Regular.ttf", "assets/fonts/OFL-Anton.txt")
        },
    }
    (ROOT / "entry.provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    print(f"entry.png: 1024x1024, {(ROOT / 'entry.png').stat().st_size} bytes; "
          f"{audit['text_nodes']} measured words, zero overlaps, zero clipping")


if __name__ == "__main__":
    render()
