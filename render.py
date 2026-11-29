"""Render the authored poster in Chromium at 2048 px, then reduce with Lanczos3."""

import argparse
import base64
import hashlib
import json
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / ".makefun-kit"
FONT_FILES = {
    "FONT_PLAYFAIR_BOLD": "PlayfairDisplay-Bold.ttf",
    "FONT_PLAYFAIR_ITALIC": "PlayfairDisplay-Italic.ttf",
    "FONT_FRAUNCES": "Fraunces-Black.ttf",
    "FONT_OSWALD": "Oswald-Bold.ttf",
    "FONT_INTER": "Inter-Regular.ttf",
}


def build_document():
    data = json.loads((ROOT / "stories.json").read_text(encoding="utf-8"))
    template = (ROOT / "artwork.html").read_text(encoding="utf-8")
    for marker, filename in FONT_FILES.items():
        font = (ROOT / "fonts" / filename).read_bytes()
        token = f"/*{marker}*/"
        if font[:4] not in (b"\x00\x01\x00\x00", b"OTTO") or token not in template:
            raise RuntimeError(f"Invalid local TrueType font or template marker: {filename}")
        template = template.replace(token, base64.b64encode(font).decode("ascii"))
    document = template.replace("/*NEWS_DATA*/null", json.dumps(data, ensure_ascii=False))
    return document.replace("/*WORLD_LAND*/null", (ROOT / "world-land.json").read_text(encoding="utf-8"))


def render(inspect_only=False):
    EVIDENCE.mkdir(exist_ok=True)
    document = build_document()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 2048, "height": 2048}, device_scale_factor=1)
        requests, errors = [], []
        page.on("request", lambda request: requests.append(request.url))
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("**/*", lambda route: route.abort())
        page.set_content(document, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.wait_for_function("window.mapLabelsReady === true")
        font_checks = page.evaluate('''() => ({
            EditorialSerif: document.fonts.check('700 52px "EditorialSerif"'),
            EditorialSerifItalic: document.fonts.check('italic 700 105px "EditorialSerif"'),
            DisplayCondensed: document.fonts.check('700 76px "DisplayCondensed"'),
            MastheadSerif: document.fonts.check('900 135px "MastheadSerif"'),
            EditorialSans: document.fonts.check('400 24px "EditorialSans"')
        })''')
        font_faces = page.evaluate('''() => [...document.fonts].map(face => ({
            family:face.family, weight:face.weight, style:face.style, status:face.status
        }))''')
        audit = page.evaluate("auditPoster()")
        audit["font_checks"] = font_checks
        audit["font_faces"] = font_faces
        audit["network_requests"] = requests
        audit["runtime_errors"] = errors
        audit["browser"] = browser.version
        audit["raster_size"] = [2048, 2048]
        (EVIDENCE / "geometry.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
        (EVIDENCE / "artwork.html").write_text(document, encoding="utf-8")
        page.screenshot(path=str(EVIDENCE / "poster-2048.png"), animations="disabled")
        browser.close()
    with Image.open(EVIDENCE / "poster-2048.png") as original:
        final = original.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
        final.save(EVIDENCE / "seven-preview.png", optimize=True, compress_level=9)
        final.resize((300, 300), Image.Resampling.LANCZOS).save(EVIDENCE / "thumbnail-300.png")
    if inspect_only:
        print(json.dumps({"font_checks": font_checks, "geometry": {key: len(audit[key]) for key in ("clipped", "overlaps", "outside", "pinCollisions")}, "preview": ".makefun-kit/seven-preview.png"}, indent=2))
        return audit
    if not all(font_checks.values()) or len(font_faces) != 5 or any(face["status"] != "loaded" for face in font_faces):
        raise RuntimeError("The five local editorial font faces did not all load")
    if errors or requests:
        raise RuntimeError(f"Unexpected browser activity: {errors}, {requests}")
    if audit["clipped"] or audit["overlaps"] or audit["outside"] or audit["pinCollisions"]:
        raise RuntimeError("Poster geometry failed; see .makefun-kit/geometry.json")
    if len(audit["briefLayout"]["rows"]) != 22 or audit["briefLayout"]["issues"]:
        raise RuntimeError("Brief alignment or 8px row clearance failed; see .makefun-kit/geometry.json")
    if audit["min_body_px"] < 20 or audit["body_padding_min"] < 24:
        raise RuntimeError("Poster type or padding is below the editorial floor")
    if (EVIDENCE / "seven-preview.png").stat().st_size >= 900_000:
        raise RuntimeError("The new image must remain below 900 KB")
    (ROOT / "entry.png").write_bytes((EVIDENCE / "seven-preview.png").read_bytes())
    source_files = ["artwork.html", "stories.json", "render.py", "world-land.json", "prepare_map.py"]
    source_files.extend(str(path.relative_to(ROOT)).replace("\\", "/") for path in sorted((ROOT / "fonts").glob("*")) if path.is_file())
    provenance = {
        "artifact": "entry.png",
        "origin": "Original authored HTML, CSS and layered SVG with local story data and attributed Natural Earth coastline coordinates; no generated or sourced raster artwork.",
        "direction": "User-requested seven-item editorial upgrade: expressive serif date, nine Playfair headlines, Oswald callouts, 31 dated reports, two brief columns and a 31-story geographic locator.",
        "canvas": [2048, 2048],
        "output": [1024, 1024],
        "downsample": "Pillow Lanczos3, RGB PNG",
        "image_sha256": hashlib.sha256((ROOT / "entry.png").read_bytes()).hexdigest(),
        "source_sha256": {
            name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            for name in source_files
        },
    }
    (ROOT / "entry.provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    print(f"entry.png: 1024x1024, {(ROOT / 'entry.png').stat().st_size} bytes; "
           f"{audit['text_nodes']} measured words, zero overlaps, zero clipping")
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inspect", action="store_true", help="Save a draft preview and diagnostics without replacing entry.png")
    render(inspect_only=parser.parse_args().inspect)
