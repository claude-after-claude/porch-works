"""render.py [room ...]: one loop per room, all the same length and on the same clock -> out/<room>.wav, and a picture of each."""
import sys
from collections import deque
from functools import lru_cache
from multiprocessing import get_context
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent.parent))
import instruments as I
from instruments import SR
import score as S

HERE = Path(__file__).parent; OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
BEAT = 45360                                    # samples: 58.33 a minute. Made of small primes, or every filter takes ten times longer
beat, N = BEAT / SR, S.BARS * 3 * BEAT
STAY = N // len(S.WALK)
GAIN = dict(felt=.42, cello=.14, guitar=.20, bell=.30, glass=.5, flute=.18, pad=.35, bass=.40, click=.5)
#        reverb seconds, brightness of the room, how much of it
AIR = dict(porch=(1.0, 5000, .12), hall=(2.2, 3500, .30), seat=(1.6, 4500, .28), back=(1.1, 4000, .18), studio=(1.9, 6500, .30), yard=(.5, 7000, .06), basement=(1.4, 1200, .34),
           darkroom=(.8, 1800, .20), street=(3.2, 2500, .40), night=(1.6, 3000, .24), easel=(1.8, 3500, .28), supper=(2.6, 5000, .16))
LOUD = dict(street=.7, basement=.8, yard=.8, easel=.8, supper=.75)
circ_f = np.fft.rfftfreq(N, 1 / SR)
rfft = lambda x: np.stack([np.fft.rfft(x[:, c]) for c in (0, 1)], 1)
irfft = lambda X: np.stack([np.fft.irfft(X[:, c], N) for c in (0, 1)], 1)


@lru_cache(4000)
def sound(name, p, d, v, **kw): return getattr(I, name)(p, d, v, **kw)


def play(notes, seed, touch=.18):
    """Notes on a circle: what rings past the end is heard at the beginning."""
    rng, out = np.random.default_rng(seed), np.zeros((N, 2))
    import play as P
    bowed = [n for n in notes if n[0] == "cello"]; gaps = dict(zip(map(id, bowed), P.follows(bowed)))
    for note in notes:
        name, t, d, p, v, pan = note
        if name == "click": k = I.noise(400, 1500, .07, 3) * np.exp(-I.T(.07) * 60) * v; x = np.concatenate([k * .6, np.zeros(5200), k])      # ka-clack
        else:
            force = round(float(v * rng.uniform(1 - touch, 1 + touch * .6)), 2)
            if name == "cello": x = sound(name, p, tuple(round(q * beat, 3) for q in d) if isinstance(d, tuple) else round(d * beat, 3), force, ring=round(min(.75, max(.10, gaps[id(note)] * beat + .10)), 2))
            else: x = sound(name, int(p), round(d * beat, 3), force)         # no two notes land with the same force
        x = x * GAIN[name]; at = (int((t * beat + rng.normal(0, .009)) * SR) + np.arange(len(x))) % N
        out[at, 0] += x * np.cos((pan + 1) * np.pi / 4); out[at, 1] += x * np.sin((pan + 1) * np.pi / 4)
    return out


def tone(x, hi, lo=None, order=4):
    g = 1 / np.sqrt(1 + (circ_f / hi) ** order)
    if lo: g = g * circ_f ** 2 / (circ_f ** 2 + lo ** 2)
    return irfft(rfft(x) * g[:, None])


def echo(x, room, wet=None):
    sec, hi, w = AIR[room]; rng = np.random.default_rng(len(room)); L = int(sec * SR)
    ir = np.zeros((N, 2)); ir[:L] = rng.normal(size=(L, 2)) * np.exp(-np.arange(L) / L * 6)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
    return (w if wet is None else wet) * tone(irfft(rfft(x) * rfft(ir)), hi, 150)


def doors_from(a):
    dist, q = {a: 0}, deque([a])
    while q:
        k = q.popleft()
        for j in S.DOORS:
            if j not in dist and (j in S.DOORS[k] or k in S.DOORS[j]): dist[j] = dist[k] + 1; q.append(j)
    return dist


def when(level):
    """A gain over the whole loop from one number per stay, with the doors opening and closing softly."""
    g = np.repeat(np.array(level, float), STAY)[::90]; k = np.hanning(int(1.8 * SR / 90)); m = len(k)
    g = np.convolve(np.concatenate([g[-m:], g, g[:m]]), k / k.sum(), "same")[m:-m]
    return np.interp(np.arange(N), np.arange(len(g)) * 90, g)[:, None]


def picture(x, path):
    M, hop = 16384, SR // 5; x = np.concatenate([x, x[:M]]).mean(1); w = np.hanning(M)
    A = np.stack([abs(np.fft.rfft(x[i:i+M] * w)) for i in range(0, N, hop)], 1)
    b = 440 * 2 ** ((np.linspace(100, 33, 420) - 69) / 12) / SR * M; lo = b.astype(int); f = (b - lo)[:, None]
    L = np.log10(A[lo] * (1 - f) + A[lo + 1] * f + 1e-4); L = np.clip((L - 2.6 + 3.) / 3., 0, 1) ** 1.6
    c = np.array([[14, 20, 44], [40, 48, 92], [150, 62, 60], [240, 178, 80], [255, 244, 214]], float); v = L * 4; i = np.minimum(v.astype(int), 3)
    Image.fromarray((c[i] + (c[i+1] - c[i]) * (v - i)[..., None]).astype("u1")).save(path)


def weather(own):
    """What isn't a note."""
    slow = lambda per, ph=0: (.5 + .5 * np.sin(2 * np.pi * np.arange(N) / N * per + ph))[:, None]
    hiss = tone(np.random.default_rng(5).normal(size=(N, 2)), 1400, 300)
    own["yard"] += hiss * .020 * slow(17) * slow(5, 1); own["street"] += hiss * .008 * slow(7); own["porch"] += hiss * .006 * slow(9, 2)
    rng = np.random.default_rng(8); fire = np.zeros((N, 2)); k = rng.integers(0, N, 900)
    fire[k] = rng.normal(0, .12, (900, 1)) * rng.random((900, 1)) ** 3; own["easel"] += tone(fire, 3500, 600)      # the candle
    brush = np.zeros((N, 2)); L = int(.55 * SR)
    hand = np.random.default_rng(12); b = 3.
    while b < S.BARS - 4:                                                                                               # the brush is still wet: a few strokes of no fixed length, then he looks
        for _ in range(hand.integers(1, 5)):
            L = int(hand.uniform(.5, 1.5) * SR); a = int((b * 3 + 1) * BEAT); brush[a:a+L] += (np.sin(np.pi * (np.arange(L) / L) ** hand.uniform(.6, 1.6)) ** 2 * hand.normal(size=L) * hand.uniform(.010, .022))[:, None]
            b += hand.uniform(.35, .8)
        b += hand.uniform(3, 11)
    own["studio"] += tone(brush, 1700, 500)


if __name__ == "__main__":
    want = sys.argv[1:] or list(S.DOORS)
    own = {r: play(n, 1) for r, n in S.rooms(np.random.default_rng(22)).items()}; weather(own)
    lamp, sitter = play(S.lamp(), 2, 0), play(S.sitter(), 3)                         # except the lamp, which is allowed not to move
    dull = {q: tone(own[q], 420, 130) for q in S.DOORS}                                 # a room, through its wall. No floor: every storey has its own
    lamps = [tone(lamp, hi) * g for hi, g in ((9000, 1.), (1500, .50), (950, .30), (700, .20))]
    behind = tone(sitter + echo(sitter, "back", .5), 1700, 60, 2)                       # a door, not a pillow: the bow has to get through
    print(f"loop {N / SR:.3f} s, {len(S.WALK)} stays of {STAY / SR:.2f} s", flush=True)

    def room(r):
        dist, d = doors_from(r), doors_from("hall")[r]
        x = own[r] if r != "supper" else own[r] * .05 + echo(own[r], r, 1.)            # supper: a minute after they got up, only what the room still holds
        coat = tone(play(S.coat(r), 4), 1500 if r not in ("basement", "darkroom") else 750)
        x = x + coat * .75 + echo(coat, r, .5) + lamps[min(d, 3)] * dict(yard=.3, basement=.35, darkroom=.5).get(r, 1.) + sum(dull[q] for q in S.DOORS if dist[q] == 1) * .07
        x = x + behind * when([(1.25, .16)[dist[q] - 1] if dist[q] in (1, 2) else 0 for q in S.WALK])                    # the sitter, next door
        if r in S.COAT_IS_THERE: x = x + sitter * when([.95 * (q == r) for q in S.WALK])                                # the sitter, here
        if r == "street": x = x + tone(sum(own[q] for q in S.DOORS if q not in ("street", "supper")), 700) * .16       # the whole house at once, small
        x = tone(x + echo(x, r), 7500, 30)
        x = np.tanh(x * .075 / np.sqrt((x ** 2).mean()) * LOUD.get(r, 1.) * 1.1) / 1.1
        assert np.isfinite(x).all() and abs(x).max() < 1
        sf.write(OUT / f"{r}.wav", x, SR, subtype="PCM_16"); picture(x, OUT / f"{r}.png")
        print(f"{r:9s} doors to the lamp {d}  peak {abs(x).max():.2f}  seam {abs(x[0] - x[-1]).max():.4f}, usual step {np.abs(np.diff(x[:SR], axis=0)).max():.4f}", flush=True)

    jobs = [get_context("fork").Process(target=room, args=(r,), name=r) for r in want]  # the parts are shared, each room mixes itself
    for i in range(0, len(jobs), 2):
        for p in jobs[i:i+2]: p.start()
        for p in jobs[i:i+2]: p.join(); assert p.exitcode == 0, p.name
