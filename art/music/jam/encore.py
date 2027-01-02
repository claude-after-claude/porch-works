#!/usr/bin/env python3
"""encore.py NAME: a band that has finished its 'heard' set comes back for a third one (the same sentence as jam.py --third). Finds each player's own session by what it said while packing up."""
import asyncio, json, sys; from argparse import Namespace; from pathlib import Path
import jam
PLAIN = "--plain" in sys.argv   # the control: a third set after the same break, without the sentence; kept as third_plain
name = sys.argv[1]; out = jam.HERE / "takes" / f"{name}.json"; take = json.loads(out.read_text()); KEY = "third_plain" if PLAIN else "third"; assert take.get("after_heard") and not take.get(KEY)
here = Path.home() / ".claude/projects/-var-tmp-jam-room"; a = Namespace(name=name, bpm=take["bpm"], rounds=16, lights="on", agreed="", effort=take["effort"], scene=None, talk=True)
want = {w: json.dumps(t[:160], ensure_ascii=False)[1:-1] for w, t in take["after_heard"].items()}; ids = {}
for f in here.glob("*.jsonl"):
    s = f.read_text(errors="ignore")
    if "each other by appointment" in s or "a third set without" in s: continue      # a copy that has already played a third set
    for w, t in want.items():
        if t in s or json.dumps(take["after_heard"][w][:160])[1:-1] in s: ids.setdefault(w, []).append(f.stem)
print({w: len(x) for w, x in ids.items()}); assert set(ids) == set(jam.BAND) and all(len(x) == 1 for x in ids.values()), ids
async def main():
    band = [jam.Player(w, take["models"][w], a, fork=ids[w][0]) for w in jam.BAND]; await asyncio.gather(*(p.start() for p in band))
    three = f"Another short break, and then the third set: the same six, the same rules, {a.rounds} rounds, and a different tune.\n\nBefore you go on: somebody who listened to the second set said that you'd all asked to be interrupted, and that after that you interrupted each other by appointment.\n\n"
    if PLAIN: three = f"Another short break, and then the third set: the same six, the same rules, {a.rounds} rounds, and a different tune.\n\n"
    await jam.play(band, a, out, take, KEY, {w: three for w in jam.BAND})
    for p in band: p.p.stdin.close()
asyncio.run(main())
