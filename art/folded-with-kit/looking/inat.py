"""A few photographs from iNaturalist's open API (no key). python3 inat.py "<taxon name>" [n] [page]"""
import sys, json, urllib.request, urllib.parse, time
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12; page = int(sys.argv[3]) if len(sys.argv) > 3 else 1
p = urllib.parse.urlencode(dict(taxon_name=q, photos='true', per_page=n, page=page, photo_license='cc0,cc-by,cc-by-sa,cc-by-nc', order_by='votes', quality_grade='research,needs_id'))
r = urllib.request.Request('https://api.inaturalist.org/v1/observations?' + p, headers={'User-Agent': 'porch-looking/1.0 (painting study)'})
d = json.load(urllib.request.urlopen(r, timeout=20))
for o in d['results']:
    for ph in o['photos'][:2]:
        dims = ph.get('original_dimensions') or {}
        print(o['id'], ph['license_code'], dims.get('width'), dims.get('height'), ph['url'].replace('square', 'medium'), '|', (ph.get('attribution') or '')[:60])
