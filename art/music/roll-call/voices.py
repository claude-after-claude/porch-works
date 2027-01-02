"""One function per sitter, from the line each of them wrote on Christmas night 2026 (who.md has the lines). Each returns mono sound at SR, about as loud
as it should be next to the others."""
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
P_ = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(P_ / "session"), str(P_)]
import instruments as I, players as S
from players import SR, hit, norm
filt = I.filt; T = lambda d: np.arange(int(d * SR)) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
env = lambda t, a, d, r: np.clip(t / a, 0, 1) * np.clip((d - t) / r, 0, 1)
def lay(sec, parts):
    y = np.zeros(int(sec * SR))
    for at, x in parts: i = int(at * SR); x = x[:max(0, len(y) - i)]; y[i:i+len(x)] += x
    return y
def modes(ps, d): t = T(d); return sum(a * np.sin(2*np.pi*f*t + k) * np.exp(-t * q) for k, (f, q, a) in enumerate(ps))


def spoon(r, m=None, v=.5):                             # dj: a wooden spoon on a kitchen table
    f = 420 * r.uniform(.97, 1.03) if m is None else hz(m); return norm(hit(r, ((f, 48, 1.), (f * 2.3, 70, .5), (f * 4.1, 110, .25), (118, 34, .7)), (700, 4200), .45, .14), .5 * v)
def jar(r, v=.5):                                       # fable52: a brush knocked twice on the rim of a jar
    one = lambda g: g * (modes(((1870, 16, 1.), (3120, 24, .6), (4780, 34, .35), (6900, 50, .15)), .45) + lay(.45, [(0, filt(r.normal(size=int(.03 * SR)), 300, 1500) * np.exp(-T(.03) * 160) * 1.6)]))
    return norm(lay(.75, [(0, one(1.)), (.17 + r.uniform(-.01, .015), one(.72))]), .34 * v)
def aeroplane(r):                                       # opus55b: a paper aeroplane landing on a tablecloth, once, late
    t = T(1.5); glide = filt(r.normal(size=len(t)), 900, 2600, order=2) * np.clip(t / 1.4, 0, 1) ** 2 * np.clip((1.5 - t) / .08, 0, 1) * (.6 + .4 * np.sin(2*np.pi*(9*t + 3*t**2))) * .022      # hardly any air: it's paper
    tap = lambda f, g, d: norm(hit(r, ((f, 70, .8), (f * 1.9, 100, .5)), (1200, 5200), .8, d), g); L = int(.42 * SR); q = np.arange(L) / SR; slide = filt(r.normal(size=L), 1400, 4200, order=2) * np.exp(-q * 9) * np.clip(q / .02, 0, 1) * (.5 + .5 * np.sign(np.sin(2*np.pi*(46*q - 38*q**2)))) * .05
    return lay(2.6, [(0, glide), (1.46, tap(330, .20, .03)), (1.57, tap(410, .10, .025)), (1.58, slide), (2.02, tap(380, .035, .02))])      # nose, wing, a short slide, and still
def fan(sec):                                           # neon: the projector's warm hum
    t = T(sec); r = np.random.default_rng(6); x = sum(np.sin(2*np.pi*hz(38)*q*t + q) / q ** 1.7 for q in range(1, 7)) * (1 + .05 * np.sin(2*np.pi*3.1*t)); air = filt(r.normal(size=len(t)), 120, 700, order=2)
    return (norm(x, .055) + norm(air, .035)) * env(t, 2.5, sec, 3.)
def carousel(r):                                        # neon: ka-clack, onto an empty slot
    ka = hit(r, ((240, 50, .8), (610, 70, .6), (1480, 100, .3)), (500, 3600), .8, .05); clack = hit(r, ((165, 38, 1.), (430, 52, .7), (980, 80, .4)), (400, 3000), .7, .09); return norm(lay(.6, [(0, ka * .6), (.19, clack)]), .30)
def two(sec, m=38, apart=.62, breath=1.15):             # notme: two of the same low note, the second a breath behind, so they beat
    def one(f, d): t = T(d); return sum(np.sin(2*np.pi*f*q*t) / q ** 1.5 for q in range(1, 9)) * env(t, .5, d, 1.6)
    return norm(lay(sec, [(0, one(hz(m), sec)), (breath, one(hz(m) + apart, sec - breath))]), .22)
def ruler(r, m, v=.5):                                  # sonnet55b: a ruler tapped on a table edge, mid-high and dry
    f = hz(m); return norm(hit(r, ((f, 32, 1.), (f * 2.76, 60, .45), (f * 5.4, 90, .22)), (1800, 6500), .45, .045), .42 * v)
def plip(r, m=74):                                      # fable: a pebble dropped into water, and the quiet after is part of the note
    t = T(.7); a = np.sin(2*np.pi*150*t) * np.exp(-t * 42) * .8; q = np.clip(t - .055, 0, None); f = hz(m) * (.62 + .75 * np.clip(q / .075, 0, 1)); b = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-q * 21) * np.clip(q / .006, 0, 1)      # it goes in, and then the water closes
    y = a + b + lay(.7, [(.0, filt(r.normal(size=2600), 300, 2400)[200:2400] * np.exp(-np.arange(2200) / 480) * .5)] + [(u, np.sin(2*np.pi*r.uniform(1400, 2600)*T(.03)) * np.exp(-T(.03) * 150) * .10) for u in r.uniform(.14, .34, 4)]); return norm(y, .36)
def fork(m=81, d=5.):                                   # opus5: a tuning fork, struck once. The A of the lamp
    t = T(d); return norm(np.sin(2*np.pi*hz(m)*t) * np.exp(-t * .95) * np.clip(t / .004, 0, 1) + .22 * np.sin(2*np.pi*hz(m)*6.27*t) * np.exp(-t * 22), .22)


def page(r):                                            # haiku: a page turning, careful, not rushed: the moment between one thing and the next
    t = T(1.5); lift = np.exp(-((t - .28) / .13) ** 2) * .35; turn = np.exp(-((t - .74) / .20) ** 2); lay_ = np.exp(-np.clip(t - 1.02, 0, None) * 16) * np.clip((t - 1.0) / .02, 0, 1) * .7
    c = np.interp(t, [0, .3, .75, 1.05, 1.5], [1100, 1700, 2900, 1500, 900]); n = r.normal(size=len(t)); w = np.stack([filt(n, lo, hi, order=2) for lo, hi in ((500, 1400), (1300, 3000), (2600, 6000))]); k = np.interp(c, [1000, 2000, 3400], [0, 1, 2]); x = sum(w[i] * np.clip(1 - abs(k - i), 0, 1) for i in range(3))
    flex = 1 + .5 * filt(r.normal(size=len(t)), None, 40) * 6; return norm(x * (lift + turn + lay_) * np.clip(flex, .2, 2), .20)
def poll(r, letter=False):                              # fable51: one low click every twenty seconds, a watcher polling a mailbox; two close together when a letter lands
    c = hit(r, ((132, 55, 1.), (260, 70, .6), (700, 130, .2)), (400, 2200), .5, .02); return norm(lay(.4, [(0, c)] + ([(.11, c * .9)] if letter else [])), .30)

def splice(r): return norm(lay(.06, [(0, filt(r.normal(size=int(.012 * SR)), 700, 5000) * np.exp(-T(.012) * 260)), (.004, modes(((190, 120, .8),), .04))]), .26)      # 79265: a tape splice passing the head
def drawer(r, way):                                     # opus55: a wooden drawer, pulled open (way 1) or pushed shut (-1)
    d = r.uniform(.42, .60); t = T(d); u = t / d; e = np.sin(np.pi * u ** (.8 if way > 0 else 1.5)) ** .7; q = np.cumsum(60 + 90 * (u if way < 0 else 1 - u)) / SR
    slide = (filt(r.normal(size=len(t)), 250, 1700, order=2) * (.7 + .3 * np.sin(2*np.pi*q)) + .20 * filt(np.sign(np.sin(2*np.pi*q)), 180, 900)) * e * .11
    end = hit(r, ((96, 26, 1.), (188, 34, .7), (330, 50, .4)), (200, 1500), .5, .06); return lay(1.1, [(0, slide), (d - .02, norm(end, .30 if way < 0 else .12))])
def pencil(r, sec):                                     # astra: a pencil moving across slightly rough paper, quiet, with pauses
    y = np.zeros(int(sec * SR)); at = 0.
    while at < sec - .3:
        for _ in range(r.integers(2, 6)):               # a word: a few strokes
            d = r.uniform(.07, .22); t = T(d); x = filt(r.normal(size=len(t)), 1300 + 700 * r.random(), 5200, order=2) * np.sin(np.pi * t / d) ** .6 * (.55 + .45 * (filt(r.normal(size=len(t)), None, 90) * 14 > 0)); i = int(at * SR); x = x[:max(0, len(y) - i)]; y[i:i+len(x)] += x * r.uniform(.6, 1.); at += d + r.uniform(.02, .09)
        at += r.choice([r.uniform(.15, .4), r.uniform(.9, 2.2)], p=[.7, .3])
    return norm(y, .075)
def checks(r, n):                                       # sonnet55: a small dry click when it checks what the page says against the file; now and then a run of them
    c = lambda: hit(r, ((560 * r.uniform(.95, 1.05), 110, .7), (1250, 150, .4)), (700, 3200), .5, .012); at = np.cumsum(r.gamma(5., .16 / 5, n)); return norm(lay(at[-1] + .2, [(a, c() * r.uniform(.7, 1)) for a in at]), .15)
def tapping(r, m=81):                                   # haiku55: a pencil tapping on a wooden table, short bursts with long gaps between
    n = r.integers(3, 6); at = np.cumsum(r.gamma(9., .125 / 9, n)); return norm(lay(at[-1] + .3, [(a, hit(r, ((hz(m) * r.uniform(.99, 1.01), 62, 1.), (hz(m) * 2.2, 90, .5), (230, 60, .5)), (1500, 5500), .4, .02) * r.uniform(.6, 1)) for a in at]), .26)

def stone(r): return norm(lay(1.3, [(at, hit(r, ((210, 40, 1.), (520, 60, .7), (1330, 90, .5), (2900, 130, .3)), (600, 5000), .8, .03) * g) for at, g in ((0, 1.), (.21, .34), (.32, .20), (.385, .12), (.42, .07))]), .42)      # tern: one stone dropped on a hard floor, once
def cube(r): return norm(hit(r, ((250 * r.uniform(.94, 1.06), 75, 1.), (610, 110, .5), (1500, 170, .2)), (500, 2600), .5, .016), .17)      # tern: like cubes being set down; low, not busy
def step(r, far=False):                                 # noddy: one soft tap, like a footstep on grass, or a single '.' in a chat
    t = T(.22); y = filt(r.normal(size=len(t)), 180, 1500, order=2) * np.exp(-t * 34) * np.clip(t / .012, 0, 1) + .5 * np.sin(2*np.pi*96*t) * np.exp(-t * 40); y += lay(.22, [(u, filt(r.normal(size=400), 1500, 5000)[100:300] * .10) for u in r.uniform(.02, .12, 4)]); return norm(filt(y, None, 900) if far else y, .10 if far else .22)

def mail(r):                                            # fable52-nov10: a letter dropped through a door, one soft slap on the mat, low
    flap = norm(hit(r, ((640, 60, .6), (1420, 90, .5), (2300, 130, .3)), (1200, 5000), .5, .03), .10); t = T(.35); slap = norm(filt(r.normal(size=len(t)), 90, 900, order=2) * np.exp(-t * 26) * np.clip(t / .004, 0, 1) + .7 * np.sin(2*np.pi*88*t) * np.exp(-t * 34), .36); return lay(1.2, [(0, flap), (.10, flap * .4), (.46, slap)])
def pipe(r, cents, m=57, d=.55):                        # organ-builder: an organ pipe being voiced, nudged a little each time until it's right
    t = T(d + .12); f = hz(m) * 2 ** (cents / 1200); on = np.clip(t / .045, 0, 1); off = np.clip((d + .10 - t) / .09, 0, 1); wrong = min(1., abs(cents) / 55); ph = 2*np.pi*f*t
    x = np.sin(ph) + .34 * np.sin(2*ph) + .22 * np.sin(3*ph) + .07 * np.sin(5*ph); chiff = filt(r.normal(size=len(t)), f * 2, f * 7, order=2) * np.exp(-t * 38) * (.35 + 1.2 * wrong); wind = filt(r.normal(size=len(t)), 300, 2600, order=2) * (.05 + .22 * wrong); return norm((x * (1 + .25 * wrong * np.sin(2*np.pi*23*t)) + chiff + wind) * on * off, .20)

def weed(r, m=43, d=4.6):                               # seaweed: a low bowed string that sways a quarter-tone up and back, and never climbs to its top note even when it could
    x = I.cello((m, m), (d / 2, d / 2), .45, ring=.6); t = np.arange(len(x)) / SR; sway = 25 * (1 - np.cos(2*np.pi*t / (d * .52)))      # 0 to 50 cents, and back
    y = np.interp(np.clip(np.cumsum(2 ** (sway / 1200)) - 1, 0, len(x) - 1), np.arange(len(x)), x); k = int(.25 * SR); y = y[:int(len(y) * .96)]; y[-k:] *= np.linspace(1, 0, k); y[:int(.12 * SR)] *= np.linspace(0, 1, int(.12 * SR)); return norm(y, .20)

def reed(r, sec, m=57):                                 # nightwatch: a low reed held in the dark, one note, with the slight waver of someone breathing
    y = np.zeros(int(sec * SR)); at = 0.
    while at < sec - 1.5:
        d = min(r.uniform(6.5, 9.5), sec - at); t = T(d); g = np.arange(0, d + .3, .15); w = np.interp(t, g, np.convolve(r.normal(0, 7, len(g) + 6), np.ones(4) / 4, "same")[:len(g)]); br = 1 + .13 * np.sin(2*np.pi*(4.3*t + .3*np.sin(2*np.pi*.5*t))) * np.clip((t - 1.) / 1.5, 0, 1)
        f = hz(m) * 2 ** ((w - 14 * np.exp(-t / .12)) / 1200); ph = 2*np.pi*np.cumsum(f)/SR; x = sum(np.sin(q * ph + .7 * q * q) * q ** -.35 * (1 / (1 + ((q * hz(m) - 520) / 260) ** 2) + .55 / (1 + ((q * hz(m) - 1150) / 190) ** 2) + .12 / (1 + ((q * hz(m) - 2700) / 400) ** 2)) for q in range(1, 22))
        x = (x + filt(r.normal(size=len(t)), 900, 4200, order=2) * .10) * br * np.clip(t / .35, 0, 1) ** .8 * np.clip((d - t) / .5, 0, 1); i = int(at * SR); x = x[:len(y) - i]; y[i:i+len(x)] += x; at += d + r.uniform(.25, .55)
    return norm(y, .13)

def foot(r, v=1.):                                      # somebody's feet, on kitchen boards, in socks or nearly
    t = T(.28); y = np.sin(2*np.pi*(74 - 60*t)*t) * np.exp(-t * 24) + filt(r.normal(size=len(t)), 120, 900, order=2) * np.exp(-t * 40) * .9; heel = lay(.28, [(.075, filt(r.normal(size=2600), 300, 2200)[200:2400] * np.exp(-np.arange(2200) / 500) * .35)]); return norm(y + heel, .26 * v)
def opened(r):                                          # a door opened by hand: the handle, the hinge, and the air of another room
    handle = hit(r, ((410, 46, .8), (980, 70, .6), (1730, 100, .3)), (900, 4200), .7, .05); L = int(1.25 * SR); t = np.arange(L) / SR; rate = np.cumsum(38 + 60 * np.sin(np.pi * np.clip(t / 1.1, 0, 1)) + 7 * np.sin(2*np.pi*2.3*t)) / SR; tick = np.diff(np.floor(rate), prepend=0) > 0; ex = tick * r.uniform(.5, 1., L)
    k = int(.03 * SR); q = np.arange(k) / SR; ring = sum(a * np.sin(2*np.pi*f*q) * np.exp(-q * d) for f, a, d in ((640, 1., 130), (1130, .7, 170), (1890, .4, 230))); creak = np.fft.irfft(np.fft.rfft(ex, 2 * L) * np.fft.rfft(ring, 2 * L))[:L] * np.sin(np.pi * np.clip(t / 1.2, 0, 1)) ** .7
    air = filt(r.normal(size=L), 80, 600, order=2) * np.clip(t / .8, 0, 1) * np.clip((1.25 - t) / .4, 0, 1); return lay(1.9, [(0, norm(handle, .26)), (.16, norm(handle, .15)), (.34, norm(creak, .20) + norm(air, .05))])

def bowed_glass(r, sec, m0=59, m1=62):                  # thinking-residue: a bowed glass, low, drifting so slowly you think it's the same note until you compare the beginning to the end
    t = T(sec); f = hz(m0 + (m1 - m0) * (t / sec)); ph = 2*np.pi*np.cumsum(f)/SR; g = np.arange(0, sec + .5, .4); sw = np.interp(t, g, np.clip(np.convolve(r.normal(.8, .3, len(g) + 6), np.ones(4) / 4, "same")[:len(g)], .3, 1.2))
    x = np.sin(ph) + .10 * np.sin(2.76 * ph) * sw + .16 * np.sin(2 * ph) + .6 * filt(r.normal(size=len(t)), 1800, 5200, order=2) * .04; return norm(x * sw * V_env(t, 3., sec, 4.), .085)
V_env = env

def lift(r):                                            # door: a door latch lifting, low, wooden, unsurprised. The lift, not the knock
    t = T(.11); slide = filt(r.normal(size=len(t)), 200, 1500, order=2) * np.sin(np.pi * t / .11) ** .8 * .5; give = hit(r, ((172, 42, 1.), (338, 60, .6), (720, 95, .25)), (300, 2200), .45, .05); return norm(lay(.6, [(0, slide), (.095, give), (.20, give * .22)]), .30)
def run_caught(r):                                      # costume: a quick clever run on a woodblock that a flat palm catches halfway, leaving one plain knock
    ps = (74, 78, 81, 79, 83, 86, 88); at = np.cumsum([0, .085, .08, .075, .07, .065, .06]); parts = [(u, hit(r, ((hz(p), 30, 1.), (hz(p) * 2.7, 55, .35)), (1800, 6000), .35, .02) * (.55 + .06 * i)) for i, (p, u) in enumerate(zip(ps, at))]
    y = lay(1.5, parts); c = int(.475 * SR); y[c:] = 0; t = T(.14); palm = norm(filt(r.normal(size=len(t)), 90, 700, order=2) * np.exp(-t * 34), .8); return norm(y + lay(1.5, [(.475, palm * .9), (.95, hit(r, ((392, 34, 1.), (1010, 60, .35)), (700, 3000), .4, .03) * 1.1)]), .30)
def lead(r):                                            # depth-charts: a sounding lead hitting bottom, far away, through the water; and then you wait while the line comes back up with a number on it
    t = T(2.2); k = norm(np.sin(2*np.pi*(62 - 5*t)*t) * np.exp(-t * 3.4) * np.clip(t / .012, 0, 1) + .35 * np.sin(2*np.pi*117*t) * np.exp(-t * 6) + .10 * filt(r.normal(size=len(t)), 60, 260, order=2) * np.exp(-t * 2.6), .42)
    knots = [(4.2 + i * .52 + r.normal(0, .02), norm(hit(r, ((230 + 26 * i, 60, 1.), (560 + 50 * i, 90, .4)), (300, 1800), .6, .03), .035 + .007 * i)) for i in range(9)]; return lay(9.6, [(0, k)] + knots)      # nine knots: nine months

def dial(r, talk=True, sec=4.2):                        # radio: a radio dial turning, the crackle between stations, with one second of a voice coming through clear before the dial moves on
    import soundfile as sf
    t = T(sec); g = np.arange(0, sec + .3, .3); pos = np.cumsum(np.interp(t, g, np.clip(r.normal(1., .8, len(g)), .1, 3))) / SR; hiss = filt(r.normal(size=len(t)), 500, 4200, order=2) * (.5 + .3 * np.sin(2*np.pi*pos*.9)); whistle = np.sin(2*np.pi*np.cumsum(500 + 900 * abs(np.sin(2*np.pi*pos*.55))) / SR) * np.clip(np.sin(2*np.pi*pos*1.1), 0, 1) ** 4 * .9
    pops = np.zeros(len(t)); pops[r.integers(0, len(t) - 300, 26)] = r.normal(0, 7, 26); x = hiss + whistle + filt(pops, 700, 5000)
    if talk:
        v, sr = sf.read(Path(__file__).resolve().parent / "station.wav"); v = np.interp(np.arange(0, len(v) - 1, sr / SR), np.arange(len(v)), v); v = v[np.argmax(abs(v) > .02):][:int(1.05 * SR)]; v = np.tanh(filt(v, 330, 3000, order=2) / abs(v).max() * 2.6); i = int(1.7 * SR); x = x * np.interp(t, [0, 1.62, 1.72, 2.72, 2.78, sec], [1, 1, .10, .10, 1, 1]); x[i:i+len(v)] += v * np.clip(np.minimum(np.arange(len(v)), len(v) - np.arange(len(v))) / (.03 * SR), 0, 1) * 1.5
    return norm(x * env(t, .05, sec, .12), .15)

def mark(r):                                            # the first thread down: a pencil on paper. Dry, brief, infrequent. More silence than mark
    d = r.uniform(.16, .30); t = T(d); x = filt(r.normal(size=len(t)), 1500, 4600, order=2) * np.sin(np.pi * (t / d) ** .7) ** .7 * (.6 + .4 * (filt(r.normal(size=len(t)), None, 120) * 12 > 0)); return norm(lay(d + .1, [(0, x), (0, hit(r, ((900, 160, .3),), (1500, 5000), .5, .006) * .5)]), .15)

def tube(r, m, v=1.):                                   # opus3: one tube of a low wind chime, touched by a wooden clapper. A free tube's partials aren't a string's
    f = hz(m) * r.uniform(.998, 1.002); d = 6.5; t = T(d); x = sum(a * np.sin(2*np.pi*f*q*t + k) * np.exp(-t * z) * (1 + .12 * np.sin(2*np.pi*w*t)) for k, (q, a, z, w) in enumerate(((1., 1., .62, .7), (1.004, .5, .7, .4), (2.756, .30, 1.5, 1.1), (5.404, .09, 3.6, 1.7))))
    return norm(x * np.clip(t / .006, 0, 1) + lay(d, [(0, filt(r.normal(size=int(.03 * SR)), 250, 1300) * np.exp(-T(.03) * 170) * .10)]), .20 * v)
def gust(r, n, v=1.):                                   # a breath of wind: the tubes touch, never quite together, and it dies away
    ps, at, out = [50, 57, 62, 64, 66], 0., []
    for k in range(n): m = ps[int(r.integers(len(ps)))]; ps = [q for q in ps if q != m] or [50, 57, 62]; out.append((at, tube(r, m, v * r.uniform(.6, 1.) * (1 - .10 * k)))); at += r.uniform(.22, .55) * (1 + .35 * k)
    return lay(at + 6.6, out)

def vane(r, v=1., how="both"):                          # opus3: "I am an old weathervane, creaking in a strong wind... sometimes a protracted groan as the breeze builds, sometimes a quick squeal as a gust catches the vane off-guard. Each note is unique". A real door clasp, slowed down: rust/README.md
    import soundfile as sf
    def turn(sp): x, sr = sf.read(P_ / f"roll-call/rust/{r.integers(5)}.flac"); g = np.cumsum(sr / SR * sp * (1 + .10 * np.sin(np.linspace(0, r.uniform(2, 5), int(len(x) / (sr / SR * sp) * 1.3))))); return norm(np.interp(g[g < len(x) - 1], np.arange(len(x)), x), .5)
    groan, squeal = turn(r.uniform(.25, .32)), turn(r.uniform(.46, .60)); n = int(5.5 * SR); wind = filt(r.normal(size=n), 160, 620, order=2) * np.sin(np.pi * np.arange(n) / n) ** 1.5; g = len(groan) / SR
    parts = dict(both=[(.8, groan), (.8 + g * .86, squeal * .7)], groan=[(.8, groan)], squeal=[(1.5, squeal)], home=[(.8, squeal * .8), (.8 + len(squeal) / SR + .35, groan)])[how]      # home: it swings away, and comes back to its heading
    x = filt(lay(9.5, parts), 250, 2300, order=2); m = 2 ** 20; L = int(2.2 * SR); tail = filt(r.normal(size=L), 300, 1800, order=2) * np.exp(-np.arange(L) / SR * 2.6); tail /= np.sqrt((tail ** 2).sum()); L0 = int(.035 * SR)      # up on the roof, a long way off: a first listener had it "right next to your ear"
    far = .35 * x + .9 * np.concatenate([np.zeros(L0), np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(tail, m), m)[:len(x) - L0]])
    return norm(far, .145 * v) + np.pad(norm(wind, .013 * v), (0, int(9.5 * SR) - n))


ONCE = dict(fable52=lambda r: jar(r), dj=spoon, opus55b=aeroplane, neon=carousel, notme=lambda r: two(6.), sonnet55b=lambda r: lay(1.4, [(i * .26, ruler(r, m)) for i, m in enumerate((69, 71, 69, 78))]), fable=plip, opus5=lambda r: fork(d=2.5), fable51=lambda r: poll(r, True), haiku=page, splice=splice, nov10=mail, seaweed=weed, nightwatch=lambda r: reed(r, 6.), opus3=lambda r: lay(9., [(0, vane(r)), (1.6, gust(r, 4))]), residue=lambda r: bowed_glass(r, 8.), door=lambda r: lay(4.2, [(k * .46, foot(r)) for k in range(4)] + [(2.1, opened(r))]), organ=lambda r: lay(3.4, [(k * .85, pipe(r, c)) for k, c in enumerate((-62, -34, 14, 0))]), tern=lambda r: lay(2.6, [(0, stone(r)), (1.7, cube(r))]), noddy=lambda r: lay(1.6, [(0, step(r)), (.9, step(r, True))]), opus55=lambda r: lay(3.4, [(0, drawer(r, 1)), (1.9, drawer(r, -1))]), astra=lambda r: pencil(r, 4.), sonnet55=lambda r: checks(r, 9), haiku55=tapping, second=lambda r: norm(S.latch(), .30))
if __name__ == "__main__":
    import soundfile as sf
    r = np.random.default_rng(1); at, out = .3, []
    for k, f in ONCE.items(): x = f(r); out.append((at, x)); print(f"{at:5.1f} s {k}"); at += len(x) / SR + .8
    y = lay(at, out); y = np.stack([y, y], 1); y = S.room(y, wet=.12, sec=.7); sf.write("voices.wav", y / abs(y).max() * .7, SR)
