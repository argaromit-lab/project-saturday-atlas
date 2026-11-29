"""Render the authored poster in Chromium at 2048 px, then reduce with Lanczos3."""

import argparse
import base64
import hashlib
import json
import subprocess
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / ".makefun-kit"
FONT_FILES = {
    "FONT_PLAYFAIR_BOLD": "PlayfairDisplay-Bold.ttf",
    "FONT_PLAYFAIR_ITALIC": "PlayfairDisplay-Italic.ttf",
    "FONT_OSWALD": "Oswald-Bold.ttf",
    "FONT_INTER": "Inter-Regular.ttf",
}


def source_sha256(path):
    """Hash text with Git's LF newlines so provenance survives a checkout."""
    raw = path.read_bytes()
    if path.suffix.lower() in {".html", ".json", ".py", ".mjs", ".txt"}:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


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


def render(inspect_only=False, colours=256):
    EVIDENCE.mkdir(exist_ok=True)
    document = build_document()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True, args=[
            '--disable-dev-shm-usage', '--no-sandbox', '--font-render-hinting=none'])
        page = browser.new_page(viewport={"width": 2048, "height": 2048}, device_scale_factor=1)
        requests, errors = [], []
        page.on("request", lambda request: requests.append(request.url))
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        page.route("**/*", lambda route: route.abort())
        page.set_content(document, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.wait_for_function("window.mapLabelsReady === true")
        font_checks = page.evaluate('''() => ({
            EditorialSerif: document.fonts.check('700 52px "EditorialSerif"'),
            EditorialSerifItalic: document.fonts.check('italic 700 105px "EditorialSerif"'),
            DisplayCondensed: document.fonts.check('700 76px "DisplayCondensed"'),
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
    preview = EVIDENCE / "broadsheet-preview.png"
    encoded = subprocess.run(
        ["node", str(ROOT / "compress.mjs"), str(EVIDENCE / "poster-2048.png"), str(preview), str(colours)],
        cwd=ROOT, check=True, capture_output=True, text=True, encoding="utf-8")
    audit["compression"] = json.loads(encoded.stdout)
    (EVIDENCE / "geometry.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    with Image.open(preview) as final:
        final.convert("RGB").resize((300, 300), Image.Resampling.LANCZOS).save(EVIDENCE / "thumbnail-300.png")
    if inspect_only:
        print(json.dumps({"font_checks": font_checks, "geometry": {key: len(audit[key]) for key in ("clipped", "overlaps", "outside", "pinCollisions", "badgeCollisions")}, "brief_issues": audit["briefLayout"]["issues"], "compression": audit["compression"], "preview": str(preview.relative_to(ROOT))}, indent=2))
        return audit
    if not all(font_checks.values()) or len(font_faces) != 4 or any(face["status"] != "loaded" for face in font_faces):
        raise RuntimeError("The four local editorial font faces did not all load")
    if errors or requests:
        raise RuntimeError(f"Unexpected browser activity: {errors}, {requests}")
    if any(audit[key] for key in ("clipped", "overlaps", "outside", "pinCollisions", "badgeCollisions", "hidden")):
        raise RuntimeError("Poster geometry failed; see .makefun-kit/geometry.json")
    if len(audit["briefLayout"]["rows"]) != 22 or audit["briefLayout"]["issues"]:
        raise RuntimeError("Single-line brief layout failed; see .makefun-kit/geometry.json")
    if audit["min_body_px"] < 21 or audit["story_count"] != 33 or audit["region_sum"] != 33 or audit["shadowed"]:
        raise RuntimeError("Broadsheet type, census or no-shadow contract failed")
    if preview.stat().st_size >= 420_000:
        raise RuntimeError("The indexed PNG must remain below 420 KB")
    (ROOT / "entry.png").write_bytes(preview.read_bytes())
    source_files = ["artwork.html", "stories.json", "render.py", "compress.mjs", "world-land.json", "prepare_map.py"]
    source_files.extend(str(path.relative_to(ROOT)).replace("\\", "/") for path in sorted((ROOT / "fonts").glob("*")) if path.is_file())
    provenance = {
        "artifact": "entry.png",
        "origin": "Original authored HTML, CSS and layered SVG with local story data and attributed Natural Earth coastline coordinates; no generated or sourced raster artwork.",
        "direction": "Symmetric four-zone broadsheet: unchanged Playfair masthead and UTC rail within y0–210; three equal lead cards at y220–620 with 185px scenes and unchanged 34px headlines; eight supporting cards at y635–1350 with 130px scenes and unchanged 25px headlines; all other text below the masthead enlarged by 3px, including 26px lead summaries and 24px supporting facts, sources, statuses and briefs; the 64:36 lower digest/map split stays at y1365–1940, with two brief columns and a 12px internal gutter; all 33 reports retained across 10 regions; date check and source legend below y1955.",
        "canvas": [2048, 2048],
        "output": [1024, 1024],
        "downsample": "Sharp Lanczos3 with shared-helper encoding parity; final indexed PNG quantization without additional dithering",
        "compression": audit["compression"],
        "image_sha256": hashlib.sha256((ROOT / "entry.png").read_bytes()).hexdigest(),
        "source_text_newlines": "LF (CRLF normalized before hashing)",
        "source_sha256": {
            name: source_sha256(ROOT / name)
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
    parser.add_argument("--palette", type=int, choices=(128, 192, 256), default=256)
    options = parser.parse_args()
    render(inspect_only=options.inspect, colours=options.palette)
