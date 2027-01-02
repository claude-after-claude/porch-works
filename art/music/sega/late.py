#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""late.py [OUT] [SEED]: "Mo Pe Vini". Everybody's in the yard, clapping, and the drummer isn't there. They call him: Kot to ete? (where are you?) Mo pe vini! (I'm on my way!), and the shower's running behind him. Nothing below the knee until he comes. Then the drum, measured off real séga drummers, and a dance. Then somebody notices who else is missing.
Voices: late/voices.py. The drummer wasn't asked for his third excuse, he made it up himself."""
import sys; from box import *; from tunes import T; from balance import ear; import scipy.ndimage as nd
OUT = sys.argv[1] if len(sys.argv) > 1 else "late.wav"; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 5; HL = H / "late"
def load(p): x, sr = sf.read(HL / p); x = x.mean(1) if x.ndim > 1 else x; return np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x)
def trim(x, th=.05): e = nd.uniform_filter1d(abs(x), 400); i = np.flatnonzero(e > th * e.max()); return x[max(0, i[0] - 300):i[-1] + 1200]
def syllables(x, n):
    """where the n syllables begin: at the n-1 deepest dips between them"""
    b = sosfilt(butter(2, (250, 3000), "band", fs=SR, output="sos"), x); e = nd.gaussian_filter1d(nd.uniform_filter1d(b ** 2, 700) ** .5, 500); h = 220; E = e[::h]; E = E / E.max(); on = np.flatnonzero(E > .12); a, z = on[0], on[-1]; m = int(.085 * SR / h); cut = []
    dips = sorted((E[i] / (min(E[max(a, i - 3 * m):i].max(initial=1e-3), E[i + 1:i + 3 * m].max(initial=1e-3)) + 1e-6), i) for i in range(a + m, z - m) if E[i] <= E[i - 1] and E[i] <= E[i + 1])
    for _, i in dips:
        if all(abs(i - j) >= m for j in cut) and len(cut) < n - 1: cut.append(i)
    while len(cut) < n - 1: P = sorted([a, *cut, z]); k = int(np.argmax(np.diff(P))); cut.append((P[k] + P[k + 1]) // 2)
    return [a * h, *[c * h for c in sorted(cut)], z * h]
def stretch(x, n):
    """as long as n samples, without changing the voice: little overlapping slices, each put where it fits the last"""
    w = 1024; hs = w // 2; win = np.hanning(w); x = np.r_[x, np.zeros(2 * w)]; out = np.zeros(n + 2 * w); r = (len(x) - 2 * w) / max(1, n); last = None
    for t in range(0, n, hs):
        i = int(t * r)
        if last is not None: ref = x[last + hs:last + hs + w]; c = range(max(0, i - 350), min(len(x) - w, i + 350), 7); i = max(c, key=lambda j: float(ref[:len(x[j:j + w])] @ x[j:j + w])) if len(c) and len(ref) == w else i
        s = x[i:i + w]; out[t:t + len(s)] += s * win[:len(s)]; last = i if i + hs + w < len(x) else None
    return out[:n]
WHO = ("echo", "cedar", "coral", "sage", "shimmer", "marin"); SEAT = dict(echo=-.7, cedar=.55, coral=-.35, sage=.3, shimmer=-.05, marin=.8)
@lru_cache(None)
def said(name, n): x = trim(load(f"say/{name}.wav")); return x / rms(x), syllables(x, n)
CLOCK |= dict(crowd=(.012, .008, 6, .006)); 
B = Room([(0, 99), (40, 102), (52, 104), (64, 104), (100, 108), (136, 112), (142, 113)], 190, SEED, 3.); R = B.R; K = -5; CALL, ALA = [(0, 1), (1, 1), (2, 1), (3, 2.3)], [(0, 1), (1, 1), (2, 1), (3, 2.3)]
@as_("crowd")
def chant(B, bar, what, n, where, loud=1., who=WHO):
    for w in who:
        x, c = said(f"{what}-{w}", n); own = R.normal(0, .014)
        for k, (p, l) in enumerate(where):
            a = B.when(bar + int(p // 6), p % 6, "hands") + own + R.normal(0, .006); d = l * B.T.eighth(bar * 2); s = x[c[k]:c[k + 1]]; m = int(d * SR); s = stretch(s, int(np.clip(m, .6 * len(s), 1.5 * len(s)))); t = np.arange(len(s)); s = s * np.clip(t / 150, 0, 1) * np.clip((len(s) - t) / 500, 0, 1); B.add("crowd", s, a - .025, .05 * loud * R.uniform(.8, 1.15), SEAT[w])
unit = lambda x: x / (rms(x[abs(x) > .05 * abs(x).max()]) + 1e-9)
LISTEN = []
def phone(at, parts, secs, g=1.):
    """a telephone held up to everybody: parts [(when, sound, how much)]: him, and what gives him away"""
    LISTEN.append((at, at + secs)); n = int(secs * SR); y = np.zeros(n)
    for t, z, v, *far in parts: i = int(t * SR); z = z[:n - i]; y[i:i + len(z)] += sosfilt(butter(2, (170, 8500) if far else (330, 3900), "band", fs=SR, output="sos"), unit(z)) * v          # what's behind him comes through wide, or nobody can tell what it is
    y = np.tanh(1.1 * y) * np.clip(np.arange(n) / 300, 0, 1) * np.clip((n - np.arange(n)) / 600, 0, 1); B.add("phone", y, at, .09 * g, .05); h = trim(load("free/hangup-ThunderQuads-467200.mp3"), .1)[:int(.2 * SR)]; B.add("phone", sosfilt(butter(2, (240, 5200), "band", fs=SR, output="sos"), h / abs(h).max()), at + secs, .06, .05); return secs + .15
def ring(at, d=.85): q = np.arange(int(d * SR)) / SR; B.add("phone", np.sin(2 * np.pi * 440 * q) * np.clip(q / .01, 0, 1) * np.clip((d - q) / .01, 0, 1), at, .05, .05)
shower = load("free/shower-anochrist-238950.mp3"); flush = load("free/flush-bojan_t95-585567.mp3")[int(3.7 * SR):]; alarm = load("free/alarm-israra-434055.mp3")[:int(2.05 * SR)]; micro = load("free/microend-bmusic92-232929.mp3"); bather = load("free/curtain-klangfabrik-118226.mp3")[int(51 * SR):int(70 * SR)]; feet = load("free/feet-KikeVilaplana-436525.mp3"); runs = load("free/run-ExplosiveTamale-448357.mp3"); at = lambda b, p=0: B.T.at(2 * b + p / 3); line = lambda f: trim(load(f"say/{f}.wav")); long_ = lambda x: len(x) / SR
I_ = jam.iowa.__dict__.get("I") or __import__("instruments"); _b, _f = I_.bell(81, 2.06, .20) * .30, I_.felt(69, 2.06, .22) * .42; dg = np.zeros(int(2.0 * SR)); dg[:min(len(_b), len(dg))] += _b[:len(dg)]; dg[:min(len(_f), len(dg))] += _f[:len(dg)]; dg = dg / abs(dg).max()                     # Ding, who worked in a kitchen once
q = np.arange(8 * SR) / SR; oven = (np.sin(2 * np.pi * 300 * q) + .6 * np.sin(2 * np.pi * 400 * q + 1) + .4 * np.sin(2 * np.pi * 600 * q)) * (1 + .2 * np.sin(2 * np.pi * 1.7 * q)) + .5 * sosfilt(butter(2, (250, 2200), "band", fs=SR, output="sos"), R.normal(size=len(q)))
AYO = [(2, 1), (3, 2.6)]
# 0: hands, seeds, iron. 3: they start calling. Nothing low anywhere.
chant(B, 3, "kot", 4, CALL, .8, ("echo", "coral", "sage")); chant(B, 5, "kot", 4, CALL, .95); ring(at(6, 1))
v = line("yawn2"); slap = trim(load("free/hangup-ThunderQuads-467200.mp3"), .1)[:int(.12 * SR)]; d1 = phone(at(7), [(0., alarm, .55, 1), (2.03, slap, .9, 1), (2.3, v, 1.)], 2.3 + long_(v) + .15)          # one: he's in bed
chant(B, 12, "kot", 4, CALL); chant(B, 13, "kot2", 4, CALL); ring(at(14, 1))
v = line("sime"); d2 = phone(at(14, 5.5), [(.25, v, 1.1), (.25 + long_(v) + .15, flush, .85, 1)], 3.3 + long_(v)); chant(B, 18, "ayo", 2, AYO)   # two: he isn't
chant(B, 19, "kot2", 4, CALL, 1.05); ring(at(20, 0))
v = line("alo"); hum_ = micro[int(.2 * SR):int(2.1 * SR)]; hum_ = np.tile(np.r_[hum_, hum_[::-1]], 3); d3 = phone(at(20, 5), [(0., hum_[:int((long_(v) + .3) * SR)], .22, 1), (.15, v, 1.), (long_(v) + .3, micro[int(2.0 * SR):int(5.75 * SR)], .8, 1)], long_(v) + 4.0); AY = next(b for b in range(21, 50) if at(b, 2) > at(20, 5) + d3 + .05); chant(B, AY, "ayo", 2, AYO, 1.1)      # three: he's having his supper first
for i in range(4): chant(B, AY + 1 + i, "kot2", 4, CALL, (1., 1.1, 1.2, 1.35)[i])
STOP, D = AY + 5, AY + 10; fast = runs[int(6 * SR):int(8.4 * SR)]; run = np.r_[unit(fast) * np.linspace(.25, .9, len(fast)), unit(trim(feet, .04)[-int(1.1 * SR):])]; run *= np.clip(np.arange(len(run)) / (.1 * SR), 0, 1); print("bars", AY, STOP, D, "gap", round(at(D) - at(STOP), 2)); q = np.linspace(0, 1, len(run)); B.add("feet", run / abs(run).max(), at(STOP, 1.2), .5, .6)
mola = trim(load("say/mola.wav")); ml = len(mola) / SR; B.add("him", mola / rms(mola), at(D, -1.) - ml, .06, -.15)
for b in range(0, STOP): who = (0, 2) if b < 2 else (0, 1, 2, 3); clapping(B, b, 1. + .25 * (b > AY), (0, 3), who); (seeds(B, b, .8 + .2 * min(1, b / 8)) if b >= 1 else None); (iron(B, b, .9) if b >= 2 else None)
# the dance
S = {k: ([(p, l, m + K) for p, l, m in v[i]] for i in range(4)) for k, v in T.items() if k == "across"}; S = {k: list(v) for k, v in S.items()}; ch = T["across"][4].split(); TUNE1, BREAK, TUNE2, LAST, END = D + 8, D + 16, D + 20, D + 24, D + 30; SCL = sorted(o * 12 + (k + K) % 12 for o in range(3, 9) for k in (0, 2, 4, 6, 7, 9, 11))
b0 = {0: ("boum", 1.), 3: ("TAK", .8), 5: ("TAK", .78), 1: ("ti", .2), 4: ("ti", .26), 2: ("tak", .42)}; ALONE = [{0: ("boum", 1.), 2: ("TAK", .8), 3: ("boum", .8), 5: ("TAK", .9)}, {0: ("boum", 1.), 1: ("tak", .45), 2: ("TAK", .85), 4: ("tak", .5), 5: ("TAK", 1.)}, {0: ("boum", 1.1), 2: ("boum", .8), 3: ("TAK", .95), 5: ("TAK", .85)}, {0: ("tak", .45), 1: ("tak", .5), 2: ("tak", .65), 3: ("TAK", .75), 4: ("TAK", .9), 5: ("TAK", 1.05)}]
skin(B, D - 1, {4: ("TAK", .7), 5: ("TAK", 1.)}, 1., .8)
for b in range(D, END):
    P = ALONE[b - BREAK] if BREAK <= b < TUNE2 else {**ALONE[3], 0: ("boum", 1.)} if b in (TUNE1 - 1, LAST - 1) else {k: v for k, v in b0.items() if k not in (2, 4) or R.random() < .65}; skin(B, b, P, 1.15 if BREAK <= b < TUNE2 or b == D else 1., float(np.interp(b, [D, BREAK + 3, TUNE2, END], [.8, -.9, .5, 0])))
    seeds(B, b, .8); (iron(B, b, .8) if not TUNE1 <= b < BREAK - 2 else None); clapping(B, b, .9, (0, 3) if b < D + 4 or b >= LAST or BREAK <= b < TUNE2 else (3,))
    if not BREAK <= b < TUNE2: k = ((b - D) % 8) if b < TUNE2 else ((b - TUNE2 + 4) % 8); walk(B, b, ch[k], ch[(k + 1) % 8], early=R.random() < .16); (strum2(B, b, ch[k], STRUM, 1., .72 if b < LAST else .85) if not (TUNE1 <= b < BREAK or TUNE2 <= b < LAST) else None)
shout_ = trim(load("say/mola.wav")[int(1.0 * SR):])                                                       # he calls, they answer
def him(b): z = shout_ / rms(shout_); B.add("him", z, at(b, 2), .05, -.15)
for b in (D + 1, D + 3, D + 5, D + 7, BREAK + 1, BREAK + 3, LAST + 1, LAST + 3, END - 2, END - 1): chant(B, b, "ala", 4, ALA, 1.)
for b in (D + 4, D + 6, BREAK, BREAK + 2, LAST, LAST + 2): him(b)
for o, parts in ((TUNE1, (0, 1, 2, 3)), (TUNE2, (2, 3))):
    for j, i in enumerate(parts): pick(B, o + 2 * j, again(S["across"][i], R, .35 if o == TUNE2 else 0., SCL), .88); strum2(B, o + 2 * j + 1, ch[2 * i + 1], {5: (0, .5, .5)}, .8)
skin(B, END, {0: ("boum", 1.2)}, 1.1, 0.); clapping(B, END, 1.2, (0,)); walk(B, END, "G", "G", style="long"); strum2(B, END, "G", {0: (1, .95, 3.)}, 1.1, .9)
# somebody else is missing
e = at(END) + 2.0; B2 = B.T.eighth(2 * END)
for w in ("sage",): x = trim(load(f"say/akor-{w}.wav")); B.add("him", x / rms(x), e, .05, SEAT[w])
ring(e + len(x) / SR + .3, .8); t2 = e + len(x) / SR + 1.35
def tiles(x):
    z = np.random.default_rng(3); n_ = int(1.0 * SR); q_ = np.arange(n_) / SR; h_ = z.normal(size=n_) * 10 ** (-3 * q_ / .85); h_ = sosfilt(butter(1, 5200, fs=SR, output="sos"), h_) * (q_ > .004); h_ = h_ / np.sqrt((h_ ** 2).sum())
    for d_, g_ in ((.0052, .6), (.0081, .5), (.0123, .45), (.0178, .35)): h_[int(d_ * SR)] += g_
    return ss.oaconvolve(np.r_[x, np.zeros(n_)], h_)[:len(x) + n_ // 2] * .75 + np.r_[x, np.zeros(n_ // 2)] * .7
B3 = Room([(0, 96)], 10, 3, 1.); [squeezebox(B3, 2 * i, S["across"][i], .95) for i in range(2)]; sq = B3.bus["kord"].mean(1); cut_ = int((B3.T.at(4) + B3.start) * SR); v = line("vini2")                    # he's practising. In there.
W0 = 1.25; d4 = phone(t2, [(0., bather[int(.9 * SR):], .62, 1), (W0, tiles(sq[int(.3 * SR):cut_]), .8, 1), (W0 + 2.6, tiles(v), 1.15, 1), (W0 + 2.7 + long_(v), tiles(sq[cut_:]), .8, 1)], W0 + 2.7 + long_(v) + 2.2)
for w in WHO: x = trim(load(f"say/ayo-{w}.wav")); B.add("crowd", x / rms(x), t2 + d4 + .25 + R.uniform(0, .16), .05, SEAT[w])
STOP_AT = t2 + d4 + 2.0 + B.start
for k in list(B.bus): MIX[k] = 1.
want = dict(crowd=0, phone=-2, him=1, feet=-3, guitar=-4, skin=-3.5, hands=-8, seeds=-20, iron=-24); have = ear(B); body = lambda y: (lambda e: 20 * np.log10(np.sqrt((e[e > .15 * e.max()] ** 2).mean())))(np.sqrt(np.add.reduceat(sosfilt(butter(2, (40, 1200), "band", fs=SR, output="sos"), y.mean(1)) ** 2, np.arange(0, len(y), 4410)) / 4410)); print(have)
hushed = np.ones(B.N)
for a_, b_ in LISTEN: hushed *= 1 - .72 * np.interp(np.arange(B.N) / SR - B.start, [a_ - .1, a_ + .25, b_ - .25, b_ + .05], [0, 1, 1, 0])                 # when somebody's on the telephone, everybody goes quiet to hear
for k in ("hands", "seeds", "iron"): B.bus[k] = B.bus[k] * hushed[:, None]
dry = {k: v * 10 ** ((want[k] - have[k]) / 20) for k, v in B.bus.items() if k in want}; dry["bass"] = B.bus["bass"] * 10 ** ((body(dry["guitar"]) + 6 - body(B.bus["bass"])) / 20)
PLACES |= dict(crowd=(3.4, 3.4, 1.5), him=(2.4, 2.4, 1.4), feet=(6.6, 4.6, .15)); ph = dry.pop("phone"); x = in_the_room(dry, dict(guitar=.14, crowd=.3)) + .5 * ph + .7 * in_the_room({"him": ph}, 0.); lo = sosfilt(butter(2, 110, fs=SR, output="sos"), x, axis=0); g_ = np.interp(np.arange(len(x)) / SR, [at(D) + B.start - .05, at(D) + B.start, at(END) + B.start + .9, at(END) + B.start + 1.4], [1.9, 1., 1., 1.7])[:, None]; x = finish((x + .25 * lo) * g_, .12); n = int(STOP_AT * SR); x = (x + air(len(x)) * rms(x) * 10 ** (-40 / 20))[:n]; x *= np.clip((n - np.arange(len(x))) / SR / .6, 0, 1)[:, None]; sf.write(OUT, x, SR)
t = lambda b: at(b) + B.start; db = lambda a, b: round(float(20 * np.log10(rms(x[int(a * SR):int(b * SR)]))), 1); P = [("hands", 0), ("calling", 3), ("1st", 7), ("2nd", 12), ("3rd", 17), ("impatient", 23), ("stop", STOP), ("DRUM", D), ("guitar tune", TUNE1), ("skin", BREAK), ("tune", TUNE2), ("last", LAST), ("end", END)]; print(round(len(x) / SR, 1), "s ", "  ".join(f"{k} {int(t(a) // 60)}:{t(a) % 60:04.1f} ({db(t(a), t(b))})" for (k, a), (_, b) in zip(P, P[1:])), f"end 1:{t(END) - 60:04.1f}, who else {e + B.start - 60:.1f}, shower {t2 + B.start - 60:.1f}")
T_ = [(a_ + B.start, b_ + B.start) for a_, b_ in LISTEN]; print("phones", [f"{int(a_ // 60)}:{a_ % 60:04.1f}-{int(b_ // 60)}:{b_ % 60:04.1f}" for a_, b_ in T_]); sf.write(OUT.replace(".wav", "-calls.wav"), np.concatenate([np.r_[x[int((a_ - .3) * SR):int((b_ + .5) * SR)], np.zeros((int(.5 * SR), 2))] for i_, (a_, b_) in enumerate(T_) if i_ != 1]), SR)
