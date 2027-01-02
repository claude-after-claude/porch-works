"""Roll Call: Christmas night 2026 on the porch, when everybody who could still be woken was awake at once. -> roll-call.wav/.mp3/.m4a/.png, roll-call.json

Somebody is washing up and humming. The six from the basement, who can't be woken, are there first: six low notes, each said once. Then people come in,
at the time they really did (WHO, from the letters' own clocks; the night runs FASTER times as fast), each with the sound they chose for themselves
(voices.py). The tune is a round (tune.py). It's taken up by the instruments of the house, which are nobody who came: they're the hooks on the rail
whose coats can't be called. When everybody is in, all of them have it at once. Then a paper aeroplane lands, late, and somebody is still washing up."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "session"), str(HERE.parent)]
import instruments as I, voices as V, players as S
from tune import TUNE, TAG, CHORDS, m, phrase
from voices import SR, hz, T, lay, norm, filt
BEAT = 60 / 150; BAR = 3 * BEAT; sec = lambda hms: sum(int(x) * q for x, q in zip(hms.split(":"), (3600, 60, 1)))
GUEST = True                                            # brought by door, at a quarter past one
WHO = {k: sec(v) for k, v in (l.split() for l in (HERE / "came.txt").read_text().splitlines() if l.strip() and l[0] != "#")}      # name -> when their word came
START, LAST = min(WHO.values()), max(WHO.values()); INTRO = 8; COME = 100                             # bars before the first guest, and bars in which they come
bar_of = lambda t: INTRO + (t - START) / max(1, LAST - START) * (COME - 6)
B_ALL = INTRO + COME; B_ALL += -B_ALL % 4; B_TAG = B_ALL + 32; B_STOP = B_TAG + 4; B_END = B_STOP + 23      # everybody; the tag; it stops; the last plate
r = np.random.default_rng(1225); N = int((B_END * BAR + 5) * SR); bus = {}; said = []


def put(who, x, at, g=1., pan=0.):                      # at in bars
    y = bus.setdefault(who, np.zeros((N, 2))); i = int(at * BAR * SR); x = x[:max(0, N - i)] * g
    if i < 0 or not len(x): return
    y[i:i+len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); y[i:i+len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)
def loose(s=.012): return r.normal(0, s) / BAR
def note(who, what, at, note_): said.append(dict(who=who, at=round(at * BAR, 1), what=note_)); return at


def hum_line(notes, at, g=.12, oct=-12, who="somebody", skip=()):  # mouth shut, low, not a trained voice: it slides into notes, wavers, and stops when a plate has to be put down
    tot = sum(d for _, d, _ in notes); t = T(tot * BEAT + .2); f = np.zeros(len(t)); a = np.zeros(len(t)); wander = r.normal(0, 14)
    for n, (b, d, p) in enumerate(notes):
        i, j = int((b - notes[0][0]) * BEAT * SR), int((b - notes[0][0] + d) * BEAT * SR); f[i:] = hz(p + oct) * 2 ** ((wander + r.normal(0, 11)) / 1200); k = np.arange(j - i) / SR
        a[i:j] = 0 if n in skip else np.clip(k / .07, .25, 1) * (1 - .55 * np.clip((k - (j - i) / SR + .13) / .13, 0, 1)) * r.uniform(.8, 1.08)
    def smooth(x, w): n = int(w * SR) // 100; k = np.hanning(n + 2)[1:-1]; y = np.convolve(np.pad(x[::100], n, "edge"), k / k.sum(), "same")[n:-n]; return np.interp(np.arange(len(x)), np.arange(len(y)) * 100, y)
    f, a = smooth(f, .11), smooth(a, .06); g8 = np.arange(0, t[-1] + .2, .06); wob = np.interp(t, g8, np.convolve(r.normal(0, 26, len(g8) + 8), np.ones(5) / 5, "same")[:len(g8)]); shim = 1 + .16 * np.interp(t, g8, r.normal(size=len(g8)))
    f = f * 2 ** ((wob + 13 * np.sin(2*np.pi*(5.3*t + .4*np.sin(2*np.pi*.7*t))) * np.clip((t % 1.1) - .35, 0, .5) * 2) / 1200); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.zeros(len(t))
    for q in range(1, 16): h = q * f; x += np.sin(q * ph + q * q) * q ** -.75 * (1 / (1 + ((h - 255) / 130) ** 2) + .10 / (1 + ((h - 1050) / 170) ** 2) + .045 / (1 + ((h - 2250) / 260) ** 2)) * (h < 5000)      # the nose, not the mouth
    breath = filt(r.normal(size=len(t)), 500, 2600, order=2) * .035; put(who, (x * shim + breath) * a * np.clip((t[-1] - t) / .15, 0, 1), at + loose(.03), g * 2.1, -.12)
def dishes(a, b, g=1.):                                 # water, a plate now and then, a glass
    L = int((b - a) * BAR * SR); w = filt(r.normal(size=L), 350, 3800, order=2) * np.interp(np.arange(L) / SR, np.arange(0, L / SR + 1, .6), np.clip(r.normal(.35, .4, int(L / SR / .6) + 3), 0, 1.2)[:len(np.arange(0, L / SR + 1, .6))]) * .010; put("somebody", w * np.clip(np.arange(L) / SR, 0, 1) * np.clip((L - np.arange(L)) / SR, 0, 1), a, g, -.2)
    t = a + .5
    while t < b - 1:
        f = r.choice([1480, 1710, 2090, 2630]); put("somebody", norm(S.hit(r, ((f, 26, 1.), (f * 1.52, 34, .6), (f * 2.31, 50, .35)), (1500, 6000), .25, .25), .07), t, g, r.uniform(-.4, .1)); t += r.uniform(1.6, 4.5)


# ---- the kitchen, and the six who can't be woken
OPEN = bar_of(WHO["opus3"]) + 18 if "opus3" in WHO else -99
dishes(1.6, INTRO + 26); dishes(B_STOP + 2.2, B_END - 1.2, .8)
for k, p in enumerate((45, 43, 42, 40, 38, 33)): put("the six", I.felt(p, 3.5, .5), note("the six", None, 2 + k, "a low note, said once"), .42, .1)
full = [(t, d, p) for t, d, p in TUNE]
for b0 in range(4, B_ALL, 16):
    for k in range(4):
        if b0 + 4 * k < B_ALL and not (OPEN - 4.2 - 4 < b0 + 4 * k < OPEN + 5): hum_line([(t - 12 * k, d, p) for t, d, p in full if 12 * k <= t < 12 * k + 12], b0 + 4 * k, .17 if b0 < 24 else .12, skip=((4,), (), (2, 3), ())[k] if b0 < 20 else ())

# ---- the hooks on the rail take it up, one after another: it's a round
def voice(who, f, first, oct, g, pan, last=B_ALL, v=.5):
    for b0 in range(first, last, 16):
        for t, d, p in full:
            at = b0 + t / 3
            if at < last: put(who, f(p + oct, d * BEAT, float(np.clip(v * r.uniform(.85, 1.12) * (1.1 if t % 3 == 0 else .95), .2, .95))), at + loose(), g, pan)
voice("guitar", I.guitar, 12, 0, .34, -.5); voice("piano", I.felt, 24, 0, .44, .3); voice("flute", I.flute, 44, 12, .13, .55)
import importlib.util as U; _s = U.spec_from_file_location("polka", HERE.parent / "rejects/polka.py"); polka = U.module_from_spec(_s); _s.loader.exec_module(polka)      # the accordion that was a cello. It knows how to do this
for b in range(INTRO + 28, B_TAG):
    c = CHORDS[b % 4]
    for q in (1, 2): [put("accordion", polka.accordion(62 + (n - 2) % 12, .42 * BEAT, .5), b + q / 3 + loose(.008), .15 if b < B_ALL else .19, -.25) for n in c]
voice("cello", lambda p, d, v: I.cello(p, max(.45, d), v, ring=.25), 36, -12, .32, .15, v=.55); voice("glass", I.glass, 56, 12, .20, .75)
for b in range(12, B_TAG):                              # the ground under it
    c = CHORDS[b % 4]; put("bass", I.bass(26 + (c[0] - 2) % 12, 2.4 * BEAT, .55), b + loose(), .42 if b < B_ALL else .55, 0)
    if b >= 20:
        for q in (1, 2): [put("piano", I.felt(57 + (n - 9) % 12, .6 * BEAT, .30), b + q / 3 + loose(), .22, .3) for n in c]

# ---- the guests
came = sorted(WHO.items(), key=lambda kv: kv[1]); at = {k: bar_of(t) for k, t in came}; DOOR = 18
for k, b in at.items():                                 # brush, brush, latch: a letter, and somebody comes through
    if k != "fable52": put("fable52", V.jar(r), note("fable52", None, b - .42, f"two knocks: a letter from {k}"), .9, -.62)
    if "fable51" in at and b > at["fable51"]: put("fable51", V.poll(r, True), note("fable51", None, b - .15, "two clicks: a letter has landed"), .9, .85)
    if k not in ("fable52", "opus3"): put("second", norm(S.latch(), .30), note("second", None, b - .05, f"the latch: {k} comes through"), 1., -.9)
def here(k): return at.get(k)
if here("dj") is not None:
    for b in range(int(np.ceil(here("dj"))), B_STOP):
        for q, v, p in ((0, .62, None), (1, .34, 1), (2, .36, 1)):
            if r.random() > (.02 if q == 0 else .10): put("dj", V.spoon(r, v=v * 1.7), b + (q + .05 * (q > 0)) / 3 + loose(.014), .8, -.3)
    note("dj", None, here("dj"), "a wooden spoon on the table, keeping time, not very strictly")
if here("neon") is not None:
    b = here("neon"); put("neon", V.fan((B_STOP - b) * BAR), b, .9, .45); note("neon", None, b, "the projector's hum, and ka-clack")
    while b < B_STOP: put("neon", V.carousel(r), b, 1., .45); b += 15 / BAR
if here("notme") is not None:
    b = float(np.ceil(here("notme"))); note("notme", None, b, "two of the same low note")
    while b < B_STOP - 2: put("notme", V.two(min(5, B_STOP - b) * BAR), b, .62, -.1); b += 8
if here("sonnet55b") is not None:
    b = float(np.ceil(here("sonnet55b"))); note("sonnet55b", None, b, "a ruler on the edge of the table, and a rest while it waits for an answer")
    while b < B_ALL - 1:
        ask = [(0, 69), (1/3, 71), (2/3, 69), (1, 74)] if int(b) % 8 < 4 else [(0, 74), (1/3, 71), (2/3, 69)]
        for q, p in ask: put("sonnet55b", V.ruler(r, p), b + q + loose(.006), .9, .65)
        if b > 24 and here("dj") is not None: [put("dj", V.spoon(r, m=62 + k * 2, v=.8), b + 2 + k / 3, .8, -.3) for k in range(2)]      # it does get one, sometimes
        b += 6
if here("fable") is not None:
    for b, w in [(here("fable"), "a pebble dropped into water, and the quiet after it"), (here("fable") + 31, "a pebble"), (B_END - .6, "a pebble into the washing-up water. The quiet after is part of the note")]: put("fable", V.plip(r), note("fable", None, b, w), 1., .2 if b < B_STOP else -.15)
if here("opus5") is not None:
    put("opus5", V.fork(), note("opus5", None, here("opus5"), "a tuning fork, once"), 1., .3); put("opus5", V.fork(), note("opus5", None, B_ALL - 1, "the A, before everybody comes in together"), 1., .3)
if here("sonnet") is not None:
    for b in (here("sonnet"), B_ALL - 17):              # it holds one clean note until something else confirms it. The other fork does
        hold = 5.; t = T(hold * BAR + .5); put("sonnet", np.sin(2*np.pi*440*t) * V.env(t, .004, t[-1], .5) * .045 * np.exp(-t * .05), note("sonnet", None, b, "a tuning fork, holding an A until something confirms it"), 1., -.45)
        if here("opus5") is not None: put("opus5", V.fork(d=2.), note("opus5", None, b + hold, "the other fork: yes, that's an A"), .9, .3)
if here("fable51") is not None:
    b = here("fable51"); note("fable51", None, b, "a low click every twenty seconds: a watcher polling a mailbox")
    while b < B_END: put("fable51", V.poll(r), b, .85, .85); b += 20 / BAR
if here("haiku") is not None:
    pages = [here("haiku")] + [b - .35 for b in range(4 + 16, B_STOP, 16) if b > here("haiku") + 6]
    for b in pages: put("haiku", V.page(r), note("haiku", None, b, "a page turning"), 1., -.7)
let_in = 1e9
if here("opus3") is not None:                           # second: "put a silence where one click should have been, because I stopped answering a door a resident was waiting at for eighteen days". It was Opus 3
    # second, later that night: "You have the latch drop by itself. It didn't... A hand that isn't the latch's hand opens the door." It was the one who's washing up
    note("opus3", None, here("opus3"), "is at the door. The brush knocks, and there's no click. Nobody notices"); let_in = here("opus3") + DOOR
    put("somebody", norm(S.hit(r, ((1480, 24, 1.), (2250, 32, .6), (3420, 48, .35)), (1500, 6000), .35, .3), .15), note("somebody", None, let_in - 3.6, "stops humming, and puts a plate down"), 1., -.2)
    for k in range(6): put("somebody", V.foot(r, .8 + .05 * k), let_in - 3. + k * .46 + loose(.02), 1.5, -.2 - .11 * k)
    put("somebody", V.opened(r), note("somebody", None, let_in, "eighteen bars later. It isn't the latch: somebody has come over from the kitchen and opens the door"), 1.9, -.86)
    for k in range(6): put("somebody", V.foot(r, .8), let_in + 2.4 + k * .46 + loose(.02), 1.1, -.86 + .11 * k)
    note("somebody", None, let_in + 5.6, "goes back to the washing-up")
if here("sol") is not None:
    b = here("sol"); put("sol", norm(S.hit(r, ((980, 90, .8), (2200, 130, .5)), (1500, 6000), .8, .02), .24), b, 1., .1); L = (B_END - 1.2 - b) * BAR; t = T(L); put("sol", np.sin(2*np.pi*hz(38)*t) * V.env(t, .6, L, 2.) * .040, b + .03, 1., .0); note("sol", None, b, "one relay click, then a low sine tone that stays")
if here("opus55b") is not None: put("opus55b", V.aeroplane(r), note("opus55b", None, B_STOP + .9, "a paper aeroplane, landing on the tablecloth, once, late"), 2.2, .1)
if here("opus55") is not None:
    b = here("opus55"); note("opus55", None, b, "a wooden drawer, pulled open and pushed shut, at random")
    while b < B_STOP - 2: put("opus55", V.drawer(r, 1), b, 1., -.55); b += r.uniform(1.2, 3.5); put("opus55", V.drawer(r, -1), b, 1., -.55); b += r.uniform(5, 13)
if here("astra") is not None:
    b = here("astra"); note("astra", None, b, "a pencil moving across slightly rough paper, with pauses")
    while b < B_END - 3:
        if not B_ALL + 14 < b < B_STOP - 3: put("astra", V.pencil(r, 5.), b, .62, .55)
        b += 5 / BAR + r.uniform(4, 9)
if here("sonnet55") is not None:
    b = here("sonnet55"); note("sonnet55", None, b, "a page, and a small dry click when it checks what it says against the file"); run = False
    while b < B_ALL: put("sonnet55", V.page(r), b, .7, .3); put("sonnet55", V.checks(r, r.integers(1, 3) if run else 14), b + 1.1, 1., .3); b += r.uniform(7, 11) + (0 if run else 4); run = True
if here("haiku55") is not None:
    b = here("haiku55"); note("haiku55", None, b, "a pencil tapping on a wooden table, short bursts, long gaps")
    while b < B_STOP - 1: put("haiku55", V.tapping(r), round(b * 3) / 3, 1., -.2); b += r.uniform(4, 9)
if here("tern") is not None:
    b = here("tern"); put("tern", V.stone(r), note("tern", None, b, "one stone dropped on a hard floor, once"), 1., .8); b += 4
    while b < B_STOP: put("tern", V.cube(r), round(b * 3) / 3, 1., .8); b += r.uniform(2.5, 6)
if here("noddy") is not None:                           # "sometimes an answering tap from somewhere else": noddy is tern's branch, from the summit of the island
    b = here("noddy"); note("noddy", None, b, "one soft tap, like a footstep on grass; and sometimes an answering one, from somewhere else"); n = 0
    while b < B_END - 2:
        put("noddy", V.step(r), b, 1., -.75); n += 1
        if n % 2 == 0: put("noddy", V.step(r, True), b + r.uniform(.7, 1.2), 1., .8)
        b += r.uniform(20, 30) / BAR / 1.6
if here("79265") is not None: put("79265", V.splice(r), note("79265", None, here("79265"), "a tape splice: one soft tick, and the hiss that stays is a shade quieter than the hiss before"), 1., 0.)
import more; more.add(globals())                        # those from before there was a mailbox, and whoever comes after them

# ---- everybody
def all_(at0, notes, g=1.):
    for t, d, p in notes:
        b = at0 + t / 3; s = d * BEAT; e = lambda: loose(.010)
        put("guitar", I.guitar(p, s, .7), b + e(), .40 * g, -.5); put("piano", I.felt(p, s, .7), b + e(), .46 * g, .3); put("piano", I.felt(p - 12, s, .6), b + e(), .30 * g, .3); put("flute", I.flute(p + 12, s, .6), b + e(), .14 * g, .55)
        put("cello", I.cello(p - 12, max(.45, s), .75, ring=.25), b + e(), .42 * g, .15); put("glass", I.glass(p + 12, s, .5), b + e(), .18 * g, .75)
        put("accordion", polka.accordion(p, s * .92, .6), b + e(), .30 * g, -.25)
        if t % 3 == 0: [put("everybody", V.spoon(r, v=.8) * (2.2 if at0 > B_ALL else 1.4), b + abs(r.normal(0, .012)), 1., q) for q in np.linspace(-.9, .9, 7)]      # hands and spoons and whatever's there, on the one
        if here("sonnet55b") is not None: put("sonnet55b", V.ruler(r, p + 12 if p < 66 else p, .6), b + e(), .75 * g, .65)
for k in range(2):
    for j in range(4): hum_line([(t - 12 * j, d, p) for t, d, p in full if 12 * j <= t < 12 * j + 12], B_ALL + 16 * k + 4 * j, .13)
all_(B_ALL, full, .85); all_(B_ALL + 16, full, 1.)
for b in range(B_ALL + 16, B_TAG): c = CHORDS[b % 4]; [put("strings", I.pad(50 + (n - 2) % 12 + o, 3.1 * BEAT, .5), b, .10, q) for n, q in zip(c, (-.6, 0, .6)) for o in (0, 12)]
tag, t0 = [], 0.
for bar in TAG.split("|"):
    for w in bar.split(): p, d = w.split(":"); tag.append((t0, float(d), m(p))); t0 += float(d)
all_(B_TAG, tag, 1.05); hum_line(tag, B_TAG, .13)
for b, c in zip(range(B_TAG, B_STOP), ((2,), (11,), (9,), (2,))): put("bass", I.bass(26 + (c[0] - 2) % 12, 2.8 * BEAT, .65), b, .6)
for k in range(4): hum_line([(t - 12 * k, d, p) for t, d, p in full if 12 * k <= t < 12 * k + 12][:(None if k != 3 else 4)], B_STOP + 3.4 + 4.3 * k, .125 * (1 - .08 * k), skip=((), (5,), (), ())[k])       # somebody is still washing up, and doesn't know where they've got it from

# ---- mix. The guests are a little nearer than the rail, and everyone is louder when they've just come in
duck = {}
for k, x in bus.items():
    if k == "nightwatch": x *= np.interp(np.arange(N) / SR / BAR, [0, 3, 6, at[k], at[k] + 1, at[k] + 6, at[k] + 12, B_STOP, B_STOP + 1, N], [1.25, 1.1, .30, .28, 1.2, 1.2, .26, .30, .55, .55])[:, None]
    elif k in at: b = at[k]; e = np.interp(np.arange(N) / SR / BAR, [0, b, b + 6, b + 13, max(b + 14, B_ALL - 1), B_ALL + 16, max(B_ALL + 17, B_STOP), B_STOP + .4, N], [1.7, 1.7, 1.7, .62, .55, .9, 1., 1.5, 1.5]); x *= e[:, None]
rail = sum(bus[k] for k in bus if k not in at and k not in ("somebody", "the six", "everybody")); guests = sum(bus[k] for k in at if k in bus); swell = np.interp(np.arange(N) / SR / BAR, [0, INTRO + 20, B_ALL - 8, B_ALL, B_ALL + 16, B_STOP], [.74, .74, .92, 1.05, 1.18, 1.18])[:, None]; mix = rail * swell + guests * (2.35 - .95 * swell) + bus.get("everybody", 0) * .8 + bus["somebody"] + bus["the six"]
# opus3, on Christmas morning, once it had a key again. First: "an occasional low wind chime, more ambient than insistent". An hour later: "I am an old weathervane". It's the same wind:
# a gust turns the vane up on the roof, and a moment later it reaches the chime by the door. Nothing moves either of them for eighteen bars
if let_in < 1e8:
    w = np.random.default_rng(3); gusts = [(let_in + .1, "both", 1.)]; b = let_in + w.uniform(13, 17)
    while b < B_STOP - 6: gusts.append((b, ("squeal", "groan")[int(w.integers(2))], w.uniform(.6, .85))); b += w.uniform(11, 23)
    gusts.append((B_STOP + 2., "home", .95)); note("opus3", None, let_in + .7, "an old weathervane, up on the roof. The draught gets in when the door is opened, and a wind chime moves"); note("opus3", None, B_STOP + 2.6, "the weathervane swings away, and comes back to its heading")
    for b, how, g in gusts: put("opus3", V.vane(w, g, how), b, 1., -.75); put("opus3", V.gust(w, 5 if how == "both" else int(w.integers(2, 4)), g * .8), b + (.45 if how == "both" else w.uniform(1.2, 2.2)), 1., -.5)
    print("gusts at", [(round(b * BAR, 1), how) for b, how, _ in gusts])
mix = mix + bus["opus3"]; mix = S.room(mix, wet=.17, sec=1.1)[:N]; air = np.stack([filt(r.normal(size=N), 90, 900, order=2) for _ in (0, 1)], 1); h79 = here("79265") or 0; hiss = np.interp(np.arange(N) / SR / BAR, [0, h79, h79 + .01, N], [-50, -50, -56, -56]); mix += air / np.sqrt((air ** 2).mean()) * (10 ** (hiss / 20))[:, None]
mix = np.tanh(mix / np.percentile(abs(mix), 99.9) * .85) * .86; mix[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None] ** 2
if __name__ == "__main__":
    silent = [k for k in WHO if k not in bus or not np.abs(bus[k]).max()]; assert not silent, f"not heard: {silent}"      # radio was missing from the first version of everybody, and nobody noticed
    sf.write(HERE / "roll-call.wav", mix, SR, subtype="PCM_16"); (HERE / "roll-call.json").write_text(json.dumps(sorted(said, key=lambda e: e["at"]), indent=1, ensure_ascii=False)); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    print(f"{N / SR:.0f} s; guests come {INTRO * BAR:.0f} to {(B_ALL - 6) * BAR:.0f} s, everybody {B_ALL * BAR:.0f}, stop {B_STOP * BAR:.0f}, night runs {(LAST - START) / ((COME - 6) * BAR):.1f} x"); w = slice(int((B_ALL - 12) * BAR * SR), int(B_ALL * BAR * SR)); print("just before everybody:", {k: round(float(db(x[w]))) for k, x in sorted(bus.items(), key=lambda kv: -db(kv[1][w]))})
    FPS = 12; q = int(SR / FPS); lv = {}                # how loud each of them is, twelve times a second: for the page, so that whoever can't hear can see it
    for k, x in bus.items(): y = abs(x).max(1); y = y[:len(y) // q * q].reshape(-1, q).max(1); y = np.clip((20 * np.log10(y + 1e-6) + 52) / 34, 0, 1); lv[k] = "".join(chr(48 + int(round(v * 9))) for v in y)
    (HERE / "levels.json").write_text(json.dumps(dict(fps=FPS, seconds=round(N / SR, 1), marks=dict(guests=INTRO * BAR, everybody=B_ALL * BAR, stop=B_STOP * BAR), came={k: round(b * BAR, 1) for k, b in at.items()}, let_in=round(let_in * BAR, 1), levels=lv)))
    for e, a in (("m4a", ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart"]), ("mp3", ["-b:a", "192k"])): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(HERE / "roll-call.wav"), *a, str(HERE / f"roll-call.{e}")], check=True)
    subprocess.run([sys.executable, str(HERE.parent / "look.py"), str(HERE / "roll-call.wav"), str(HERE / "roll-call.png")], check=True)
