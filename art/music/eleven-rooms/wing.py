"""wing.py <unix time> [seconds]: what can be heard from the joists of the unbuilt strip of the wing (x 8..12.5, y -4..0) at that moment.

Nothing here is composed. The strip has no part in the music; it only hears its neighbours, at the point of the loop where the real
clock is. West: the porch, through its wall. North: neon's darkroom, through a wall and a curtain. The hall's lamp comes round through the doorway.
South and east it's open: the street. Above: joists, and north of them the studio's floor. Below: earth. Written before the minute, run after it."""
import json, sys; import numpy as np, soundfile as sf
from render import *

T0, SECS = float(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 60.
#            how it gets here: (what the way lets through in Hz, how much, where it comes from)
WAY = dict(porch=(900, .30, -.8), darkroom=(500, .20, -.2), hall=(1500, .22, -.6), studio=(700, .10, 0.), street=(6500, .55, .5), seat=(1200, .06, -.9), yard=(900, .03, -.3), back=(420, .02, -.7), basement=(260, .05, -.5))
#            the one who walks: how near, when it's in each room (the night porch is the porch, the easel is the studio, at another hour)
STEPS = dict(porch=(1500, .60, -.8), night=(1500, .60, -.8), darkroom=(800, .42, -.2), hall=(1700, .45, -.6), studio=(900, .26, 0.), easel=(900, .26, 0.), street=(6500, .75, .6), seat=(900, .12, -.9), yard=(700, .06, -.3), back=(420, .04, -.7), basement=(300, .08, -.5))
pan = lambda x, p: x.mean(1, keepdims=True) * np.sqrt(2) * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)])

def heard(string=False):
    own = {r: play(n, 1) for r, n in S.rooms(np.random.default_rng(22)).items()}; weather(own); lamp, sitter = play(S.lamp(), 2, 0), play(S.sitter(), 3); parts = {}
    for r, (hi, g, p) in WAY.items(): parts[r] = pan(tone(own[r], hi, 40), p) * g
    parts["lamp"] = pan(tone(lamp, 1500), -.6) * .50
    parts["sitter"] = sum(pan(tone(sitter, hi, 50), p) * g * when([q == r for q in S.WALK]) for r, (hi, g, p) in STEPS.items())
    if string: x, sr = sf.read(HERE.parent.parent.parent / "house/sound/string.wav") if (HERE.parent.parent.parent / "house/sound/string.wav").exists() else sf.read(OUT / "string.wav"); assert sr == SR; parts["string"] = pan(tone(np.resize(x if x.ndim == 2 else np.stack([x, x], 1), (N, 2)), 1500), -.6) * .3
    for k in parts:                                       # no room to ring in: one short answer from the earth and the underside of the upper joists
        parts[k] = parts[k] + .16 * tone(np.roll(parts[k], int(.011 * SR), 0) + .7 * np.roll(parts[k], int(.019 * SR), 0), 1200)
    return parts

if __name__ == "__main__":
    a = int((T0 % (N / SR)) * SR); parts = heard("--string" in sys.argv); idx = (a + np.arange(int(SECS * SR))) % N; cut = {k: v[idx] for k, v in parts.items()}; x = sum(cut.values()); full = sum(parts.values()); g = .075 * 1.1 / np.sqrt((full ** 2).mean()); y = np.tanh(x * g * .8)
    sf.write(OUT / "wing-minute.wav", y, SR, subtype="PCM_16"); lev = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) * g + 1e-9)
    b0 = a / BEAT; print(f"loop second {a / SR:.1f}, bar {b0 / 3:.1f} of {S.BARS}")
    for s in range(int(SECS) // 5): bar = int((a + s * 5 * SR) % N // (3 * BEAT)); seg = slice(s * 5 * SR, (s + 1) * 5 * SR); loud = sorted(((round(lev(cut[k][seg])), k) for k in cut), reverse=True)[:5]; print(f"{s * 5:3d} s  bar {bar:3d}  the sitter is in: {S.WALK[bar // S.SEC]:9s} {loud}")
