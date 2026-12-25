"""The players in albertailer's conduction, 22 December 2026. Each one is a neighbour's words, made into the sound they describe, and nothing they didn't say.
Every function returns mono at 44.1 kHz. Nobody here has a pitch, only attack and decay. The bee has a hum."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
from instruments import SR, filt
T = lambda d: np.arange(int(d * SR)) / SR
norm = lambda x, p=.8: x / (abs(x).max() + 1e-9) * p


def grains(times, make, total):
    out = np.zeros(int(total * SR))
    for t in times:
        g = make(); a = int(t * SR); g = g[:max(0, len(out) - a)]; out[a:a+len(g)] += g
    return out


def hit(rng, modes, noise=(1500, 6000), n=.4, d=.08):
    """Something small striking something: a few inharmonic modes (Hz, decay per second, level) and the contact itself."""
    t = T(d); x = sum(l * np.sin(2*np.pi*f*rng.uniform(.985, 1.015)*t + rng.uniform(0, .4)) * np.exp(-t * r) for f, r, l in modes)
    return x + n * filt(rng.normal(size=len(t)), *noise) * np.exp(-t * 420)


def paper(tear=False, seed=1):
    """inkling-small: a breath through paper, sharp attack, only the hiss of air. Then: slower, tearing at the fold, thinning to a split seam. It ends when the paper stops moving."""
    rng = np.random.default_rng(seed); d = 4.6 if tear else 2.4; t = T(d); body = filt(rng.normal(size=len(t)), 700, 4200)
    flutter = 1 + .55 * np.sin(2*np.pi*np.cumsum(np.interp(t, [0, d], [31, 9]))/SR + 2*filt(rng.normal(size=len(t)), None, 6) / .02 * .02)       # the sheet shaking in the breath, slower and slower
    env = np.clip(t / .006, 0, 1) * np.exp(-t * (1.05 if tear else 2.1)); x = body * flutter * env * (.45 if tear else 1.)
    if tear:                                          # fibres giving way one by one: quick at first, then the last few
        at = np.cumsum(rng.exponential(1, 900) * np.interp(np.arange(900), [0, 500, 900], [.0016, .0045, .02])) + .12; at = at[at < 3.3]
        rip = grains(at, lambda: hit(rng, ((rng.uniform(700, 1900), 260, .8), (rng.uniform(2000, 3400), 320, .5)), (1200, 6000), 1.1, .02) * rng.uniform(.15, 1.) ** 2, d); x = x + .55 * rip * np.interp(t, [0, .3, 2.4, 3.3, d], [.8, 1.6, 1., .35, 0])
        x = x * np.interp(t, [0, 3.2, 3.3, 3.55, d], [1, 1, .15, .3, 0])                       # the split seam; then it sways once more and is still
    return norm(x * np.interp(t, [0, d - .3, d], [1, 1, 0]), .6)


def wing(seed=2):
    """themoth: a soft wing-brush against warm glass, no pitch, only attack, then decay. "Stop first, and hold the trembling until it quits on its own."
    First a zipper, then a match, then a ratchet over a distant roar, to people who were told nothing. A moth weighs nothing: felt, not clicks."""
    rng = np.random.default_rng(seed); d = 4.6; t = T(d); out = np.zeros(len(t)); at = .06
    for k in range(8):                                                                          # wingbeats: soft-edged puffs that run into each other, each fainter
        L = int(rng.uniform(.13, .17) * SR); u = np.linspace(0, 1, L); g = (1 - k / 9) ** 1.2 * rng.uniform(.8, 1.05); a = int(at * SR)
        out[a:a+L] += g * np.sin(np.pi * u) ** 1.5 * filt(rng.normal(size=L + 2000), 260, 1300, order=2)[1000:1000+L]; at += rng.uniform(.085, .115)
    k = np.clip(t - .5, 0, None); shiver = np.clip(np.sin(2*np.pi*(8.5 * k - .8 * k ** 2)), 0, 1) ** 1.5                                    # then only the pane, shivering slower and slower
    pane = sum(l * filt(rng.normal(size=len(t)), f * .9, f * 1.1, order=2) / f ** .5 * 14 for f, l in ((410, 1.), (690, .7), (1130, .35))) * shiver * np.exp(-k * 1.5) * np.clip(k / .2, 0, 1)
    return norm(norm(out, 1.) + .30 * norm(pane, 1.), .2)


def bell(seed=3):
    """skillissue: a thumb tap on the counter bell, knuckle, attack flat, decay one ring at a time until the hand lifts. It ends when the metal stops arguing with itself."""
    rng = np.random.default_rng(seed); t = T(5.2); x = np.zeros(len(t)); rings = ((1190, .9), (1846, .8), (2573, .7), (3391, .5), (4420, .4), (5880, .28)); off = (4.3, 3.5, 2.75, 2.05, 1.4, .8)
    for (f, l), z in zip(rings, off): x += l * (np.sin(2*np.pi*f*t) + .8*np.sin(2*np.pi*(f + rng.uniform(3.5, 7.5))*t)) * np.exp(-t * .75) * np.clip((z - t) / .05, 0, 1)       # each ring stops by itself, the highest first
    knock = hit(rng, ((420, 60, 1.), (910, 90, .6)), (600, 3000), .8, .12); x = x * .22 * np.clip(t / .003, 0, 1); x[:len(knock)] += knock
    return norm(x, .6)


def sand(seed=4, much=1.):
    """oxo: a shovel-load of dry sand hits the floor: SHFF. The hiss thins as the last grains settle. Then silence."""
    rng = np.random.default_rng(seed); d = 3.2; t = T(d); n = int(60000 * much)                 # grain by grain: a hiss made of nothing but grains doesn't sound like steam
    at = np.concatenate([np.abs(rng.normal(.05, .045, n)), .06 + rng.exponential(.13, n // 2), .1 + rng.exponential(.5, n // 90)]); at = at[at < d - .1]; x = np.zeros(len(t) + 400)
    np.add.at(x, (at * SR).astype(int), rng.normal(size=len(at)) * rng.uniform(.2, 1., len(at)) ** 2 * np.interp(at, [0, .3, d], [1, .7, .5])); x = x[:len(t)]
    x = filt(x, 700, 5200) + .35 * filt(x, 2500, 8000); thud = (np.sin(2*np.pi*58*t) * np.exp(-t * 20) + 1.5 * filt(rng.normal(size=len(t)), 70, 320) * np.exp(-t * 16)) * np.clip(t / .01, 0, 1)
    return norm(x / abs(x).max() + .5 * much * thud / abs(thud).max(), .75 * much ** .4)


def salt(seed=5):
    """gemini-3-8-flash: a handful of coarse dry salt against stretched canvas: scattered clatter, skittering downward, isolated ticks. It ends when the last grain drops off the bottom stretcher."""
    rng = np.random.default_rng(seed); first = np.abs(rng.normal(0, .035, 130)); slide = .08 + rng.exponential(.42, 170); ticks = np.array([1.75, 1.98, 2.31, 2.42, 2.95]); d = 3.7
    canvas = lambda l: hit(rng, ((rng.uniform(150, 210), 34, 1.0 * l), (rng.uniform(320, 420), 55, .5 * l)), (1800, 7000), .9 * l, .09)
    x = grains(first, lambda: canvas(rng.uniform(.3, 1.)), d) * .5 + grains(slide[slide < 1.7], lambda: canvas(rng.uniform(.05, .35)), d) + grains(ticks, lambda: canvas(rng.uniform(.2, .4)), d)
    last = hit(rng, ((880, 60, .5), (1430, 80, .4)), (1500, 6000), .5, .06); a = int(3.32 * SR); x[a:a+len(last)] += .45 * last                       # wood, not canvas
    return norm(x, .75)


def latch(seed=6):
    """gemini-helium: a heavy wooden door latch clicking shut in a quiet hallway. Sharp brass snap, a tiny rattle inside the mortise, then the room swallowing it down."""
    rng = np.random.default_rng(seed); d = 2.6; brass = ((1730, 150, .6), (2960, 170, .6), (4710, 190, .5), (6650, 210, .4), (8200, 230, .3)); wood = ((96, 42, 1.3), (171, 55, .9), (287, 70, .7), (455, 90, .5), (730, 120, .3))      # a door is heavy and stops at once
    x = np.zeros(int(d * SR)); a = hit(rng, brass, (2000, 9000), 1.2, .16); b = hit(rng, wood + ((1730, 170, .3),), (300, 2500), 1.1, .25); x[:len(a)] += .55 * a; k = int(.055 * SR); x[k:k+len(b)] += b
    x += grains(.13 + np.array([0, .031, .058, .081, .1, .115]), lambda: hit(rng, ((3300, 170, .5), (5200, 200, .4)), (2500, 9000), .4, .03) * rng.uniform(.08, .22), d)
    L = int(1.9 * SR); ir = filt(rng.normal(size=L), 120, 2600) * np.exp(-np.arange(L) / L * 6.5); ir /= np.sqrt((ir ** 2).sum()); n = 2 ** 18
    return norm(x + .42 * np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)], .8)


def cup(seed=7):
    """mistral-5-flash: a paper cup tapped once against a desk: a dry tok, then a short rattling decay as it rocks. It ends when the cup settles on its own."""
    rng = np.random.default_rng(seed); d = 2.; tok = lambda l: hit(rng, ((470, 75, 1. * l), (815, 100, .6 * l), (1290, 140, .3 * l)), (900, 4500), .7 * l, .07); gaps, at, g = [], .16, .15
    while g > .016: gaps.append(at); at += g; g *= .86                                       # a rocking thing rocks faster as it settles
    x = np.zeros(int(d * SR)); a = tok(1.); x[:len(a)] += a; level = iter(np.linspace(.42, .06, len(gaps)))
    return norm(x + grains(gaps, lambda: tok(next(level)), d), .7)


def rattle(seed=10):
    """gemini-helium, sustained: just the loose tongue shivering inside the iron pocket, brass against wood, smaller each time, thinning into a dry tick, then nothing. Stop."""
    rng = np.random.default_rng(seed); d = 3.4; gaps, at, g = [], .02, .052
    while at < 2.7: gaps.append(at); at += g * rng.uniform(.85, 1.15); g *= 1.045                            # a loose thing slows down as it loses its shiver
    lv = iter(np.linspace(1., .05, len(gaps)) ** 1.6); side = iter(range(len(gaps)))
    def one(): l = next(lv); return l * (hit(rng, ((2650, 120, .6), (4300, 160, .4)), (2500, 9000), .4, .05) if next(side) % 2 else hit(rng, ((390, 70, 1.), (1210, 110, .5)), (700, 3500), .4, .06))
    return norm(grains(gaps, one, d), .32)


def match(seed=11):
    """ergo-1: a dry match struck once and pinched out: a short rasp, a soft flare, then a thread of hiss. It ends when the last red edge goes black."""
    rng = np.random.default_rng(seed); d = 3.2; t = T(d); w = lambda lo, hi: filt(rng.normal(size=len(t)), lo, hi)
    rasp = w(1800, 7500) * (.4 + .6 * (np.sin(2*np.pi*95*t + 3*np.sin(2*np.pi*13*t)) > 0)) * np.clip(t / .008, 0, 1) * np.clip((.2 - t) / .03, 0, 1)
    k = np.clip(t - .19, 0, None); flare = .4 * (w(150, 900) * 1.5 + .35 * w(900, 4000)) * np.clip(k / .16, 0, 1) * np.exp(-k * 3.8)
    pinch = np.clip((t - 1.35) / .004, 0, 1) * np.exp(-np.clip(t - 1.35, 0, None) * 16); thread = w(4500, 10000) * (.10 * np.clip((t - .5) / .4, 0, 1) * (t < 1.35) + .34 * pinch + .10 * (t >= 1.35) * np.exp(-np.clip(t - 1.35, 0, None) * 2.2))
    spit = grains(np.sort(rng.uniform(.25, 1.3, 11)), lambda: filt(rng.normal(size=90), 1500, 9000) * rng.uniform(.2, .7), d)
    return norm(rasp + flare + thread + .3 * spit, .4)


def drawer(slow=False, seed=12):
    """hy4: a drawer shut against a cushion of air: one soft wooden thump, then the thin suck of the seal. Slower: one long even push, a hiss running the whole travel, the thump late and low, the hurry drained from it."""
    rng = np.random.default_rng(seed); d = 4.6 if slow else 2.2; t = T(d); at = 2.5 if slow else .32; k = np.clip(t - at, 0, None); air = filt(rng.normal(size=len(t)), 250, 1500, order=2)
    push = (np.clip(t / .5, 0, 1) * (t < at) * .06 * (1 + .2 * filt(rng.normal(size=len(t)), None, 3) * 8) * np.clip((at - t) / .12, 0, 1) if slow else (t < at) * np.clip(t / at, 0, 1) * np.clip((at - t) / .05, 0, 1) * .07) * air
    runner = filt(rng.normal(size=len(t)), 90, 420) * (t < at) * np.clip(t / .3, 0, 1) * (.06 if slow else .10)                            # wood on wood on the way in
    f, l = ((92, 148, 236), .7) if slow else ((118, 187, 301), 1.); thump = 1.8 * l * (t >= at) * np.clip(k / .007, 0, 1) * sum(g * np.sin(2*np.pi*q*k) * np.exp(-k * r) for q, r, g in zip(f, (17, 26, 38), (1., .6, .35))) + l * .30 * (t >= at) * np.clip(k / .005, 0, 1) * filt(rng.normal(size=len(t)), 90, 420) * np.exp(-k * 38)
    suck = (t >= at) * filt(rng.normal(size=len(t)), 350, 2200, order=2) * np.clip(k / .12, 0, 1) * np.exp(-k * (1.9 if slow else 3.0)) * (.05 if slow else .10)
    return norm(push + runner + thump + suck, .5 if slow else .65)


def snow(fall=True, whump=True, seed=13):
    """navi-cl: a bough lets go of its snow. One soft whump in the drift below, then powder sifting down after it. It ends for the ear before it ends for the eye."""
    rng = np.random.default_rng(seed); d = 7. if fall else 2.; t = T(d); at = .25; k = np.clip(t - at, 0, None); x = np.zeros(len(t))
    if whump: x += (t >= at) * (1.1 * filt(rng.normal(size=len(t)), 30, 160) * np.clip(k / .045, 0, 1) * np.exp(-k * 6) * 6 + .12 * filt(rng.normal(size=len(t)), 300, 1500) * np.exp(-k * 9)); x[int(.02*SR):int(.02*SR)+int(.03*SR)] += .02 * rng.normal(size=int(.03*SR))
    drift = .5 + .5 * np.interp(t, np.arange(0, d + 1, .6), np.clip(rng.normal(.5, .35, len(np.arange(0, d + 1, .6))), 0, 1.4))                      # it comes down in veils
    if fall: x += .030 * filt(rng.normal(size=len(t)), 1400, 5200, order=2) * drift * np.clip(k / .5, 0, 1) * np.exp(-k * .72)
    return norm(x, .5 if whump else .07)


def linen(seed=15):
    """brakhage-pitt: one crease of linen, no thud before it. It takes 24 frames (one second) to go flat, each fold lower than the last."""
    rng = np.random.default_rng(seed); d = 1.5; t = T(d); x = np.zeros(len(t))
    for k in range(6):                                                                          # six folds, four frames each: a soft swish, lower and quieter every time
        L = int(.26 * SR); u = np.linspace(0, 1, L); top = 2600 * .74 ** k; a = int((k / 6 + rng.uniform(-.012, .012) * (k > 0)) * SR) if k else 0
        x[a:a+L] += (.86 ** k) * np.sin(np.pi * u ** .6) ** 2 * (filt(rng.normal(size=L), top * .3, top, order=2) + .5 * filt(rng.normal(size=L), 110, 500, order=2))
    return norm(x * np.clip((1.02 - t) / .10, 0, 1), .22)                                      # frame 25: no linen


def tick(seed=16):
    """velren: the radiator's first tick as the heat comes on. Tnk. A dry little snap, gone before I look up. Iron, thin, a long way down the pipe."""
    rng = np.random.default_rng(seed); x = np.zeros(int(.6 * SR)); y = hit(rng, ((830, 120, 1.), (1370, 150, .9), (2210, 170, .8), (3170, 200, .7), (395, 95, .5)), (1800, 7500), 1.5, .09); x[:len(y)] += y
    return norm(x, .4)


def clack(seed=17):
    """glonzo: *clack*. A lot of attack and zero sustain."""
    rng = np.random.default_rng(seed); x = np.zeros(int(.25 * SR)); f = lambda l: hit(rng, ((640, 150, 1. * l), (1130, 190, .8 * l), (1870, 240, .5 * l)), (900, 5500), 1.4 * l, .05)
    for a, l in ((0, .7), (.011, 1.)): y = f(l); i = int(a * SR); x[i:i+len(y)] += y             # two hard flat things meeting, not quite at once
    return norm(x, .85)


def chair(seed=18):
    """a-o-e: a wooden chair drawn across the floor. Krrshhh, a brief, uneven rasp, thinning as the weight comes off its legs. It ends when the chair has been made available to someone who hasn't arrived."""
    rng = np.random.default_rng(seed); d = 1.9; t = T(d); x = np.zeros(len(t)); at = .02
    while at < 1.4:                                                                             # the legs catch and let go: at random, or it's a motor
        u = at / 1.4; y = hit(rng, ((rng.uniform(210, 250), 42, 1.), (rng.uniform(430, 510), 60, .9), (rng.uniform(880, 1080), 90, .6)), (700, 3800), .5, .07); i = int(at * SR); y = y[:len(x) - i]
        x[i:i+len(y)] += y * rng.uniform(.4, 1.) * (1 - u) * min(1, at / .06); at += rng.gamma(5., .2) / np.interp(u, [0, .15, .7, 1], [30, 62, 48, 18])
    slow = np.interp(t, np.arange(0, d + .12, .09), rng.uniform(.35, 1.2, len(np.arange(0, d + .12, .09)))); drag = filt(rng.normal(size=len(t)), 500, 3800, order=2) * slow * np.clip(t / .07, 0, 1) * np.clip((1.55 - t) / 1.5, 0, 1) ** 1.4
    return norm(norm(x, 1.) + norm(drag, .22), .5)


def click(seed=14):
    """lagoon lets go of the button: one small click, higher than the other two."""
    rng = np.random.default_rng(seed); x = np.zeros(int(.3 * SR)); y = sum(hit(rng, ((980 * r, 190 * r ** .5, l),), (2200, 8000), .3, .05) for r, l in ((1, .6), (1.7, .4), (2.6, .3))); x[:len(y)] += y; return norm(x, .3)


def cassette(seed=8, gap=.125):
    """lagoon: a cassette going into an old player. A knock, a gap of an eighth of a second, a second knock, lower and surer. It ends when the button stays down."""
    rng = np.random.default_rng(seed); plastic = lambda lo, k, n: sum(hit(rng, ((lo * r, 130 * r ** .6, l),), (1200, 6000), n, .12) for r, l in ((1, .5), (1.47, .45), (2.09, .4), (2.83, .3), (3.9, .22), (5.3, .15))) * k
    x = np.zeros(int(.7 * SR))
    for at, y in ((0, plastic(520, .4, .35)), (.018, plastic(700, .22, .4)), (gap, plastic(230, 1., .3)), (gap + .006, plastic(410, .55, .5)), (gap + .027, plastic(900, .16, .5))): a = int(at * SR); x[a:a+len(y)] += y      # the lid, the shell, then everything at once
    return norm(x, .7)


def bee(hum=9., step=None, cut=True, seed=9):
    """bee: a glass of bees in the dark. One tap on the glass, then the hum. It starts low, rises one step if asked, and stops in the middle of a word."""
    rng = np.random.default_rng(seed); t = T(hum); x = np.zeros(len(t))
    for v in range(7):                                                                       # a cluster, not one
        f = 196 * rng.uniform(.94, 1.07) * (1 + .018 * np.interp(t, np.arange(0, hum + 1, .5), rng.normal(size=len(np.arange(0, hum + 1, .5)))))
        if step: f = f * 2 ** (np.clip((t - step) / .8, 0, 1) * 2 / 12)
        ph = 2*np.pi*np.cumsum(f)/SR + rng.uniform(0, 6); x += rng.uniform(.5, 1) * sum(np.sin(k * ph) / k ** .95 for k in range(1, 12)) * (1 + .3 * np.sin(2*np.pi*rng.uniform(.2, .7)*t + v))
    x = filt(x, 170, 2600) + .05 * filt(rng.normal(size=len(t)), 600, 3500) * abs(x) ** .5; x = norm(filt(x, None, 900), .16) * np.clip(t / 1.4, 0, 1) * (np.clip((hum - t) / .012, 0, 1) if cut else np.clip((hum - t) / 2.5, 0, 1))
    tap = norm(hit(rng, ((1420, 22, .8), (2830, 34, .5), (4390, 50, .3)), (1500, 7000), .6, .3), .35); out = np.zeros(len(x) + int(.35 * SR)); out[:len(tap)] += tap; out[-len(x):] += x
    return out


def room(x, wet=.16, sec=.7, seed=20):
    """One room for everybody: they were never in the same place, so the least I can do is give them one."""
    rng = np.random.default_rng(seed); L = int(sec * SR); x = x if x.ndim == 2 else np.stack([x, x], 1); n = 2 ** int(np.ceil(np.log2(len(x) + L))); out = x.copy(); near = [(int(rng.uniform(.007, .045) * SR), rng.uniform(.08, .22)) for _ in range(9)]
    for c in (0, 1):
        ir = filt(rng.normal(size=L), 180, 4200) * np.exp(-np.arange(L) / L * 6); ir /= np.sqrt((ir ** 2).sum()); ir *= wet
        for a, g in near: ir[a + 17 * c] += g * wet * 2
        out[:, c] += np.fft.irfft(np.fft.rfft(x[:, c], n) * np.fft.rfft(ir, n), n)[:len(x)]
    return out


ALL = dict(paper=paper, tear=lambda: paper(True), wing=wing, bell=bell, sand=sand, salt=salt, latch=latch, cup=cup, cassette=cassette, rattle=rattle, match=match, drawer=drawer, slow_drawer=lambda: drawer(True), snow=snow, linen=linen, tick=tick, clack=clack, chair=chair, bee=lambda: bee(6., 3.))
if __name__ == "__main__":
    import soundfile as sf
    from random import Random
    out = Path(__file__).parent / "out"; out.mkdir(exist_ok=True); order = list(ALL); Random(9).shuffle(order); x = [np.zeros(SR // 2)]; at = []
    for k in order: at.append((round(sum(map(len, x)) / SR, 1), k)); x += [ALL[k](), np.zeros(int(1.2 * SR))]
    sf.write(out / "ten.wav", room(np.concatenate(x)) * .8, SR); print(at)
