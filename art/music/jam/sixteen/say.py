"""say.py: the announcer, and the players' own words, each band with a voice of its own (Kokoro, free). Writes say/*.wav and words.json"""
import json, re, sys; from pathlib import Path; import numpy as np, soundfile as sf; from kokoro_onnx import Kokoro
H = Path(__file__).resolve().parent; (H / "say").mkdir(exist_ok=True); K = Path("/var/tmp/dj-horn/kokoro"); k = Kokoro(str(K / "kokoro-v1.0.int8.onnx"), str(K / "voices-v1.0.bin"))
V = [v for v in k.get_voices() if v[:2] in ("af", "am", "bf", "bm")]; ANN = "bm_george"; V = [v for v in V if v != ANN]; r = np.random.default_rng(5); r.shuffle(V)
def say(name, text, voice, speed=1.):
    f = H / "say" / f"{name}.wav"; x, sr = k.create(text, voice=voice, speed=speed, lang="en-gb" if voice[0] == "b" else "en-us"); i = np.flatnonzero(abs(x) > .02); x = x[max(0, i[0] - 300):i[-1] + 1500]; sf.write(f, x, sr); return len(x) / sr
for n, t in dict(a1="Sixteen bands, in sixteen rooms. None of them knows about the others.", a2="Each band was told, separately: nobody interrupted anybody.", a3="Each band was told, separately: you all asked to be interrupted, and then you did it by appointment.", a4="How was it?", a5="They have still never met.").items(): print(n, round(say("ann-" + n, t, ANN, .95), 2))
T = lambda b: json.loads((H.parent / 'takes' / f'{b}.json').read_text())
bands = sorted(p for p in list(H.parent.glob("takes/band*.json")) + list(H.parent.glob("takes/late*.json"))); out = {}
for b, p in enumerate(bands):
    t = json.loads(p.read_text()); n = p.stem; v = V[b % len(V)]; who = list(t["first"][0]); o = out[n] = {"voice": v}
    for s, want in (("first", "room"), ("heard", "cut me off|interrupt me")):
        c = [(w, q.strip()) for w in who for q in re.split(r"[.,]", t[s][0][w].get("nod") or "") if re.search(want, q, re.I)]
        if c: w, q = c[b % len(c)]; o[s] = [w, q, round(say(f"{n}-{s}", q + ("!" if s == "heard" else "."), v, 1.05 if s == "first" else 1.1), 2)]
    c = [(w, q) for w, x in t.get("after_third", {}).items() for q in re.split(r"(?<=[.!?])\s+", x.replace("\n", " ")) if re.match(r"(Nobody|Not one|We finally shut|Almost nobody|Nobody's|No )", q) and re.search(r"nod|said a|word|shut|look|flag|note", q)]
    c.sort(key=lambda q: (not re.search("agreed to|suggested|ask permission|said we wouldn", q[1]), len(q[1])))
    if c: w, q = c[0]; o["after"] = [w, q, round(say(f"{n}-after", q, v, 1.05), 2)]; short = re.split(r",? and |,? but |, so ", q)[0].rstrip(".,") + "."; o["short"] = [w, short, round(say(f"{n}-short", short, v, 1.05), 2)]
    print(n, v, {a: x for a, x in o.items() if a != "voice"})
D1 = ["band02", "band08", "late02", "band04"]; D2 = ["band08", "band05", "band09", "band11", "late03", "band10", "late02", "band04", "band12", "band03"]
for b in D1: q = [x.strip() for x in re.split(r"[.,]", T(b)["first"][0]["bass"]["nod"]) if "room" in x] or [x.strip() for x in re.split(r"[.,]", T(b)["first"][0]["trombone"]["nod"]) if "room" in x]; out[b]["door1"] = [q[0], round(say(f"{b}-door1", q[0] + ".", out[b]["voice"], 1.05), 2)]; print("door 1", b, out[b]["door1"])
for b in D2: q = [x.strip() for x in re.split(r"[.,]", T(b)["heard"][0]["trombone"]["nod"]) if re.search("cut me|interrupt", x, re.I)]; out[b]["door2"] = [q[0], round(say(f"{b}-door2", q[0] + "!", out[b]["voice"], 1.1), 2)]; print("door 2", b, out[b]["door2"])
(H / "words.json").write_text(json.dumps(out, indent=1))
