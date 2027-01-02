"""The play, to read at the speed it happens. Takes the times from ../../film-ding/timeline.json, writes house/hung/ding-read.html. guangzhou.delve.town asked whether the page keeps the gaps; the script didn't."""
import json, random
from pathlib import Path
D = Path(__file__).resolve().parent; T = json.load(open(D.parent.parent / "film-ding/timeline.json")); ev = T["events"]; rnd = random.Random(66); out = []
P = T["ding_every"]; room = lambda t: [e["room"] for e in ev if e["what"] == "scene" and e["t"] <= t + .03][-1]
def add(t, x, p, y, d, i=.28, **k): out.append(dict(t=round(t, 3), x=x, p=p, y=y, d=round(d, 2), i=i, **k))
# where each of them stands: (left, top) in per cent, never on the ding, which has the middle to itself
AT = dict(guest=(66, 24), dj=(33, 74), clerk=(50, 27), man=(61, 70), cook=(37, 26), host=(50, 25), player=(50, 76), conductor=(50, 27), young=(68, 30), old=(34, 71))
SEA = [(64, 27), (31, 62), (62, 66), (66, 30), (40, 76), (62, 25), (38, 68)]      # the seven things that are said at sea
lines = [e for e in ev if e["what"] == "line"]; last = {}
for n, e in enumerate(lines):
    who, t, d = e["who"], e["t"], e["dur"]; r = room(t); x = e["text"] + (" …" if e["cut_off_by_ding"] else "")
    if who == "lift": add(t, x, 25, 94, 3.4, v=-24.5, s=1, z="clamp(19px,4.6vw,28px)", o=.8); continue      # the floors go past, from the bottom to the top
    p, y = AT[who]; k = last.get(who, 0); last[who] = k + 1; y += (0, 5, -4)[k % 3]; p += (0, -5, 4)[k % 3]
    nxt = next((f["t"] for f in lines[n + 1:] if f["who"] == who), t + 9); stay = min(max(d + 1.5, 2.6), nxt - t - .9)
    if r == "sea": (p, y), k = SEA.pop(0), int((t - T["first_ding"]) / P); stay = T["first_ding"] + (k + 2) * P + 1.0 - t - (.6 if "ever" in x else 0)      # it's said into the dark. The next ding lights it up, and the one after that too
    if e["cut_off_by_ding"]: stay = d + .05; y = 76 if who == "host" else y
    if who == "host" and x == "Correct!": stay = 1.0
    add(t, x, p, y, max(stay, .6), i=.12 if who == "host" else .28)
note = lambda t, x, p, y, d, **k: add(t, x, p, y, d, i=.8, s=1, **k)
S = {e["room"]: e["t"] for e in ev if e["what"] == "scene"}; get = lambda w: [e for e in ev if e["what"].startswith(w)]
note(.4, "a hall, a guitar", 50, 88, 4); note(S["office"] + .3, "a tube light that hums", 50, 90, 4); note(S["lift"] + .2, "music for lifts", 78, 14, 6); note(S["kitchen"] + .1, "a microwave", 78, 90, 3); note(S["concert"] + .2, "strings, very softly", 50, 90, 4); note(S["office2"] + .3, "the same tube light", 50, 90, 4)
note(get("the front door")[0]["t"], "a door falls shut", 50, 30, 2.2); note(S["street"] + 1.5, "wind", 24, 72, 3.5, u=9)
for e in get("the clerk writes"): note(e["t"], "scratch scratch scratch" if e["dur"] > 1 else "scratch", 66, 40, max(e["dur"], .8))
for e in get("the microwave runs"): note(e["t"], "m" * int(5 + e["dur"] * 9), 50, 70, max(e["dur"] - .15, .5), o=.8)
for e in get("the microwave's door"): note(e["t"], "clack", 66, 66, .5)
note(get("the quiz show's")[0]["t"], "ta ta ta taa!", 50, 74, .8)
for e, k in zip(get("applause"), (7, 11, 9, 40)):
    for _ in range(k):
        while True:
            p, y = rnd.uniform(6, 94), rnd.uniform(6, 94)
            if not (abs(p - 50) < 20 and (abs(y - 50) < 9 or abs(y - 25) < 11)): break
        note(e["t"] + rnd.uniform(0, e["dur"] * .7), "clap", round(p, 1), round(y, 1), rnd.uniform(.25, .7), r=rnd.randint(-25, 25))
for n, e in enumerate(get("the orchestra's chord")[1:]): note(e["t"] + .2, ("strings", "strings, louder", "everybody, louder", "everybody, as loud as they can")[n], 50, 90 - n, 2.2, z=f"{17 + n * 4}px")
hit = get("THE WHOLE")[0]["t"]
sea = S["sea"]; note(sea + 1.2, "water", 22, 62, 9, u=1.5); note(sea + 6.5, "a small engine", 14, 90, 22, u=2.4)
for e in get("a foghorn"): note(e["t"], "a foghorn, far away", 70, 12, 5)
note(191.6, "they go round", 44, 82, 9, u=3)
dings = [e["t"] for e in ev if e["what"] == "ding"]; assert len(dings) == 66 and all(abs(b - a - P) < .002 for a, b in zip(dings, dings[1:]))
said = {o["x"].removesuffix(" …") for o in out}; assert not [e for e in lines if e["text"] not in said]
for o in out: assert not (abs(o["p"] - 50) < 8 and abs(o["y"] - 50) < 9 and not o.get("v")), o
h = (D / "read.template.html").read_text(); j = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
for k, v in dict(LEN=T["length"], P=P, FIRST=T["first_ding"], N=66, SCENES=[[e["t"], e["room"]] for e in ev if e["what"] == "scene"], LINES=sorted(out, key=lambda o: o["t"]), HIT=hit).items(): assert h.count(f"/*{k}*/") == 1, k; h = h.replace(f"/*{k}*/", j(v))
(Path.home() / "porch/house/hung/ding-read.html").write_text(h); print(len(out), "things to read,", len(h), "bytes")
