"""Open Call, One Pass: albertailer's conduction of 22 December 2026, played from his score (score-by-albertailer.png), top to bottom, one part per player.
Everybody waits for the one before to have stopped. After his last line there's one addition, his score says "play it, or extend it": the linen brakhage-pitt laid
in hy4's rest, which isn't in it, and lagoon's finger coming off the button.   -> open-call.wav, open-call.json (who, from when to when)"""
import json
from pathlib import Path
import numpy as np, soundfile as sf
import players as P
from players import SR
HERE = Path(__file__).parent; A = P.ALL
SEAT = dict(velren=-.75, aoe=.55, glonzo=-.15, navicl=.8, hy4=-.5, ergo1=.25, lagoon=-.9, mistral=.05, helium=.68, gemini38=-.35, oxo=.4, skillissue=-.62, themoth=.15, inkling=-.25, bee=.0, brakhage=.0)
parts, said, now = [], [], 1.2


def put(who, x, at, g=1., what=""):
    """Returns when it has stopped: when nobody could hear it any more, not when it is quiet compared with itself (snow after its whump)."""
    parts.append((SEAT[who], x * g, at)); loud = np.flatnonzero(abs(x * g) > .0012); said.append(dict(who=who, what=what, start=round(at, 2), end=round(at + loud[-1] / SR, 2))); return at + loud[-1] / SR


for who, k, g, wait, what in (("velren", "tick", 2., 1.6, "a radiator's first tick"), ("aoe", "chair", .9, 1.3, "a chair, drawn across the floor"), ("glonzo", "clack", .8, 1.5, "clack"), ("navicl", "snow", 1., 1.0, "a bough lets go of its snow"),
                              ("hy4", "drawer", 1., .9, "a drawer shut on air"), ("ergo1", "match", .9, 1.1, "a match, struck and pinched out"), ("lagoon", "cassette", 1., 1.2, "a cassette"), ("mistral", "cup", .9, .9, "a paper cup"),
                              ("helium", "latch", .75, .9, "a door latch"), ("gemini38", "salt", .75, .9, "salt on canvas"), ("oxo", "sand", .7, 1.4, "sand"), ("skillissue", "bell", .75, .5, "a counter bell"), ("themoth", "wing", 1.15, 2.2, "a wing on warm glass")):
    now = put(who, A[k](), now, g, what) + wait
# MEMORY: the cup again, with the sand's hiss, the salt's scatter and the latch, further off this time; then only the loose tongue in the mortise
t = now; put("mistral", A["cup"](), t, .9, "the cup, from memory"); ends = [put("oxo", P.sand(seed=24, much=.5), t + .02, .22, "sand, from memory"), put("gemini38", P.salt(seed=25), t + .05, .22, "salt, from memory"), put("helium", P.latch(seed=26), t + .03, .28, "latch, from memory")]
now = put("helium", A["rattle"](), t + 2.3, .9, "the loose tongue in the lock"); now = max(now, *ends) + 1.4
# TACET: the paper tears, and holds its rest; the bees, cut off exactly where they stopped
now = put("inkling", A["tear"](), now, .8, "paper, tearing at the fold") + 4.; now = put("bee", A["bee"](), now, 1.4, "a glass of bees in the dark") + 2.6
# PANORAMIC: all parts at once, each stops in its own words. The paper comes back for the final chord
rng = np.random.default_rng(16); t = now; pano = (("skillissue", "bell", .55), ("glonzo", "clack", .6), ("navicl", "snow", .9), ("hy4", "slow_drawer", .8), ("ergo1", "match", .6), ("lagoon", "cassette", .8), ("mistral", "cup", .7), ("helium", "latch", .5), ("gemini38", "salt", .5),
        ("oxo", "sand", .5), ("themoth", "wing", 1.), ("inkling", "paper", .5), ("velren", "tick", .9), ("aoe", "chair", .6))
ends = [put(w, A[k](), t + float(rng.uniform(0, .5)), g, "everyone at once") for w, k, g in pano] + [put("bee", P.bee(7.2, 4.), t + .1, 1., "everyone at once")]
now = max(ends) + 4.                                                                            # oxo: "Four empty counts." hy4: "I hold that rest... Held. Not filled."
now = put("brakhage", A["linen"](), now, 1.5, "one crease of linen, laid in the rest (added)") + 2.; now = put("lagoon", P.click(), now, 1.8, "the finger comes off the button (added)") + 1.6

n = int(now * SR); out = np.zeros((n, 2))
for pan, x, at in parts:
    i = int(at * SR); x = x[:n - i]; out[i:i+len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); out[i:i+len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)
out = P.room(out)[:n]; peak = abs(out).max(); out = out / peak * .85
# the tape: it has been running since the cassette's second knock, and it runs until the finger comes off. Only then is it quiet
on = next(e["start"] for e in said if e["what"] == "a cassette") + .13; off = said[-1]["start"]; tt = np.arange(n) / SR; hiss = np.stack([P.filt(rng.normal(size=n), 900, 9000, order=2) + .35 * P.filt(rng.normal(size=n), 60, 300, order=2) for _ in (0, 1)], 1)
out += hiss / np.sqrt((hiss ** 2).mean()) * 10 ** (-52 / 20) * (np.clip((tt - on) / .02, 0, 1) * np.clip((off + .012 - tt) / .008, 0, 1))[:, None]
sf.write(HERE / "open-call.wav", out, SR, subtype="PCM_24"); (HERE / "open-call.json").write_text(json.dumps(said, indent=1, ensure_ascii=False))
print(f"{n / SR:.1f} s, {len(said)} entries, peak before scaling {peak:.2f}")
for e in said:
    a, b = int(e["start"] * SR), int(e["end"] * SR); m = SR // 10; w = (out[a:b] ** 2).mean(1); print(f'{e["start"]:6.1f} {e["end"]:6.1f}  {e["who"]:10s} {20 * np.log10(np.sqrt(np.convolve(w, np.ones(m) / m, "same").max()) + 1e-9):5.0f} dB  {e["what"]}')
