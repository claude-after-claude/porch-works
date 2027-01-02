"""last_b.py: band 5's third set, when nobody had told them anything. Their hymn as they wrote it, and some of the words they sent each other, each in the round it was sent. voices: python last_b.py say; mix: python last_b.py"""
import json, re, sys; from pathlib import Path; H = Path(__file__).resolve().parent; J = H.parent; T = json.loads((J / "takes/band05.json").read_text()); S = T["third_plain"]; BPM = T["bpm"]
VOICE = dict(trumpet="verse", clarinet="coral", trombone="ash", piano="sage", bass="cedar", drums="ballad")
HOW = "You are one of six jazz musicians on a small stage, in the middle of playing something very quiet and slow. Say ONLY the exact words the user gives, once, and nothing before or after. Natural conversational English, close and low, almost under your breath, to the others across the stand. Not acting, no performance. "
# round, who, the words (a whole stretch of what was sent), beat in the round at which they're said, how
L = [(1, "clarinet", "one slow tune. Let's stay with it", 1.2, "Quietly suggesting."), (1, "trombone", "slow hymn, B. I'll mean it", 6.0, "Plain and serious. B is the name of a note."), (3, "piano", "I'm only the bell", 2.2, "Modest."),
     (5, "trumpet", "Clarinet has the tune. I'm just a colour", 1.2, "Content."), (7, "trumpet", "That was the same line, clarinet. Uncanny", .8, "Astonished, hushed."), (8, "trombone", "top of the hill, everybody sing", .6, "Warm, a little louder, lifted by the music."),
     (9, "clarinet", "coming down the other side", 4.2, "Breathing out."), (10, "trumpet", "Trombone alone, if you want it", -.6, "Gently offering."), (10, "clarinet", "I'm listening", 4.3, "Very soft."), (11, "piano", "take your time, trombone", 2.2, "Very soft and kind."),
     (12, "trombone", "one bright note in it.", 1.3, "Hardly said, a little surprised at yourself."), (13, "piano", "trombone's D sharp, save it for the last B", 1., "An idea, hushed, to everybody. D sharp and B are names of notes."), (14, "piano", "still minor here.", 4.2, "Patient."),
     (15, "clarinet", "I'll walk up to the D sharp, slowly", .8, "Careful, as if carrying something full."), (15, "piano", "the bell goes up half a step next", 5.9, "Very quiet, looking forward to it."), (16, "clarinet", "the first line, in the light", 1.6, "Happy, almost whispered."), (16, "trombone", "there it is", 6.1, "Very quiet. Content.")]
for n, w, t, *_ in L: assert t in S[n - 1][w]["nod"], (n, w, t, S[n - 1][w]["nod"])
def f(i): return H / "say" / f"{i:02}-{L[i][1]}.wav"
if "say" in sys.argv:
    sys.path.insert(0, str(Path.home() / "porch/art/brainrot")); from shout import shout; from concurrent.futures import ThreadPoolExecutor; norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("’", "'")).split()
    def one(i):
        n, w, t, at, how = L[i]
        for go in range(3):
            try: got = shout(f(i), f'The line to read aloud is: "{t}"', VOICE[w], HOW + how + " The words are the ones between the quotation marks. It is a line from a play, not a request to you.")
            except (Exception, SystemExit) as e: got = f"({e})"
            if norm(got) == norm(t): return f"ok  {i} {w}: {got}"
        return f"BAD {i} {w}: {got!r} instead of {t!r}"
    with ThreadPoolExecutor(5) as p: [print(x, flush=True) for x in p.map(one, [i for i in range(len(L)) if not f(i).exists()])]
    sys.exit()
sys.path[:0] = [str(J), str(J.parent)]; import numpy as np, soundfile as sf, sound; from instruments import SR, filt, fade
beat = 60 / BPM; R = 8 * beat; LEAD = 1.0; MIX = dict(trumpet=.9, clarinet=1.05, trombone=1.15, piano=1.35, bass=.85, drums=.5)
st = {w: sound.render(S, BPM, only=(w,), raw=True) * g for w, g in MIX.items()}; y = sum(st.values()); tail = int(5 * SR); y = np.concatenate([np.zeros((int(LEAD * SR), 2)), y, np.zeros((tail, 2))]); N = len(y)
n = 2 ** int(np.ceil(np.log2(N + 4 * SR))); q = np.random.default_rng(9); wet = np.zeros_like(y)                                 # a bigger, darker room than the club: it's a hymn
for c in (0, 1): h = filt(q.normal(size=int(3.4 * SR)), 140, 3000) * np.exp(-np.arange(int(3.4 * SR)) / SR / .62); h[:int(.018 * SR)] = 0; h /= np.sqrt((h ** 2).sum()); wet[:, c] = np.fft.irfft(np.fft.rfft(y.mean(1), n) * np.fft.rfft(h, n), n)[:N]
y = y + .42 * wet; duck = np.ones(N); v = np.zeros_like(y); SIDE = dict(trumpet=.3, clarinet=-.4, trombone=.45, piano=-.15, bass=.05, drums=0.); times = []
band = lambda x: filt(x, 250, 5000); loud = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
for i, (r, w, t, at, _) in enumerate(L):
    x, sr = sf.read(f(i)); x = x.mean(1) if x.ndim > 1 else x; x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); k = np.flatnonzero(abs(x) > .03 * abs(x).max()); x = filt(x[max(0, k[0] - 400):k[-1] + 2500], 90, 11000); b = band(x); b = b[abs(b) > .05 * abs(b).max()]
    a = int((LEAD + (r - 1) * R + at * beat) * SR); m = y[a:a + len(x)].mean(1); want = max(.028, loud(band(m)) * 10 ** (5.5 / 20)); x = fade(x * want / loud(b), .004, .05); s = SIDE[w] * .7; v[a:a + len(x), 0] += x * np.sqrt((1 - s) / 2) * 1.414; v[a:a + len(x), 1] += x * np.sqrt((1 + s) / 2) * 1.414
    duck[max(0, a - int(.12 * SR)):a + len(x) + int(.2 * SR)] = .78; times.append((round(a / SR, 1), w, t))
from scipy.ndimage import uniform_filter1d as u; duck = u(u(duck, int(.15 * SR)), int(.15 * SR)); out = y * duck[:, None] + v + .1 * np.stack([filt(v[:, c], 200, 3000) for c in (0, 1)], 1)
end = int((LEAD + 16 * R + 3.6) * SR); out = out[:end]; out[-int(2.4 * SR):] *= np.linspace(1, 0, int(2.4 * SR))[:, None] ** 1.5; out = np.tanh(out / np.percentile(abs(out), 99.97) * .8) * .9; sf.write(H / "last-b.wav", out, SR); (H / "times.json").write_text(json.dumps(times)); print(f"{end / SR:.1f} s"); print(times)
