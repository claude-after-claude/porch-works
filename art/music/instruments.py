"""Instruments for the porch, numpy only. Every function returns mono float samples at SR for a MIDI pitch.
Carried over from the DJ desk (Radio Lagon, 21 Dec 2026), where two Gemini producers with ears corrected them."""
from functools import lru_cache
from pathlib import Path
import numpy as np

SR = 44100
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR


def fade(x, a=.004, r=.08):
    n, k = min(len(x), int(r * SR)), min(len(x), int(a * SR))
    x[-n:] *= np.linspace(1, 0, n) ** 2; x[:k] *= np.linspace(0, 1, k)
    return x


def filt(x, lo=None, hi=None, order=4):
    n = 2 ** int(np.ceil(np.log2(len(x) + SR // 2)))
    f = np.fft.rfftfreq(n, 1 / SR); g = np.ones(len(f))
    if hi: g /= np.sqrt(1 + (f / hi) ** order)
    if lo: g *= f ** 2 / (f ** 2 + lo ** 2)
    return np.fft.irfft(np.fft.rfft(x, n) * g, n)[:len(x)]


def felt(m, d, v=.5):
    """Upright piano with the felt down."""
    t, f = T(d + 1.4), hz(m); x = np.zeros(len(t))
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + .0004 * k * k)
        if fk > 5000: break
        for dt in (-.0004, .0005):
            x += np.sin(2*np.pi*fk*(1 + dt)*t) * k ** -(2.3 - .9 * v) * (.7 * np.exp(-t * (1.6 + .55*k) * (f / 260) ** .4) + .3 * np.exp(-t * .5 * k))
    return fade((x * .5 + np.sin(2*np.pi*92*t) * np.exp(-t * 45) * .12) * v, .006, .9)


_TAKES = {}


def _take(m, need, skip=0.):
    """The recording nearest to m, in tune, at least `need` seconds of it, from `skip` of its length on."""
    if not _TAKES:
        import soundfile as sf
        for p in sorted((Path(__file__).parent / "cello-iowa").rglob("*.flac")): _TAKES[float(p.stem)] = sf.read(p)      # high/: the A string, from Bb3 up
    have = min(_TAKES, key=lambda q: abs(q - m)); x, sr = _TAKES[have]
    x = np.interp(np.arange(0, len(x) - 1, sr / SR * 2 ** ((m - have) / 12)), np.arange(len(x)), x)      # in tune, by less than a semitone
    need, k = int(need * SR) + int(skip * len(x)), int(.25 * SR); cut = int(skip * len(x))
    while len(x) < need:                                   # a longer bow than the one that was taken: go back a little and carry on, in phase
        a, b = int(len(x) * .35), int(len(x) * .72); ref = x[b:b+k]; lags = range(a, a + int(SR / hz(m)) * 2, 2)
        at = max(lags, key=lambda q: float(ref @ x[q:q+k])); w = np.linspace(0, 1, k)
        x = np.concatenate([x[:b], ref * np.cos(w * np.pi / 2) + x[at:at+k] * np.sin(w * np.pi / 2), x[at+k:]])
    return x[cut:need]


def cello(m, d, v=.5, ring=.75):
    """A real one: see cello-iowa/README.md. Two made of sines came before it: neon heard a horn, then an accordion.
    m and d may be tuples: several pitches under one bow (fable52's idea). v is how hard the bow presses: harder is brighter and rougher, not only louder.
    ring: how long it goes on after the bow has gone. One cello has one bow: if another note follows, keep it short, or two notes smear."""
    ms, ds = (m, d) if isinstance(m, tuple) else ((m,), (d,)); assert len(ms) == len(ds), (ms, ds)
    total = sum(ds); rng = np.random.default_rng(int(sum(ms) * 31 + total * 7)); out = np.zeros(0); bright = None
    joins = [int((.045 if abs(b - a) <= 2 else .10) * SR) for a, b in zip(ms, ms[1:])] + [0]                       # a finger comes down quickly; a hand takes longer to arrive
    for i, (p, l) in enumerate(zip(ms, ds)):
        last, came, goes = i == len(ms) - 1, joins[i - 1] if i else 0, joins[i]; n = int((l + (ring if last else 0)) * SR) + goes
        y = _take(p, n / SR + .06, 0. if i == 0 else .30); room = len(y) - n; t = np.arange(len(y)) / SR; grid = np.arange(0, t[-1] + .4, .35)      # only the first pitch has the bow's bite
        # three listeners who were told nothing: the held notes are rigid. So the hand trembles once a note has settled
        slow = np.interp(t, grid, rng.normal(size=len(grid)))
        cents = np.clip((t - .45) / .6, 0, 1) * (6.5 + 2.5 * np.roll(slow, SR // 5)) * np.sin(2*np.pi*(4.9*t + .55*np.cumsum(slow)/SR)) + 4 * slow
        # through a join both notes travel from the old pitch to the new one together, so it's one string moving and not two recordings
        glide = lambda k: .5 - .5 * np.cos(np.pi * np.linspace(0, 1, k))
        if goes: cents[n-goes:n] += 100 * (ms[i+1] - p) * glide(goes); cents[n:] = cents[n-1]
        if came: cents[:came] -= 100 * (p - ms[i-1]) * (1 - glide(came))
        at = np.arange(len(y)) + np.cumsum(2 ** (cents / 1200) - 1); at -= min(0, at.min()); y = np.interp(np.clip(at, 0, len(y) - 1), np.arange(len(y)), y)
        if came:                                           # start where the string already is in its swing
            ref = out[-came:]; lags = range(0, max(1, min(room, int(SR / hz(ms[i-1])) + 1)), 3); best = max(lags, key=lambda q: float(ref @ y[q:q+came])); y = y[best:]
        y = y[:n]; t = t[:len(y)]; y = y / np.sqrt((y ** 2).mean()) * (1 + .06 * slow[:len(y)])
        low = filt(y, hi=900, order=2); high = y - low; ratio = np.sqrt((high ** 2).mean() / (low ** 2).mean())
        if came:                                           # and with the colour it had, which then turns into this note's own
            y = low + high * np.exp(np.log(np.clip(bright / ratio, .5, 2.)) * np.exp(-t / .22)); w = np.linspace(0, 1, came); c = float(np.corrcoef(out[-came:], y[:came])[0, 1]); c = max(0., c)
            fall, rise = np.cos(w * np.pi / 2), np.sin(w * np.pi / 2); norm = 1 / np.sqrt(1 + 2 * c * fall * rise); y[:came] = (y[:came] * rise + out[-came:] * fall) * norm; out = out[:-came]
        seam = len(out); bright = ratio; out = np.concatenate([out, y])
        if came:                                           # a string doesn't get quieter because a finger lands on it
            r, a, b = int(.012 * SR), max(0, seam - int(.05 * SR)), min(len(out), seam + came + int(.05 * SR)); k = np.hanning(2 * r + 1); k /= k.sum()
            e = np.sqrt(np.convolve(out[max(0, a - r):b + r] ** 2, k, "same"))[a - max(0, a - r):][:b - a]; want = np.linspace(e[:r].mean(), e[-r:].mean(), b - a); out[a:b] *= np.clip(want / (e + 1e-6), .6, 2.) ** np.sin(np.linspace(0, np.pi, b - a)) ** .3
    t = np.arange(len(out)) / SR; lean = np.interp(t, [0, .10, total * .45, total, total + ring], [.70, .82, 1.12, .62, .0])      # one lean across all of them
    press = np.clip(v * lean / .52, .05, 2.2); low = filt(out, hi=900, order=2); high = out - low                                  # .52 is mf, the recording as it was made
    grain = filt(rng.normal(size=len(out)), 1200, 5000) * abs(low); grain *= .5 * np.sqrt((high ** 2).mean()) / (np.sqrt((grain ** 2).mean()) + 1e-9)
    x = low + high * press ** .9 + grain * np.clip(press - 1, 0, 1.2) * .5
    return fade(x / np.sqrt((x ** 2).mean()) * .36 * v * lean, .015, min(.30, ring))


@lru_cache(256)
def _string(m, take):
    """Karplus-Strong nylon string: a soft finger pluck in a damped loop, then a wooden body."""
    rng, f = np.random.default_rng([int(m), take]), hz(m)
    P, n = int(SR / f - .5), int(2.4 * SR)
    burst = rng.uniform(-1, 1, P)
    for _ in range(3): burst = .5 * (burst + np.roll(burst, 1))
    burst = burst - np.roll(burst, int(P * rng.uniform(.17, .23))); prev = burst - burst.mean()
    y = np.zeros(n + P); y[:P] = prev; loss = .5 ** (1 / (f * .55 * (220 / f) ** .5))
    for a in range(P, n, P):
        prev = loss * (.72 * prev + .28 * np.concatenate([[y[a-P-1] if a > P else prev[-1]], prev[:-1]])); y[a:a+P] = prev
    y = y[:n]; y = np.interp(np.arange(0, n - 1, f * (P + .28) / SR), np.arange(n), y)
    y = y + filt(y, 90, 260) * 1.3 + filt(y, 300, 700) * .5
    return y / abs(y).max()


def guitar(m, d, v=.5): return fade(filt(_string(m, int(d * 97 + v * 31) % 3)[:int((d + .5) * SR)].copy(), hi=2600) * v, .0008, .2)


def bell(m, d, v=.5):
    t, f = T(3.2), hz(m)
    return fade((np.sin(2*np.pi*f*t) * np.exp(-t*1.6) + .25 * np.sin(2*np.pi*f*3.93*t) * np.exp(-t*7)) * v, .003, .5)


def glass(m, d, v=.5):
    """A cup touched with a fingernail."""
    t, f = T(1.1), hz(m)
    return fade(sum(a * np.sin(2*np.pi*f*k*t) * np.exp(-t*r) for k, a, r in ((1, 1, 7), (2.71, .5, 12), (5.15, .25, 22))) * v, .001, .2)


def flute(m, d, v=.5):
    rng = np.random.default_rng(int(m * 100 + d * 10)); t = T(d + .3)
    vib = np.clip((t - .5) / .8, 0, 1) * .16 * np.sin(2*np.pi*4.7*t)
    ph = 2*np.pi*np.cumsum(hz(m + vib - .5*np.exp(-t/.05))) / SR
    air = filt(rng.normal(size=len(t)), 500, 2200) * (.10 + .14*np.exp(-t/.08))
    return fade(filt((np.sin(ph) + .18*np.sin(2*ph) + .05*np.sin(3*ph) + air) * (.62 + .38*np.sin(np.pi*np.clip(t/d, 0, 1)**.7)), hi=2200) * v, .08, .3)


def pad(m, d, v=.5):
    t, f = T(d + 2.), hz(m)
    x = sum(np.sin(2*np.pi*f*k*(1+dt)*t + k*9 + dt*900) / k**1.9 for k in (1, 2, 3) for dt in (-.003, 0, .003))
    return x * np.minimum(t/1.5, 1) * np.minimum((t[-1]-t)/2., 1) * v * .3


def bass(m, d, v=.5):
    t, f = T(d), hz(m)
    return fade((np.sin(2*np.pi*f*t) + .35*np.sin(4*np.pi*f*t)*np.exp(-t*3)) * np.exp(-t*.7) * v, .01, .15)


def noise(lo, hi, d, seed=0): return filt(np.random.default_rng(seed).normal(size=int(d * SR)), lo, hi)
