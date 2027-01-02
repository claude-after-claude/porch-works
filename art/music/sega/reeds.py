"""reeds.py: an accordion made of two mouth organs (Hohner Super 64) that don't quite agree, and a tenor saxophone. All from the Versilian Community Sample Library, CC0, in /var/tmp/sega/vcsl (fetch: see CREDITS.md)."""
from band import *; V2 = Path("/var/tmp/sega/vcsl")
def f0(y, lo=50, hi=1600):
    """pitch by how well the sound fits on top of itself"""
    z = y[int(.25 * SR):int(.25 * SR) + 16384]; z = z - z.mean(); S = np.abs(np.fft.rfft(z * np.hanning(len(z)), 1 << 17)) ** 2; ac = np.fft.irfft(S)[:SR // lo]; ac /= ac[0]; a = SR // hi; top = ac[a:].max(); k = next(i for i in range(a, len(ac) - 1) if ac[i] > .88 * top and ac[i] >= ac[i - 1] and ac[i] >= ac[i + 1]); p = k + .5 * (ac[k - 1] - ac[k + 1]) / (ac[k - 1] - 2 * ac[k] + ac[k + 1] + 1e-12); return 69 + 12 * np.log2(SR / p / 440)
@lru_cache(None)
def shelf(what):
    out = []
    for p in sorted(V2.glob(f"{what}*.wav")):
        x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); e = np.sqrt(np.convolve(x ** 2, np.ones(220) / 220, "same")); on = int(np.argmax(e > .35 * e.max())); m = f0(x[on:]) if len(x) - on > .7 * SR else None
        n = p.stem.split("_Main_")[1].split("_")[0] if "_Main_" in p.stem else p.stem.split("_")[-1]; name = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[n[0]] + ("#" in n) + 12 * (int(n[-1]) + 2)   # both are labelled an octave low; the name knows the octave, the ruler knows the cents
        m = name if m is None else name + (m - name + 6) % 12 - 6; assert abs(m - name) < .5, (p.stem, m, name)
        x = x[max(0, on - 200):]; out.append((m, x / rms(x[:int(.25 * SR)]), p.stem))
    return out
def tuned(y, have, m, n, start=0.):
    """n samples of it at pitch m; if it's too short it goes back and forth"""
    pos = start + np.arange(n) * 2 ** ((m - have) / 12); span = len(y) - 2; turn = .3 * span; over = pos > span; pos = np.where(over, turn + abs((pos - span + (span - turn)) % (2 * (span - turn)) - (span - turn)), pos); return np.interp(pos, np.arange(len(y)), y)
def reed(m, d, v=.7, R=np.random.default_rng(0)):
    """one key: two reeds 14 cents apart, and the octave above a little"""
    n = int((d + .05) * SR); t = np.arange(n) / SR; out = np.zeros(n); A, B_ = shelf("Sustains_Accented"), shelf("Sustains_Normal")
    for L, off, g in ((A if v > .55 else B_, -.07, 1.), (B_, .07, .9), (B_, 12.03, .28)):
        q = min(L, key=lambda q: abs(q[0] - m - off)); out += g * tuned(q[1], q[0], m + off, n)
    air = np.interp(t, [0, .03, .12, max(.13, d), d + .05], [.75, 1.12, 1., .92, .9]); return out * air * np.clip(t / .008, 0, 1) * np.clip((t[-1] - t) / .035, 0, 1) * (.35 + .65 * v)
def kord(B, bar, notes, gain=1., v=.72, pan=-.08, bus="kord", graces=.35, scale=None):
    for i, (p, l, m) in enumerate(notes):
        a = sec(B, bar, p, "hands" if p % 3 == 0 else "skin"); nxt = notes[i + 1] if i + 1 < len(notes) else None; b = sec(B, bar, p + l, "hands"); touch = nxt and nxt[0] <= p + l; d = (b - a) * (1.0 if touch and nxt[2] != m else .78 if touch else .9); w = v * B.R.uniform(.86, 1.08) * (1.1 if p % 3 == 0 else .95) * (.84 + .26 * np.sin(np.pi * min(1, (p + .5 * l) / (notes[-1][0] + notes[-1][1])))); a += B.R.normal(0, .009)
        if scale and i and l >= 2 and B.R.random() < graces: up_ = min(s for s in scale if s > m); B.add(bus, reed(up_, .045, w), a - .012, .1 * gain, pan); a += .04; d -= .04
        B.add(bus, reed(m, d, w), a, .1 * gain, pan)
def squeeze(B, bar, chord, places=(2, 5), l=.55, gain=1., mid=61, pan=.3):
    """the left hand: the chord, short, where the bass isn't"""
    for p in places:
        for pc in {x % 12 for x in chord}: m = min((o * 12 + pc for o in range(3, 8)), key=lambda q: abs(q - mid)); B.add("chank", reed(m, l * B.T.eighth(bar * 2), .5), sec(B, bar, p, "seeds"), .05 * gain, pan)
_play = iowa.play
def play(who, m, d, v=.6, how=None, pick=0):
    if who != "sax": return _play(who, m, d, v, how=how, pick=pick)
    L = shelf("Tenor-Saxophone_Staccato") if d < .30 else shelf("Tenor-Saxophone_Non-Vibrato"); loud = ("vl3", "vl2") if v > .55 else ("vl2", "vl1"); near = sorted(L, key=lambda q: abs(q[0] - m) + .4 * (loud[0] not in q[2])); q = near[pick % 2 if abs(near[1][0] - m) < 2.6 else 0]; n = int(d * SR) + 1; n = min(n, int((len(q[1]) - 3) / 2 ** ((m - q[0]) / 12))) if d < .3 else n
    y = tuned(q[1], q[0], m, n); t = np.arange(len(y)) / SR; return .12 * y * (.3 + .7 * v) * np.clip(t / .004, 0, 1)
iowa.play = play; jam.iowa.play = play
if __name__ == "__main__":
    for w in ("Sustains_Normal", "Sustains_Accented", "Tenor-Saxophone_Non-Vibrato"): print(w, " ".join(f"{q[2].split('_')[-1] if 'Sust' in w else q[2].split('_Main_')[1][:-4]}={q[0]:.2f}({len(q[1]) / SR:.1f}s)" for q in shelf(w)))
