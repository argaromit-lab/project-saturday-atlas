"""Prepare compact Natural Earth land coordinates from an external GeoJSON input."""

import argparse
import hashlib
import json
import math
from pathlib import Path


def prepare(source, destination):
    raw = source.read_bytes()
    collection = json.loads(raw)
    polygons = []
    vertices = 0
    for feature in collection['features']:
        geometry = feature['geometry']
        if geometry['type'] == 'Polygon':
            candidates = [geometry['coordinates']]
        elif geometry['type'] == 'MultiPolygon':
            candidates = geometry['coordinates']
        else:
            raise ValueError('Only polygonal land geometry is supported')
        for polygon in candidates:
            if max(point[1] for point in polygon[0]) < -60:
                continue
            rings = []
            for ring in polygon:
                compact = []
                for lon, lat, *_ in ring:
                    if not (math.isfinite(lon) and math.isfinite(lat) and -180 <= lon <= 180 and -90 <= lat <= 90):
                        raise ValueError('Land coordinate is not a finite WGS84 longitude/latitude pair')
                    point = [round(lon, 3), round(lat, 3)]
                    if not compact or point != compact[-1]:
                        compact.append(point)
                if compact[0] != compact[-1]:
                    compact.append(compact[0])
                if len(compact) < 4:
                    continue
                if any(abs(a[0] - b[0]) > 180 for a, b in zip(compact, compact[1:])):
                    raise ValueError('Unsplit antimeridian crossing in source geometry')
                rings.append(compact)
                vertices += len(compact)
            if rings:
                polygons.append(rings)
    if not polygons:
        raise ValueError('The input has no land within the displayed extent')
    result = {
        'source': 'Natural Earth, 1:110m physical land',
        'source_url': 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson',
        'terms_url': 'https://www.naturalearthdata.com/about/terms-of-use/',
        'license': 'Public domain',
        'source_sha256': hashlib.sha256(raw).hexdigest(),
        'coordinate_reference': 'WGS84 longitude/latitude degrees',
        'extent': [-180, -60, 180, 85],
        'polygons': polygons,
    }
    destination.write_text(json.dumps(result, separators=(',', ':')) + '\n', encoding='utf-8')
    print(json.dumps({'polygons': len(polygons), 'vertices': vertices,
                      'output_bytes': destination.stat().st_size,
                      'source_sha256': result['source_sha256']}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='External Natural Earth land GeoJSON')
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parent / 'world-land.json')
    args = parser.parse_args()
    prepare(args.source, args.output)
