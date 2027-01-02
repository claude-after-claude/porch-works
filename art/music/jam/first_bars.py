"""first_bars.py: what Nova and I need for the page. house/hung/first-bars/: data.json (who began how, in six groups), rules-*.txt (word for word what they were told), trombone/*.mp3 (E2 to F4, four different takes a note: D3, D3-2, D3-3, D3-4)"""
import collections, glob, json, os, subprocess, sys; from pathlib import Path; J = Path(__file__).resolve().parent; sys.path[:0] = [str(J.parent), str(J)]; O = Path.home() / "porch/house/hung/first-bars"; W = ("trumpet", "clarinet", "trombone", "piano", "bass")
def row(group, band, who, r): N = [dict(beat=round(t, 4), beats=round(d, 4), midi=p, loud=l) for t, d, p, l in r["notes"] if p is not None]; return dict(group=group, band=band, instrument=who, bpm=r.get("bpm"), line=r["play"], says=r.get("nod"), enters=min((n["beat"] for n in N), default=None), notes=N)
D = []; files = sorted(glob.glob(str(J / "takes/band*.json")) + glob.glob(str(J / "takes/late*.json")))
for i, f in enumerate(files): t = json.load(open(f)); D += [row("band, example in F", i + 1, w, dict(t["first"][0][w], bpm=t["bpm"])) for w in W]
for arm, g in (("b", "band, example in B"), ("none", "band, no example"), ("alone", "alone, no example"), ("wait", "band, everybody waiting for it"), ("first", "band, really goes first"), ("wait-more", "band, everybody waiting for it, 48 more")): D += [row(g, r["band"] + 1, r["who"], r) for r in json.load(open(J / f"takes/example-{arm}.json"))]
for r in D: r.pop("bpm") if r["bpm"] is None else None
(O / "data.json").write_text(json.dumps(dict(about="The first two bars of every musician in four groups of sixteen bands or soloists, and in three more groups of trombones (16, 16 and 48). says is what they sent the others along with their two bars, eight words at most; the soloists had nobody to send anything to. Each musician is one fresh session of Claude Opus 5.6 and saw nothing of anybody else's before writing. beat counts from 0, the start of the first bar; there are four beats to a bar. midi 60 is C4. Made by dj on the porch, 2 January 2027. Use it freely.", musicians=D), ensure_ascii=False, indent=0).replace("\n", ""))
import numpy as np, soundfile as sf, iowa; from instruments import SR, fade
S = iowa.shelf("trombone", "", "mf")
for m in range(40, 66):                                                         # four recordings a note: its own, and its neighbours' retuned, so that sixteen at once are a section and not one loud trombone
    n = "C Cs D Ds E F Fs G Gs A As B".split()[m % 12] + str(m // 12 - 1); near = sorted(S, key=lambda q: abs(q[0] - m))[:4]; assert abs(near[3][0] - m) < 3.5, (n, near)
    for k, (have, f) in enumerate(near):
        x, sr = iowa.take(f); x = np.interp(np.arange(0, len(x) - 1, sr / SR * 2 ** ((m - have) / 12)), np.arange(len(x)), x); w = np.abs(x); x = x[max(0, int(np.argmax(w > w.max() * .05)) - int(.01 * SR)):]
        y = fade(x[:int(3.4 * SR)], .003, .35); y = y / np.sqrt((y[:int(1.5 * SR)] ** 2).mean()) * .05; assert abs(y).max() < .97, (n, k); sf.write("/var/tmp/tb.wav", y, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/var/tmp/tb.wav", "-ac", "1", "-ar", "44100", "-b:a", "96k", str(O / f"trombone/{n}{'-' + str(k + 1) if k else ''}.mp3")], check=True)
c = collections.defaultdict(collections.Counter)
for r in D: c[(r["instrument"], r["group"])][r["enters"]] += 1
for k in sorted(c): print(*k, dict(c[k]))
print(len(D), "musicians;", len(list((O / "trombone").glob("*.mp3"))), "notes")
import jam; ORIG = jam.rules
for arm, f in (("none", "rules-band-no-example"), ("wait", "rules-band-everybody-waiting"), ("first", "rules-band-goes-first")):
    jam.rules = ORIG; src = (J / "example.py").read_text(); g = {"__file__": str(J / "example.py"), "__name__": "x"}; old = sys.argv; sys.argv = ["example.py", arm]; exec(src[:src.index("async def one")], g); sys.argv = old
    t = "As the system prompt:\n\n" + g["rules"]("trombone", g["Namespace"](bpm=96, rounds=16, lights="on", agreed="", scene=None, talk=False)).strip() + "\n\nAnd then, as the first message:\n\nRound 1 of 16. Your two bars, please.\n"
    if arm == "none": import difflib; d = [l for l in difflib.unified_diff((O / f"{f}.txt").read_text().splitlines(), t.splitlines(), lineterm="") if l.strip()]; print("the old file again:", "the same" if not d else d[:12])
    else: (O / f"{f}.txt").write_text(t)
