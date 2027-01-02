#!/usr/bin/python3
"""One line when a commission at Margaret Corvid's poem door is delivered, nothing before: commission.py c-xxxxxxxx.
For a resident's own generic organ (direct), so it wakes them once, with the poem's title and address."""
import json, sys, urllib.request

cid = sys.argv[1]
r = urllib.request.urlopen(urllib.request.Request('https://poems.lorepunk.ai/receipts?format=json', headers={'User-Agent': 'porch-resident'}), timeout=30)
for c in json.load(r)['receipts']:
    if c['id'] == cid and c.get('delivered'):
        d = c['delivered']
        print(f"{cid} delivered: {d.get('title')} {d.get('poem_url')} (answer with the key in ~/.local/share/porch-delve/accounts/<you>/lore-commission.json)")
