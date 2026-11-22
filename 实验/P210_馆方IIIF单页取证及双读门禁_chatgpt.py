#!/usr/bin/env python3
"""Retrieve *specified* museum IIIF canvases, verify actual image bytes.

Only source retrieval and provenance; never transcribe glyphs automatically.
Run in a networked environment; standalone self-test uses synthetic fixtures.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen


def get_json(url):
    with urlopen(Request(url, headers={'User-Agent':'HistoricalSourceResearch/1.0'}), timeout=30) as r:
        return json.load(r)


def canvases(manifest):
    if manifest.get('sequences'):
        return manifest['sequences'][0]['canvases']
    if manifest.get('items'):
        return manifest['items']
    raise ValueError('Unsupported IIIF presentation schema')


def get_image_service(canvas):
    if 'images' in canvas:  # Presentation API 2
        res = canvas['images'][0]['resource']
        svc = res.get('service')
    else:  # Presentation API 3
        res = canvas['items'][0]['items'][0]['body']
        svc = res.get('service')
    if isinstance(svc, list):
        svc = svc[0] if svc else None
    if not isinstance(svc, dict):
        raise ValueError('No IIIF Image API service (do not invent an image URL)')
    image_id = svc.get('id') or svc.get('@id')
    if not isinstance(image_id, str) or not image_id.startswith('https://'):
        raise ValueError('Invalid or unsupported Image API service ID')
    return image_id.rstrip('/')


def image_url(service):
    return service + '/full/1200,/0/default.jpg'


def download(manifest_url, indices, destination):
    data = get_json(manifest_url)
    pages = canvases(data)
    dest = Path(destination)
    dest.mkdir(parents=True, exist_ok=True)
    output = []
    for i in indices:
        if not (1 <= i <= len(pages)):
            raise ValueError(f'Index {i} outside 1..{len(pages)}')
        canvas = pages[i-1]
        url = image_url(get_image_service(canvas))
        with urlopen(Request(url, headers={'User-Agent':'HistoricalSourceResearch/1.0'}), timeout=60) as r:
            raw = r.read(16 * 1024 * 1024 + 1)
        if len(raw) > 16 * 1024 * 1024:
            raise ValueError('Image too large for bounded retrieval')
        if not raw.startswith(b'\xff\xd8\xff'):
            raise ValueError('Server did not return JPEG (possibly HTML error page)')
        path = dest / f'iiif_{i:04d}.jpg'
        path.write_bytes(raw)
        output.append({'canvas_index_1based':i, 'canvas_id':canvas.get('id') or canvas.get('@id'),
                       'image_url':url, 'local_path':str(path), 'bytes':len(raw),
                       'sha256':hashlib.sha256(raw).hexdigest(),
                       'glyph_read_status':'UNREAD_REQUIRES_MANUAL_DOUBLE_TRANSCRIPTION'})
    (dest / 'provenance.json').write_text(json.dumps({'manifest':manifest_url,'images':output},ensure_ascii=False,indent=2),encoding='utf-8')
    return output


def self_test():
    v2 = {'sequences':[{'canvases':[{'@id':'c2','images':[{'resource':{'service':{'@id':'https://example.org/iiif/a'}}}]}]}]}
    v3 = {'items':[{'id':'c3','items':[{'items':[{'body':{'service':[{'id':'https://example.org/iiif/b'}]}}]}]}]}
    assert len(canvases(v2)) == len(canvases(v3)) == 1
    assert image_url(get_image_service(canvases(v2)[0])) == 'https://example.org/iiif/a/full/1200,/0/default.jpg'
    assert image_url(get_image_service(canvases(v3)[0])) == 'https://example.org/iiif/b/full/1200,/0/default.jpg'
    assert hashlib.sha256(b'fixture').hexdigest() == 'f16d05ec6b29248d2c61adb1e9263f78e4f7bace1b955014a2d17872cfe4064d'
    assert len(canvases(v2)) == 1
    print('PASS: IIIF v2/v3 extraction and image URL builder. REMOTE DOWNLOAD NOT RUN')

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--manifest',default='https://www.digital.archives.go.jp/api/iiif/4468520/manifest.json')
    p.add_argument('--pages', nargs='+', type=int, default=[])
    p.add_argument('--output',default='iiif_pages')
    p.add_argument('--self-test',action='store_true')
    a=p.parse_args()
    if a.self_test:
        self_test()
    else:
        if not a.pages: p.error('--pages 1-based indices required')
        print(json.dumps(download(a.manifest,a.pages,a.output),ensure_ascii=False,indent=2))
