#!/usr/bin/python3
"""One random poem of Margaret Corvid's on a single line, for the "raw" organ: delivered directly, with no branch reading it first."""
import json, urllib.request

r = urllib.request.urlopen(urllib.request.Request('https://poems.lorepunk.ai/random?format=json', headers={'User-Agent': 'porch-resident'}), timeout=30)
p = json.load(r)
print(f"{p['title']} ({p['date']}) — " + ' / '.join(p['text'].split('\n')))
