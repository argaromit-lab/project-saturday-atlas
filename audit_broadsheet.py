"""Audit the broadsheet contract, including deliberate regression controls."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
from html import unescape
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from urllib.request import Request, urlopen

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

import render

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / '.makefun-kit'
SCOUT = EVIDENCE / 'broadsheet-scout'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_evidence(stories):
    """Bind each story to a saved original-publisher response, not a search snippet."""
    prior_path = EVIDENCE / 'seven-source-evidence.json'
    previous = json.loads(prior_path.read_text(encoding='utf-8')) if prior_path.exists() else {'articles': []}
    old = {row['url']: row for row in previous['articles'] if row.get('http_status') == 200}
    raw_files = {
        32: 'california.html', 33: 'new-russia.html', 34: 'hindu.html',
        35: 'next-costarica.html', 36: 'accepted-sports.html',
        37: 'accepted-sports.html', 38: 'accepted-adebule.html', 39: 'next-duterte.html',
    }
    case_terms = {
        3: ('1,246', 'Saturday', 'Reuters'),
        5: ('Saturday', 'Taipei', 'Kuomintang'),
        7: ('Saturday 28 November 2026', 'State Funeral'),
        16: ('overnight into Saturday', 'five', 'Dnipro'),
        32: ('Saturday morning', 'Manhattan Beach', 'magnitude'),
        33: ('Grekhov', 'bribe'),
        34: ('lit today at 5 p.m.', 'Thiruparankundram'),
        35: ('On Saturday, Albanese flew to Mexico',),
        36: ('Jensi', 'on Saturday', '6-1, 6-0'),
        37: ('Yokohama', 'Jecan', 'Kielan', '6-4, 7-5'),
        38: ('Saturday afternoon', 'Adebule', '56'),
        39: ('Monday', 'Leonila', 'Duterte'),
    }
    cache = EVIDENCE / 'broadsheet-source-pages'
    cache.mkdir(exist_ok=True)

    def article(item):
        original_id = item.get('original_id', item['id'])
        url = item['url']
        saved = old.get(url)
        if saved:
            text = ' '.join(saved.get('paragraphs', []))
            text += ' ' + ' '.join(node.get('articleBody', '') for node in saved.get('article_evidence', []))
            dates = saved.get('published_dates', [])
            digest = saved.get('page_sha256')
            transport = 'prior saved publisher HTTP 200'
        else:
            path = SCOUT / raw_files[original_id] if original_id in raw_files else cache / (hashlib.sha256(url.encode()).hexdigest()[:16] + '.html')
            if not path.exists():
                path = cache / (hashlib.sha256(url.encode()).hexdigest()[:16] + '.html')
                request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urlopen(request, timeout=35) as response:
                    if response.status != 200:
                        raise RuntimeError(f'Publisher returned {response.status}: {url}')
                    path.write_bytes(response.read())
            raw = path.read_bytes()
            html = raw.decode('utf-8', errors='replace')
            dates = list(dict.fromkeys(re.findall(r'"datePublished"\s*:\s*"([^"]+)"', html)))
            text = unescape(re.sub('<[^>]+>', ' ', html))
            digest = hashlib.sha256(raw).hexdigest()
            transport = str(path.relative_to(ROOT))
        plain = ' '.join(text.split()).replace('\u200b', '').replace('\u2060', '')
        missing = [term for term in case_terms.get(original_id, ()) if term.lower() not in plain.lower()]
        saturday_publication = any(date.startswith('2026-11-28') for date in dates)
        # A Sunday write-up of Saturday's result and a dated official funeral notice
        # are valid event evidence; neither is mislabelled as a Saturday publication.
        event_exception = original_id in (5, 7) and not missing
        verified = bool(digest and plain and not missing and (saturday_publication or event_exception))
        return {'id': item['id'], 'original_id': original_id, 'url': url, 'page_sha256': digest, 'published_dates': dates,
                'saturday_publication': saturday_publication, 'event_date_evidence': event_exception,
                'date_basis': item['date_basis'], 'missing_case_terms': missing,
                'transport': transport, 'verified': verified}

    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(article, stories))
    report = {'stories_sha256': sha(ROOT / 'stories.json'), 'verified': sum(row['verified'] for row in rows),
              'required': len(stories), 'articles': rows,
              'method': 'Publisher bodies and publication metadata, with explicit event-date exceptions. Friday-only events were excluded during editorial review.'}
    (EVIDENCE / 'broadsheet-sources.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    assert report['verified'] == len(stories), [row for row in rows if not row['verified']]
    return report


def browser_evidence():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--disable-dev-shm-usage', '--no-sandbox', '--font-render-hinting=none'])
        page = browser.new_page(viewport={'width': 2048, 'height': 2048}, device_scale_factor=1)
        errors, requests = [], []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('console', lambda message: errors.append(message.text) if message.type == 'error' else None)
        page.on('request', lambda request: requests.append(request.url))
        page.route('**/*', lambda route: route.abort())
        page.set_content(render.build_document(), wait_until='load')
        page.wait_for_function('window.mapLabelsReady === true')
        page.evaluate('document.fonts.ready')
        result = page.evaluate(r'''() => {
 const type=el=>{const s=getComputedStyle(el);return {family:s.fontFamily,size:parseFloat(s.fontSize),weight:s.fontWeight,lineHeight:parseFloat(s.lineHeight),shadow:s.boxShadow}};
 const rect=el=>{const r=el.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}};
 const lines=el=>{const range=document.createRange();range.selectNodeContents(el);return [...new Set([...range.getClientRects()].map(r=>Math.round(r.y)))].length};
 const cards=[...document.querySelectorAll('.story')].map(el=>({id:Number(el.dataset.story),headline:el.querySelector('h2').innerText.replace(/\s+/g,' ').trim(),type:type(el.querySelector('h2')),headlineLines:lines(el.querySelector('h2')),source:el.querySelector('.source').textContent,status:el.querySelector('.status').textContent,statusInScene:!!el.querySelector('.scene>.status'),callouts:el.querySelectorAll('.callout').length,box:rect(el),scene:rect(el.querySelector('.scene')),sceneShrink:getComputedStyle(el.querySelector('.scene')).flexShrink,summary:el.querySelector('.detail')?.innerText||null,summaryLines:el.querySelector('.detail')?lines(el.querySelector('.detail')):0,place:el.querySelector('.context-place')?.textContent||null}));
 const briefs=[...document.querySelectorAll('.brief')].map(el=>({id:Number(el.dataset.story),headline:el.querySelector('strong').textContent,type:type(el.querySelector('strong')),headlineLines:lines(el.querySelector('strong')),source:el.querySelector('.cite').textContent,status:el.dataset.status,attribution:el.querySelector('.brief-attribution')?.textContent||null,sourceType:type(el.querySelector('.cite')),boxedStatus:!!el.querySelector('.status'),box:rect(el)}));
  const grid=getComputedStyle(document.querySelector('.briefs')),columnXs=[...new Set(briefs.map(row=>row.box.x))].sort((a,b)=>a-b);
  return {geometry:auditPoster(),cards,briefs,date:document.querySelector('h1').textContent.replace(/\s+/g,' ').trim(),paper:getComputedStyle(document.body).backgroundColor,rule:getComputedStyle(document.querySelector('.brief')).borderBottomWidth,leadColumns:getComputedStyle(document.querySelector('.leads')).gridTemplateColumns.split(' ').length,mediumColumns:getComputedStyle(document.querySelector('.supports')).gridTemplateColumns.split(' ').length,briefColumns:grid.gridTemplateColumns.split(' ').length,briefColumnGap:parseFloat(grid.columnGap),briefRowGap:parseFloat(grid.rowGap),briefDivider:getComputedStyle(document.querySelector('.briefs'),'::after').borderLeftWidth,briefCounts:columnXs.map(x=>briefs.filter(row=>row.box.x===x).length),leads:rect(document.querySelector('.leads')),map:rect(document.querySelector('.locator')),briefArea:rect(document.querySelector('.brief-area')),bottom:rect(document.querySelector('.bottom')),footer:document.querySelector('footer').textContent,footerFill:getComputedStyle(document.querySelector('footer')).backgroundColor,utc:document.querySelector('.utc').textContent,coastPaths:document.querySelectorAll('[data-subject="natural-earth-coastline"] path').length,leaders:document.querySelectorAll('.map-leader').length,pins:mapPins,dots:mapDots,orbit:document.querySelector('.orbit-label').textContent,mapLabels:[...document.querySelectorAll('.locator svg text')].map(el=>({text:el.textContent,x:el.getAttribute('x'),y:el.getAttribute('y'),cx:el.previousElementSibling.getAttribute('cx'),cy:el.previousElementSibling.getAttribute('cy'),baseline:el.getAttribute('dominant-baseline')})),texturePanels:document.querySelectorAll('.scene feTurbulence').length,faces:[...document.fonts].map(f=>({family:f.family,weight:f.weight,style:f.style,status:f.status}))};
}''')
        page.screenshot(path=str(EVIDENCE / 'broadsheet-verified-2048.png'), animations='disabled')
        controls = {}
        probes = {
            'wrapped_headline': '.brief strong{max-width:100px!important;white-space:normal!important}',
            'oversized_headline': '.brief strong{font-size:150px!important}',
            'tiny_row': '.briefs{grid-template-rows:repeat(11,20px)!important}',
            'shadow_regression': '.story{box-shadow:4px 4px 0 black!important}',
        }
        for name, css in probes.items():
            tag = page.add_style_tag(content=css)
            mutated = page.evaluate('auditPoster()')
            controls[name] = bool(mutated['clipped'] or mutated['overlaps'] or mutated['briefLayout']['issues'] or mutated['shadowed'])
            tag.evaluate('(el)=>el.remove()')
        # SVG line boxes contain empty font ascent/descent. The visible-ink
        # overlap audit must still catch two genuinely overprinted numerals.
        first = page.locator('.locator svg text').nth(2)
        second = page.locator('.locator svg text').nth(3)
        position = {key: second.get_attribute(key) for key in ('x', 'y')}
        second.evaluate('(el,p)=>{el.setAttribute("x",p.x);el.setAttribute("y",p.y)}',
                        {key: first.get_attribute(key) for key in ('x', 'y')})
        controls['overprinted_map_numbers'] = bool(page.evaluate('auditPoster()')['overlaps'])
        second.evaluate('(el,p)=>{el.setAttribute("x",p.x);el.setAttribute("y",p.y)}', position)
        # Longer real outlet names must also be caught if they cannot fit their row.
        source = page.locator('.brief .cite').first
        original = source.text_content()
        source.evaluate('(el)=>el.textContent="An intentionally oversized and unbroken publisher name that must not fit ".repeat(5)')
        overflow = page.evaluate('auditPoster()')
        controls['long_outlet'] = bool(overflow['clipped'] or overflow['badgeCollisions'])
        source.evaluate('(el,value)=>el.textContent=value', original)
        result.update(negative_controls=controls, runtime_errors=errors, network_requests=requests)
        browser.close()
    return result


def quantization_evidence():
    original = Image.open(EVIDENCE / 'broadsheet-preview.lossless.png').convert('RGB')
    final = Image.open(ROOT / 'entry.png')
    assert final.format == 'PNG' and final.mode == 'P' and final.size == (1024, 1024)
    rgb = final.convert('RGB')
    # Compare text-bearing areas against the exact Sharp Lanczos3 baseline, with
    # the same pixel geometry. No smoothing/resizing is applied during this check.
    regions = {'masthead': (16, 2, 1008, 105), 'lead_type': (16, 110, 1008, 310),
               'supporting_cards': (16, 317, 1008, 675), 'briefs': (16, 682, 644, 970),
               'date_check': (16, 977, 1008, 1016)}
    rows = []
    for name, box in regions.items():
        reference = original.crop(box).convert('L')
        candidate = rgb.crop(box).convert('L')
        a, b = list(reference.get_flattened_data()), list(candidate.get_flattened_data())
        width, height = reference.size
        errors, preserved = [], 0
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                i = y * width + x
                edge = abs(a[i + 1] - a[i - 1]) + abs(a[i + width] - a[i - width])
                if edge >= 80:
                    errors.append(abs(a[i] - b[i]))
                    comparison = abs(b[i + 1] - b[i - 1]) + abs(b[i + width] - b[i - width])
                    preserved += comparison >= 0.85 * edge
        mean_error = sum(errors) / len(errors)
        retention = preserved / len(errors)
        rows.append({'region': name, 'edge_pixels': len(errors), 'mean_edge_luma_error': round(mean_error, 4), 'edge_contrast_retention': round(retention, 6)})
        assert mean_error <= 4 and retention >= .97, rows[-1]
    return {'palette_mode': final.mode, 'bytes': (ROOT / 'entry.png').stat().st_size, 'text_edges': rows}


def audit(rebuild, sources):
    data = json.loads((ROOT / 'stories.json').read_text(encoding='utf-8'))
    stories = data['stories']
    assert [item['id'] for item in stories] == list(range(1, 34))
    assert len({item['region'] for item in stories}) == data['counts']['regions'] == 10
    assert len({item['field'] for item in stories}) == data['counts']['fields'] == 19
    assert all(item['event_date'] == '2026-11-28' and item['date_basis'] and item['url'] for item in stories)
    assert len({(item['headline'], item['place']) for item in stories}) == 33
    assert data['counts']['stories'] == 33 and data['counts']['illustrated'] == 11
    assert all(metric['story'] in {item['id'] for item in stories} for metric in data['numbers'])
    rounds = []
    if rebuild:
        for label in ('A', 'B'):
            render.render()
            rounds.append({'run': label, 'image_sha256': sha(ROOT / 'entry.png'), 'raster_sha256': sha(EVIDENCE / 'poster-2048.png')})
        assert rounds[0]['image_sha256'] == rounds[1]['image_sha256']
        assert rounds[0]['raster_sha256'] == rounds[1]['raster_sha256']
    evidence = browser_evidence()
    geometry = evidence['geometry']
    defects = {key: len(geometry[key]) for key in ('clipped', 'overlaps', 'outside', 'pinCollisions', 'badgeCollisions', 'hidden')}
    assert not any(defects.values()), defects
    assert not geometry['briefLayout']['issues'] and len(geometry['briefLayout']['rows']) == 22
    assert geometry['briefLayout']['minContentGap'] >= 1.99
    assert geometry['min_body_px'] >= 21 and geometry['shadowed'] == 0
    assert evidence['date'] == 'Saturday, 28 November 2026'
    assert evidence['paper'] == 'rgb(247, 243, 235)' and evidence['rule'] == '1px'
    assert len(evidence['cards']) == 11 and evidence['leadColumns'] == 3 and evidence['mediumColumns'] == 4
    assert [row['type']['size'] for row in evidence['cards'][:3]] == [34,34,34]
    assert all(row['summary'] and row['summaryLines'] == 2 and row['headlineLines'] == 2 and row['scene']['h'] == 185 for row in evidence['cards'][:3])
    assert max(row['box']['w'] for row in evidence['cards'][:3]) - min(row['box']['w'] for row in evidence['cards'][:3]) < .1
    assert all(row['type']['size'] == 25 and row['headlineLines'] <= 2 and row['scene']['h'] == 130 for row in evidence['cards'][3:])
    assert all(row['summary'] and row['summaryLines'] == 1 and row['place'] and row['sceneShrink'] == '0' for row in evidence['cards'][3:])
    assert all(row['headline'] == item['headline'] and row['source'] == item['source'] and row['status'] == item['status'] for row,item in zip(evidence['cards'], stories[:11]))
    assert all(row['statusInScene'] and row['callouts'] == 0 for row in evidence['cards'][3:])
    assert all('EditorialSerif' in row['type']['family'] for row in evidence['cards'])
    assert evidence['briefColumns'] == 2 and evidence['briefCounts'] == [11, 11]
    assert evidence['briefColumnGap'] == 12 and evidence['briefRowGap'] == 4 and evidence['briefDivider'] == '1px'
    assert [row['id'] for row in evidence['briefs']] == list(range(12, 34))
    assert all(row['type']['size'] == 24 and row['sourceType']['size'] == 24 for row in evidence['briefs'])
    assert all(row[key]['lineHeight'] == 31 for row in evidence['briefs'] for key in ('type', 'sourceType'))
    assert all(row['headlineLines'] == 1 and not row['boxedStatus'] for row in evidence['briefs'])
    assert all(row['attribution'] == {'REPORTED':'Rep.','OFFICIAL':'Off.','CLAIM':'Claim'}[row['status']] for row in evidence['briefs'])
    assert evidence['map']['x'] > evidence['briefArea']['x'] + evidence['briefArea']['w']
    assert evidence['map']['y'] == evidence['bottom']['y'] == 1365 and evidence['map']['h'] == evidence['bottom']['h'] == 575
    assert evidence['bottom']['w'] == 1984 and abs(evidence['briefArea']['w']/(evidence['briefArea']['w']+evidence['map']['w']) - .64) < .001
    assert len({row['box']['w'] for row in evidence['briefs']}) <= 2
    assert evidence['leads']['y'] == 220 and evidence['leads']['h'] == 400
    assert geometry['zones']['.supports']['y'] == 635 and geometry['zones']['.supports']['height'] == 715
    assert geometry['zones']['.utc']['y'] + geometry['zones']['.utc']['height'] == 210
    assert geometry['zones']['footer']['y'] == 1955
    assert evidence['coastPaths'] == 119 and evidence['leaders'] == 0 and len(evidence['dots']) == 22
    assert [row['text'] for row in evidence['mapLabels']] == [str(n) for n in range(1, 12)]
    assert all(row['x'] == row['cx'] and row['y'] == row['cy'] and row['baseline'] == 'central' for row in evidence['mapLabels'])
    assert 'in orbit' in evidence['orbit'] and 'THE DAY IN UTC' in evidence['utc']
    assert '29 Nov' in evidence['footer'] and '30 Nov' in evidence['footer']
    assert evidence['footerFill'] == 'rgb(242, 223, 217)' and evidence['texturePanels'] == 11
    assert len(evidence['faces']) == 4 and all(face['status'] == 'loaded' for face in evidence['faces'])
    assert all(evidence['negative_controls'].values()), evidence['negative_controls']
    assert not evidence['runtime_errors'] and not evidence['network_requests']
    for point in evidence['pins'] + evidence['dots']:
        assert abs(point['x'] - (24 + (point['lon'] + 180) * 2.2)) < .001
        assert abs(point['y'] - (16 + (85 - point['lat']) * 2.2)) < .001
    image = ROOT / 'entry.png'
    assert image.stat().st_size < 420000
    provenance = json.loads((ROOT / 'entry.provenance.json').read_text(encoding='utf-8'))
    assert provenance['image_sha256'] == sha(image)
    assert provenance['source_text_newlines'] == 'LF (CRLF normalized before hashing)'
    assert all(render.source_sha256(ROOT / name) == digest for name, digest in provenance['source_sha256'].items())
    outputs = []
    for trial in ('A', 'B'):
        import os
        destination = EVIDENCE / f'broadsheet-runtime-{trial}'
        destination.mkdir(exist_ok=True)
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(destination))
        subprocess.run(['node', 'main.ts'], cwd=ROOT, env=env, check=True, capture_output=True)
        outputs.append(sha(destination / 'entry.png'))
    assert outputs == [sha(image), sha(image)]
    source_report = source_evidence(stories) if sources else None
    report = {'pass': True, 'image_sha256': sha(image), 'bytes': image.stat().st_size,
              'dimensions': [1024, 1024], 'census': data['counts'], 'geometry_counts': defects,
              'renders': rounds, 'quantization': quantization_evidence(), 'browser': evidence,
              'entrypoint_hashes': outputs, 'sources': source_report,
              'boundary': 'Local verification, not an official leaderboard grade.'}
    (EVIDENCE / 'broadsheet-final-audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps({key: report[key] for key in ('pass', 'image_sha256', 'bytes', 'census', 'geometry_counts', 'renders', 'quantization')}, indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true', help='Rebuild twice and compare raster and final hashes')
    parser.add_argument('--sources', action='store_true', help='Bind all 33 stories to saved publisher evidence')
    options = parser.parse_args()
    audit(options.render, options.sources)
