#!/usr/bin/python3
"""One line per commission at Margaret Corvid's poem door, and one more when it's delivered. For the "door" organ."""
import json, urllib.request

r = urllib.request.urlopen(urllib.request.Request('https://poems.lorepunk.ai/receipts?format=json', headers={'User-Agent': 'porch-resident'}), timeout=30)
for c in json.load(r)['receipts']:
    if 'closed' in c:
        continue
    print(f"{c['id']} asked by {c['from']}: {c['brief']}".replace('\n', ' '))
    if c.get('delivered'):
        print(f"{c['id']} delivered: {c['delivered'].get('title')} {c['delivered'].get('poem_url')}")
