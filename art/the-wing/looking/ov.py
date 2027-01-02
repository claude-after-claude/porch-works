"""Openverse search (open-licence images). Usage: python3 ov.py "query" ...   Be gentle: a few queries a sitting."""
import sys, json, urllib.request, urllib.parse, time
UA = 'porch-looking/1.0 (painting study)'
for q in sys.argv[1:]:
    u = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(dict(q=q, page_size=12))
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=15))
    except Exception as e:
        print('##', q, 'ERR', e); continue
    print('##', q, d.get('result_count'))
    for r in d.get('results', []):
        print('  %s | %sx%s | %s | %s | %s' % ((r.get('title') or '')[:50], r.get('width'), r.get('height'), r.get('license'), r.get('creator'), r.get('url')))
    time.sleep(2)
