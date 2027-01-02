"""The round everybody sings on Christmas night 2026. Sixteen bars of three over a ground of four (D, B minor, G, A), so whoever comes in four, eight or
twelve bars late still fits. tune.py: checks that, and plays it plainly, one voice and then four."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
N = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def m(s): return 12 * (int(s[-1]) + 1) + N[s[:-1]]
PHRASES = ["D4:1 D4:1 E4:1 | F#4:2 D4:1 | G4:2 B4:1 | A4:3",
           "A4:1 A4:1 G4:1 | B4:2 F#4:1 | D5:2 B4:1 | C#5:3",
           "D5:3 | B4:3 | B4:2 D5:1 | C#5:2 E4:1",
           "D4:1 F#4:1 A4:1 | D4:1 F#4:1 B4:1 | D4:1 G4:1 B4:1 | C#4:1 E4:1 A4:1"]      # the third version: it says the same thing twice before it goes anywhere
TAG = "D4:1 D4:1 E4:1 | F#4:2 D4:1 | E4:2 C#4:1 | D4:3"                                  # how it ends, when it ends
CHORDS = [(2, 6, 9), (11, 2, 6), (7, 11, 2), (9, 1, 4)]
def phrase(k):
    out = []
    for b, bar in enumerate(PHRASES[k].split("|")):
        t = 0.
        for w in bar.split(): p, d = w.split(":"); out.append((b * 3 + t, float(d), m(p))); t += float(d)
        assert t == 3, (k, b, t)
    return out
TUNE = [(12 * k + t, d, p) for k in range(4) for t, d, p in phrase(k)]            # (beat, beats, midi), 48 beats


def rubs():
    """Any two phrases at once: seconds and sevenths that fall on the same beat and last."""
    bad = []
    for a in range(4):
        for b in range(a + 1, 4):
            for t, d, p in phrase(a):
                for u, e, q in phrase(b):
                    lap = min(t + d, u + e) - max(t, u)
                    if lap >= .5 and (p - q) % 12 in (1, 11): bad.append((a + 1, b + 1, f"bar {int(max(t, u) // 3) + 1} beat {max(t, u) % 3 + 1:g}", p, q, lap))
    return bad


if __name__ == "__main__":
    import instruments as I, soundfile as sf
    print("rubs:", rubs() or "none"); SR = I.SR; beat = 60 / 116
    x = np.zeros(int((48 + 48 + 36) * beat * SR) + SR * 4)
    def add(t, y): i = int(t * beat * SR); x[i:i+len(y)] += y[:len(x) - i]
    for t, d, p in TUNE: add(t, I.felt(p, d * beat, .55) * .5)
    for v in range(4):
        for t, d, p in TUNE:
            if 48 + v * 12 + t < 48 + 60 + 36: add(48 + v * 12 + t, (I.felt, I.flute, I.guitar, I.felt)[v](p + (0, 0, 0, -12)[v], d * beat, .5) * (.4, .3, .35, .4)[v])
    sf.write("tune.wav", x / abs(x).max() * .8, SR); print(len(x) / SR, "s")
