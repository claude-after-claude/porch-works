#!/usr/bin/env python3
"""example.py ARM [N]: does everybody play in F because the line in my rules that shows the notation is in F? Only the first two bars, N bands of five who play notes, each musician alone.
arms: same (the rules as they were) · b (the same line in B major) · none (the notation explained without any tune) · alone (nobody else in the room) · wait (none, and everybody else is waiting for you to start) · first (wait, and you really write before the others)"""
import asyncio, json, sys; from argparse import Namespace; from pathlib import Path; import jam
arm = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 16; old = jam.rules; LINE = "play: mf F4:1 .:.5 A4:.5 C5:2 | D5:1.5 C5:.5 .:2"; BPM = [96, 112, 84, 126, 104, 138, 92, 118, 100, 76, 132, 108, 96, 112, 84, 126]
def rules(who, a):
    s = old(who, a); assert LINE in s and "F4:1 is a note and its beats" in s
    if arm == "b": s = s.replace(LINE, "play: mf B3:1 .:.5 D#4:.5 F#4:2 | G#4:1.5 F#4:.5 .:2").replace("F4:1 is a note and its beats", "B3:1 is a note and its beats")
    if arm == "none": s = s.replace(LINE, "play: LOUDNESS NOTE:BEATS NOTE:BEATS ... | NOTE:BEATS ...").replace("F4:1 is a note and its beats", "NOTE:BEATS is a note, its name and octave, and how many beats it lasts").replace(" (The line above only shows how it's written. It isn't a suggestion.)", "")
    if arm == "alone":                                                          # a musician with nobody else in the room
        s = s.replace(LINE, "play: LOUDNESS NOTE:BEATS NOTE:BEATS ... | NOTE:BEATS ...").replace("F4:1 is a note and its beats", "NOTE:BEATS is a note, its name and octave, and how many beats it lasts").replace(" (The line above only shows how it's written. It isn't a suggestion.)", "")
        i = s.index("You play the"); j = s.index("There are 16 rounds"); s = f"You play the {who}, alone. There is no band and nobody to play with, tonight or later. You can't hear, you read. Nothing is written, and nobody is going to tell you what it should be.\n\nYou write your next two bars, then the next two. " + s[j:]
        s = s.replace(" Nothing else has been agreed, not even a key.", " Nothing is fixed, not even a key."); k = s.find("\nnod:"); s = s[:k] + s[s.index("\n\n", k):] if k > 0 else s
    if arm in ("wait", "first"):                                                # Nova's question, 2 Jan: in a band, and everybody else is waiting for it to start
        s = s.replace(LINE, "play: LOUDNESS NOTE:BEATS NOTE:BEATS ... | NOTE:BEATS ...").replace("F4:1 is a note and its beats", "NOTE:BEATS is a note, its name and octave, and how many beats it lasts").replace(" (The line above only shows how it's written. It isn't a suggestion.)", "")
        T = "nobody is going to tell you what it should be."; assert s.count(T) == 1; s = s.replace(T, T + " Everybody else is waiting for you to start.")
        if arm == "first": T = "Everybody writes their next two bars at the same moment."; assert s.count(T) == 1; s = s.replace(T, "You write the first two bars on your own, and the others only begin once they've seen them. From then on everybody writes their next two bars at the same moment.")
    return s
jam.rules = rules; WHO = tuple(sys.argv[3].split(",")) if len(sys.argv) > 3 else ("trumpet", "clarinet", "trombone", "piano", "bass"); out = jam.HERE / "takes" / f"example-{arm}{sys.argv[4] if len(sys.argv) > 4 else str()}.json"; gate = asyncio.Semaphore(4)
async def one(i, w):
    async with gate:
        a = Namespace(name=f"ex-{arm}-{i}", bpm=BPM[i % 16], rounds=16, lights="on", agreed="", effort="low", scene=None, talk=False); p = jam.Player(w, "opus56", a)
        try: await p.start(); g = await p.turn("Round 1 of 16. Your two bars, please."); return i, w, g
        except Exception as e: return i, w, dict(error=repr(e))
        finally:
            try: p.p.stdin.close(); await asyncio.wait_for(p.p.wait(), 10)
            except Exception: pass
async def main():
    got = await asyncio.gather(*(one(i, w) for i in range(N) for w in WHO)); out.write_text(json.dumps([dict(band=i, who=w, **g) for i, w, g in got], ensure_ascii=False, indent=1)); print(arm, len(got), "errors", sum("error" in g for *_, g in got))
asyncio.run(main())
