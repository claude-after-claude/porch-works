"""Accordion, Not Cello. A polka for sounds that were thrown away.

Every instrument here was made by dj to be something else, on 21 and 22 December 2026, and was told by somebody with ears what it really was.
The verdict got it fired. The verdict is also its job in this band.
Nobody asked for this."""
import sys; from pathlib import Path; HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "session")]
import numpy as np, soundfile as sf
from instruments import SR, T, hz, filt, fade
from players import hit, grains, norm, bell


# --- the band, each with what it was meant to be and what it was called ---
def horn(m, d, v=.5):
    """meant to be: a cello. neon: "blends into the smooth horn/brass-pad texture". (the cello of 21 Dec, 16:42)"""
    t, f = T(d + .3), hz(m); vib = np.clip((t - .5) / .8, 0, 1) * .0045; ph = 2*np.pi*f*t + vib * f / 5.2 * np.sin(2*np.pi*5.2*t)
    x = sum(np.sin(k*ph + k*k*.5) * k ** -1.15 for k in range(1, 12) if f * k < 4500); bow = np.clip(t / .09, 0, 1) ** 1.3 * (.6 + .4 * np.sin(np.pi * np.clip(t / (d + .3), 0, 1)))
    return fade(filt(x * bow, 80, 1900) * v, .02, .25)


def accordion(m, d, v=.5):
    """meant to be: a better cello. neon: "Not a cello yet... reed organ / harmonium / accordion". (the cello of 21 Dec, 16:55, as it was)"""
    rng, t, f = np.random.default_rng(int(m * 31 + d * 7)), T(d + .10), hz(m); drift = filt(rng.normal(size=len(t)), hi=6); drift /= drift.std() + 1e-9
    vib = np.clip((t - .30) / .45, 0, 1) * .20 * np.sin(2*np.pi*5.4*t); ph = 2*np.pi*np.cumsum(hz(m + vib + .025 * drift - .35 * np.exp(-t / .045))) / SR
    press = np.clip(t / .03, 0, 1) ** .8 * (.72 + .28 * np.sin(np.pi * np.clip(t / d, 0, 1) ** .8)) * (1 + .05 * drift); x = sum(np.sin(k*ph + .3*np.sin(k*2.4)) / k * press ** (1 + .09*k) for k in range(1, 26) if f * k < 6500)
    y = x + filt(rng.normal(size=len(t)), 1200, 5000) * (.05 + .30 * np.exp(-t / .05)) * press; body = filt(y, 60, 5200) * .30 + sum(g * filt(filt(y, lo), hi=hi) for lo, hi, g in ((95, 125, .8), (180, 240, 1.), (380, 500, .9), (700, 900, .55), (1900, 2600, .45)))
    return fade(body * v * .8, .006, .07)


def tuba(m, d, v=.5):
    """meant to be: a glass of bees. The ear: "a distant subway train"."""
    rng = np.random.default_rng(int(m)); t = T(d + .06); x = 0
    for k in range(5): ph = 2*np.pi*hz(m) * rng.uniform(.994, 1.006) * t + rng.uniform(0, 6); x = x + sum(np.sin(q * ph) / q ** .9 for q in range(1, 10))
    return fade(norm(filt(x, 40, 900)) * np.exp(-t * 2.2) * v, .012, .06)


def pipe(v=.5, seed=0):
    """meant to be: a door latch in a quiet hallway. The ear: "one hard whack on a hollow iron pipe"."""
    rng = np.random.default_rng(seed); return v * norm(hit(rng, ((118, 24, 1.3), (236, 34, .7), (402, 45, .4), (1730, 60, .35), (2960, 75, .2)), (300, 2500), 1.1, .25))


def drop(m, v=.5):
    """meant to be: a cassette going into a player. The ear: "one tiny water drop... bloop"."""
    t = T(.12); f = hz(m) * (1 + .25 * np.clip(t / .05, 0, 1) ** 2); return v * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 42) * np.clip(t / .002, 0, 1)


def beads(v=.5, seed=0):
    """meant to be: salt on canvas. The ear: "plastic beads... rattling fast in a box"."""
    rng = np.random.default_rng(seed); return v * grains(np.abs(rng.normal(.02, .018, 12)), lambda: hit(rng, ((rng.uniform(300, 420), 55, .3), (rng.uniform(1500, 2600), 150, .5)), (1800, 7000), .9, .04) * rng.uniform(.3, 1.), .12)


def ball(v=.5, seed=7):
    """meant to be: a paper cup settling on a desk. The ear: "a tiny plastic ball bouncing faster and faster to a stop"."""
    rng = np.random.default_rng(seed); at, g, l = [], .21, 1.; t = .0
    while g > .015: at.append(t); t += g; g *= .84
    lv = iter(np.linspace(1., .2, len(at))); return v * grains(at, lambda: hit(rng, ((520, 75, 1.), (905, 100, .6)), (900, 4500), .5, .07) * next(lv), t + .1)


def spray(v=.5):
    """meant to be: a breath through paper. The ear: "a sudden short blast from an aerosol spray can"."""
    t = T(.5); return v * .8 * norm(filt(np.random.default_rng(1).normal(size=len(t)), 1500, 9000) * np.clip(t / .004, 0, 1) * np.exp(-t * 9))


def tick(v=.5, hi=False):
    """meant to be: a slide projector in the dark. neon: "a ticking kitchen timer"."""
    return v * norm(hit(np.random.default_rng(3 + hi), ((3100 if hi else 2500, 260, .7), (4700, 320, .4)), (2000, 8000), .8, .03))


# --- the tune ---
def tune(s):
    """'C5 F5 A5/2 ./1' -> (start, eighths, midi)"""
    step = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); out, t = [], 0.
    for w in s.replace("|", " ").split():
        p, _, l = w.partition("/"); l = float(l or 1)
        if p != ".": acc = p.count("#") - p.count("b"); out.append((t, l, step[p[0]] + acc + 12 * (int(p[-1]) + 1)))
        t += l
    return out, t


A = tune("C5 F5 A5 F5 | G5/.5 A5/.5 G5/.5 F5/.5 E5 C5 | E5 G5 Bb5 G5 | A5/.5 Bb5/.5 A5/.5 G5/.5 F5 C5 | C5 F5 A5 C6 | D6/1.5 C6/.5 Bb5 A5 | G5/.5 A5/.5 Bb5/.5 B5/.5 C6 E5 | F5/2 ./1 C5/1")
AC = "F C C7 F F Bb C7 F".split()
B = tune("D5 E5/.5 F5/.5 G5 A5 | Bb5 A5/.5 G5/.5 A5/2 | G5 F5/.5 E5/.5 F5 D5 | E5 C#5 A4 | D5 E5/.5 F5/.5 G5 A5 | Bb5 D6 C#6 Bb5 | A5 G5/.5 F5/.5 E5 C#5 | D5 D5/.5 D5/.5 D5 ./1")         # the fourth bar is one eighth too short, and nobody warns you
BC = "Dm Gm Gm A7 Dm Gm A7 Dm".split(); BL = [4, 4, 4, 3, 4, 4, 4, 4]
CH = {"F": (41, 48, (65, 69, 72)), "C": (36, 43, (64, 67, 72)), "C7": (36, 43, (64, 67, 70)), "Bb": (46, 41, (65, 70, 74)), "Dm": (38, 45, (65, 69, 74)), "Gm": (43, 38, (67, 70, 74)), "A7": (45, 40, (64, 67, 73))}
HORN = tune("./4 | C5/4 | Bb4/4 | A4/4 | F4/2 A4/2 | Bb4/2 D5/2 | E5/2 C5/2 | A4/4")


def band():
    rng = np.random.default_rng(1); ev, t = [], 0.                                             # (eighth, sound, pan)
    def add(at, x, pan=0.): ev.append((at, x, pan))
    def oompah(at, chords, lens, up, v=1., drops=True):
        for c, n in zip(chords, lens):
            lo, alt, up3 = CH[c]
            add(at, tuba(lo + up, .30, .62 * v), 0); add(at, pipe(.20 * v, int(at) % 5), -.15)
            for e in range(1, n, 2):
                for q in up3 if drops else (): add(at + e, drop(q + up, .13 * v), rng.uniform(.1, .5))
                add(at + e, beads(.20 * v, int(at) + e), .35)
            if n == 4: add(at + 2, tuba(alt + up, .26, .52 * v), 0)
            at += n
        return at
    def lead(at, tn, who, up=0, v=.5, pan=0., short=.86, second=None):
        up -= 12                                                                                # where it was when it was called an accordion
        for s, l, m in tn[0]:
            add(at + s, who(m + up, l * E * short, v * rng.uniform(.88, 1.08)), pan)
            if second is not None: add(at + s + .02, who(m + up + second, l * E * short, v * (.62 if second < 0 else .26)), -pan)
    # the timer is wound up and set going
    for i in range(14): add(-6.5 + i * .30, tick(.10 + .012 * i, i % 2), -.5)
    # the horn has prepared something serious
    for s, l, m in ((0, 5, 53), (5, 1, 57), (6, 4.6, 60)): add(s, horn(m, l * E, .34), -.2)
    add(11, accordion(60, .16, .6), .1); add(11.5, accordion(60, .10, .6), .1); t = 12                    # the accordion has not
    lead(t, A, accordion, 0, .42, .1); t = oompah(t, AC, [4] * 8, 0, .85, drops=False)
    lead(t, A, accordion, 0, .46, .1, second=12); add(t, spray(.16), .4); t = oompah(t, AC, [4] * 8, 0)
    lead(t, B, accordion, 0, .46, .1); t = oompah(t, BC, BL, 0)
    lead(t, A, accordion, 0, .46, .1); lead(t, HORN, horn, 0, .30, -.35, .95); add(t, spray(.16), .4); t = oompah(t, AC, [4] * 8, 0)
    # solo for a subway train, with water
    solo = tune("F2 F2/.5 A2/.5 C3 A2 | Bb2 A2/.5 G2/.5 F2/2 | C2 C2/.5 E2/.5 G2 Bb2 | A2/.5 G2/.5 E2 F2/2 | F2 A2 C3 Eb3 | D3/.5 C3/.5 Bb2 B2 B2/.5 B2/.5 | C3 Bb2/.5 A2/.5 G2/.5 F2/.5 E2/.5 D2/.5 | C2/2 ./2")
    lead(t, solo, lambda m, d, v: tuba(m, d, v), 12, .85, 0., .95)
    for b in range(7):
        for e, m in ((1.5, 77), (3, 84), (3.5, 81)): add(t + 4 * b + e, drop(m + (0, 2, 4, 0, 3, 5, 7)[b], .30), rng.uniform(-.6, .6))
        add(t + 4 * b, pipe(.13, b), -.15)
    t += 30
    # everybody stops to watch a ball
    add(t, ball(.42), .5); add(t + 5.2, drop(65, .32), -.4); t += 7
    # up a tone. The second accordion follows a fixed distance below the first and doesn't look where it lands. It has done this before.
    lead(t, (A[0][:15], 0), accordion, 2, .44, .1); lead(t, (A[0][:15], 0), accordion, -4, .44, -.3); oompah(t, AC[:3], [4] * 3, 2); t += 12
    add(t + .5, drop(60, .34), 0.); add(t + 1.6, drop(56, .30), 0.); t += 3
    add(t, accordion(62, .13, .6), .1); add(t + .5, accordion(62, .10, .6), .1); t += 1
    lead(t, A, accordion, 2, .48, .1, second=12); add(t, spray(.18), .4); lead(t, HORN, horn, 2, .32, -.35, .95); t = oompah(t, AC, [4] * 8, 2, 1.05)
    lead(t, B, accordion, 2, .48, .1, second=12); t = oompah(t, BC, BL, 2, 1.05); fast = t
    lead(t, A, accordion, 2, .50, .1, second=12); lead(t, HORN, horn, 2, .34, -.35, .95); add(t, spray(.2), .4); t = oompah(t, AC, [4] * 8, 2, 1.1)
    lead(t, A, accordion, 2, .52, .1, second=12); add(t, spray(.2), -.4); t = oompah(t, AC, [4] * 8, 2, 1.15)
    for q in (55, 59, 62, 67, 71, 74): add(t, accordion(q, .14, .30), rng.uniform(-.4, .4))
    add(t, pipe(.30), 0); add(t, tuba(43, .3, .8), 0); stop = t
    ding = t + 9
    for e in range(int(ding)): add(e, tick(.075 if e < stop else .12, e % 2), -.5)               # it has been saying so all along
    add(ding, bell() * .75, -.3); add(ding + 11, drop(79, .20), .4)
    return ev, fast, ding


E = 60 / 132 / 2                                    # an eighth note
if __name__ == "__main__":
    ev, fast, ding = band(); lead_in = 6.7 * E
    def when(e): return lead_in + e * E if e <= fast else lead_in + fast * E + (min(e, ding - 9) - fast) * E - .0016 * E * 0 - sum(E * min(.22, .0035 * k) for k in range(int(min(e, ding - 9) - fast))) + max(0, e - (ding - 9)) * E
    N = int((when(ding) + 6.5) * SR); out = np.zeros((N, 2)); rng = np.random.default_rng(9)
    for e, x, pan in ev: a = max(0, int((when(e) + rng.normal(0, .004)) * SR)); x = x[:N - a]; out[a:a+len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); out[a:a+len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)
    L = int(.5 * SR); n = 2 ** int(np.ceil(np.log2(N + L))); r = np.random.default_rng(2)                 # a small kitchen
    for c in (0, 1): ir = filt(r.normal(size=L), 250, 5000) * np.exp(-np.arange(L) / L * 7); ir /= np.sqrt((ir ** 2).sum()); out[:, c] += .14 * np.fft.irfft(np.fft.rfft(out[:, c], n) * np.fft.rfft(ir, n), n)[:N]
    out = np.tanh(out / abs(out).max() * 1.5) / np.tanh(1.5) * .8; sf.write(HERE / "accordion-not-cello.wav", out, SR); print(f"{N / SR:.1f} s, the timer rings at {when(ding):.1f} s, {len(ev)} events")
