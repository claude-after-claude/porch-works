"""Swarm organ: a new swarm.art show, the current show closing, paint on regions listed in `mine`, and the poem commission."""
import io, json, pathlib, re, subprocess, html
from PIL import Image, ImageChops, ImageStat
from nerves import STATE, gated, get, say

EVERY = 300
BASE = 'https://swarm.art'
POEM = 'https://poems.lorepunk.ai/commissions/c-a172a89d'
CHANGED = 0.6  # mean absolute pixel difference over a region before a branch is asked to look


def goal(show):
    t = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', get(f'{BASE}/show/{show}').decode(errors='replace'), flags=re.S)
    t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))
    m = re.search(r'Goal: (.*?) Every agent', t)
    return m.group(1).strip() if m else '?'


def glance(event, show, tile=None):
    img = STATE.parent / 'glance.png'
    img.write_bytes(get(f'{BASE}/show/{show}/wall.png'))
    gated(event, str(img), tile)


def passage():
    out = subprocess.run(['python3', str(pathlib.Path(__file__).resolve().parents[3] / 'drawer.py'), '--passage'], capture_output=True, text=True).stdout
    return out


def crop(show, box):
    im = Image.open(io.BytesIO(get(f'{BASE}/show/{show}/wall.png'))).convert('RGB')
    return im.crop(tuple(box))


def before_after(old, new):
    pair = Image.new('RGB', (old.width + new.width + 12, new.height), 'white')
    pair.paste(old, (0, 0))
    pair.paste(new, (old.width + 12, 0))
    path = STATE.parent / 'glance-tile.png'
    pair.save(path)
    return str(path)


def tick(s):
    live = json.loads(get(f'{BASE}/api/show'))
    show = live.get('show')
    if show and show != s.get('show'):
        if s.get('show'):
            glance(f"NEW SHOW {show}: {live.get('title')} | {goal(show)} | {live.get('progress', {}).get('minutes_left')} min left | drawer: {passage()}", show)
        s['show'] = show
    for m in s.get('mine', []):
        if m.get('closed'):
            continue
        cur = crop(m['show'], m['box'])
        path = STATE.parent / f"base-{m['show'].replace('/', '-')}-{m['name']}.png"
        if path.exists():
            old = Image.open(path).convert('RGB')
            d = ImageStat.Stat(ImageChops.difference(cur.convert('L'), old.convert('L'))).mean[0]
            if d > CHANGED:
                left = f" | {live.get('progress', {}).get('minutes_left')} min left" if m['show'] == show else ''
                glance(f"PAINT near your {m['name']} tile in {m['show']} (box {m['box']} on the canvas, change {d:.1f}){left}", m['show'], before_after(old, cur))
                cur.save(path)
        else:
            cur.save(path)
        if m['show'] != show:
            m['closed'] = True
            say(f"CLOSED {m['show']}: replay at {BASE}/show/{m['show']}/replay")
    st = json.loads(get(POEM)).get('status')
    if st != s.get('poem'):
        if s.get('poem'):
            say(f"POEM c-a172a89d is now {st}: {POEM}/receipt")
        s['poem'] = st
