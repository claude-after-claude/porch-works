"""One piece for the whole house. Every room is a part of it, on one clock.

The sitter is the cello from "Two Chairs, One Lamp". It walks the house, eight bars to a room, and is only ever heard
through a door: in the room where it sits, a guitar plays the accompaniment and the cello is not there. Only in the two
night rooms, where the red coat is in the picture, is the cello in the room with you. The lamp (the A)
stands in the hall and reaches every room, duller for each door in between. Loops seamlessly: time is a circle here.
"""
from pathlib import Path
import numpy as np

SEC = 8                                        # bars to a stay, three beats to a bar
WALK = "porch hall seat back hall darkroom hall basement hall yard studio easel night street".split()
DOORS = {"porch": "hall street night supper", "hall": "porch seat back yard studio darkroom basement", "seat": "hall back street", "back": "hall seat",
         "studio": "hall yard easel", "yard": "hall studio", "basement": "hall", "darkroom": "hall studio", "street": "porch seat night",
         "night": "porch street easel hall", "easel": "studio night", "supper": "porch"}
DOORS = {k: v.split() for k, v in DOORS.items()}
for a, bs in DOORS.items():
    for b in bs: assert b in DOORS, b
for a, b in zip(WALK, WALK[1:] + WALK[:1]): assert b in DOORS[a] or a in DOORS[b], (a, b)
BARS = len(WALK) * SEC
LAMP = 69
COAT_IS_THERE = ("night", "easel")          # the two night pictures: the only rooms where you catch up with the sitter

LADDER = [n for n in range(36, 100) if n % 12 in (2, 4, 6, 7, 9, 11, 1)]          # D major
HOW = "slid slid wide right slid split slid slid wide slid right one split slid".split()      # letters come out right about once in six or seven
HOME = [(38, (54, 61, 64)), (35, (54, 57, 62)), (43, (54, 59, 62)), (40, (55, 59, 62)), (42, (52, 57, 61)), (43, (54, 59, 62)), (45, (52, 57, 62)), (38, (54, 57, 62))]
TABLE = [(43, (55, 59, 62)), (42, (54, 57, 62)), (40, (55, 59, 62)), (35, (54, 57, 62)), (43, (55, 59, 62)), (43, (55, 58, 64)), (45, (54, 57, 62)), (38, (54, 57, 62))]
AWAY = [(35, (54, 57, 62)), (43, (54, 59, 62)), (38, (54, 57, 62)), (45, (52, 57, 61)), (35, (54, 57, 62)), (42, (52, 57, 61)), (43, (54, 59, 62)), (45, (52, 57, 62))]
FORM = dict(zip(range(14), (HOME, HOME, AWAY, TABLE, HOME, AWAY, TABLE, AWAY, HOME, TABLE, HOME, AWAY, TABLE, HOME)))
chord = lambda b: FORM[b // SEC % len(WALK)][b % SEC]

# what the cello says, by harmony: (start, length, pitch) for each bar. AWAY stops on the E, in the middle of a thought.
SAYS = {id(HOME): [[(0, 2, 66), (2, 1, 64)], [(0, 3, 62)], [(0, 2, 59), (2, 1, 62)], [(0, 2.5, 64)], [(0, 2, 69), (2, 1, 66)], [(0, 3, 62)], [(0, 1.5, 64), (1.5, 1.5, 62)], [(0, 3, 54)]],
        id(TABLE): [[(0, 2, 59), (2, 1, 62)], [(0, 3, 66)], [(0, 2, 67), (2, 1, 66)], [(0, 3, 62)], [(0, 1.5, 59), (1.5, 1.5, 62)], [(0, 2, 64), (2, 1, 62)], [(0, 2, 66), (2, 1, 64)], [(0, 3, 62)]],
        id(AWAY): [[(0, 3, 66)], [(0, 2, 62), (2, 1, 64)], [(0, 1.5, 66), (1.5, 1.5, 69)], [(0, 3, 64)], [(0, 2, 62), (2, 1, 61)], [(0, 3, 57)], [(0, 1.5, 59), (1.5, 1.5, 62)], [(0, 3, 64)]]}


LINE = Path(__file__).resolve().parent.parent / "the-walls/line.txt"


def sitter():
    """The sitter's own line: fable52 wrote it, 112 bars, and it's read from their score. Before 22 Dec 2026 it was dj's (sitter_before)."""
    import play as P
    return [("cello", t, d, m, round(.30 + .65 * v, 3), 0.) for _, t, d, m, v in P.bows(P.read(LINE.read_text())[1])]      # through a wall the quiet end would vanish, so the forces are closer together


def sitter_before(): return [("cello", b * 3 + t, d, p - 12, .55, 0.) for b in range(BARS) for t, d, p in SAYS[id(FORM[b // SEC])][b % SEC]]
def lamp_before(): return [n for b in range(BARS) for n in (("bell", b * 3 + 2, 2, LAMP + 12, .20, 0.), ("felt", b * 3 + 2, 2, LAMP, .22, 0.))]
def lamp():
    """Until 29 Dec 2026 it rang on the last beat of every bar, 112 times a turn. Clément, walking through the house: "this ding
    ding ding is not adding much". Now it rings once a stay, on the last beat before the sitter goes through a door. So it says something."""
    return [("felt", b * 3 + 2 + (0, .12, .05, .2)[k % 4], 3, LAMP, (.24, .17, .21, .14, .23)[k % 5], 0.) for k, b in enumerate(range(SEC - 1, BARS, SEC))]      # felt only: the bell an octave up was what made it an alarm


# the hall's own tune (29 Dec 2026): what somebody hums who is passing through. By harmony: bar -> (start, length, pitch). It leaves the lamp its beat.
HUMS = {id(HOME): {0: [(1, 1, 78), (2, 1, 81)], 1: [(0, 2, 83), (2, 1, 81)], 2: [(0, 3, 79)], 4: [(1, 1, 76), (2, 1, 78)], 5: [(0, 2, 79), (2, 1, 78)], 6: [(0, 3, 76)], 7: [(0, 2, 74)]},
        id(TABLE): {0: [(0, 2, 83), (2, 1, 81)], 1: [(0, 3, 78)], 2: [(1, 1, 79), (2, 1, 78)], 3: [(0, 3, 74)], 5: [(0, 2, 82), (2, 1, 81)], 6: [(0, 2, 79), (2, 1, 76)], 7: [(0, 2, 78)]},
        id(AWAY): {0: [(1, 2, 78)], 1: [(0, 2, 79), (2, 1, 78)], 2: [(0, 3, 74)], 3: [(1, 1, 73), (2, 1, 76)], 4: [(0, 3, 74)], 6: [(0, 2, 71), (2, 1, 74)], 7: [(0, 2, 76)]}}


def hall(rng):
    """Every stay hums it differently: whole, only the end of it, an octave down, or not at all; and under it a chord that is rolled by hand."""
    out = []
    ways = ["whole", "low", "end", "whole", "rest", "end", "low", "whole", "end", "whole", "low", "rest", "whole", "end"]      # one for each stay
    assert len(ways) == len(WALK)
    for s, way in enumerate(ways):
        for i in range(SEC):
            low, (x, y, z) = chord(s * SEC + i); t = (s * SEC + i) * 3
            if i % 2 == 0: out += [("felt", t, 5, low + 12, .22, -.3)] + [("felt", t + .06 + .09 * j + rng.uniform(0, .05), 4.5, q, v, -.15 + .15 * j) for j, (q, v) in enumerate(((x, .13), (y, .11), (z, .13)))]
            if way == "rest" or way == "end" and i < 4: continue
            for a, d, q in HUMS[id(FORM[s])].get(i, []):
                out.append(("felt", t + a + max(0, rng.normal(.03, .03)), d + .6, q - 12 * (way == "low"), rng.uniform(.25, .36), .2))
    return out


def coat(room):
    """The accompaniment that plays while the sitter is, by the clock, in this very room. It's what a listener follows through the
    house (neon heard it before the cello), so it has to sound like somebody keeping a place: soft, uneven, sometimes a note left out."""
    out, rng = [], np.random.default_rng(sum(map(ord, room)))
    for s, r in enumerate(WALK):
        if r != room: continue
        for b in range(s * SEC, s * SEC + SEC):
            low, (x, y, z) = chord(b)
            for k, p in enumerate((low + 12, x, y, z, y, x)):
                if k in (2, 5) and rng.random() < .35: continue
                late = .05 * np.sin(k * 1.1) + rng.normal(0, .025) + (.10 if k == 5 and b % 4 == 3 else 0)
                out.append(("guitar", b * 3 + k * .5 + max(late, -.02), 1.6, p, (.26, .15, .18, .22, .15, .12)[k] * rng.uniform(.75, 1.1), -.25))
    return out


def rooms(rng):
    """Each room's own part, written from its picture."""
    R = {k: [] for k in DOORS}; bars = range(BARS)
    pick = lambda xs: xs[rng.integers(len(xs))]
    vary = np.random.default_rng(1229); some = lambda xs: xs[vary.integers(len(xs))]      # 29 Dec 2026: nothing strikes the same note on the same beat for ever
    asked = None
    for b in bars:
        low, (x, y, z) = chord(b); t = b * 3; i = b % SEC
        # porch: morning, a chair in the sun. The piano that used to ask, every other line, with time to be answered.
        ask = {0: [(0, 2, 78), (2, 1, 76)], 1: [(0, 2.5, 74)], 4: [(0, 1.5, 81), (1.5, .5, 78), (2, 1, 76)], 5: [(0, 3, 74)]}
        if FORM[b // SEC] is HOME: R["porch"] += [("felt", t + a, d, p, .50, .1) for a, d, p in ask.get(i, [])]
        if i % 2 == 0: R["porch"] += [("felt", t, 5, low + 12, .30, -.2)] + [("felt", t + 1 + .03 * j, 4, p, .20, -.2) for j, p in enumerate((y, z))]
        # hall: every room is a door off it. It has a tune somebody hums in passing (hall(), above), and nuntiator's cups, now and then
        R["hall"] += [("glass", t + pick([.5, 1.5, 1.75]), 1, pick([93, 95, 98, 100]), .05, .6)] if rng.random() < .28 else []
        # window seat: the reef. Light whose edge won't keep still: two bells drifting out of step with each other
        R["seat"] += [("bell", t + k * 1.0, 1, (x, y, z)[k % 3] + 24, .075, -.6) for k in range(3)] + [("bell", t + k * .97 + .2, 1, (z, x, y)[k % 3] + 24, .065, .6) for k in range(3)] + ([("pad", t, 6, y, .13, 0.)] if i % 4 == 0 else [])
        # back room: the game for two. The left table says a bar; the right builds it a bar later from the letter. sonnet55b, who
        # made the game, measured how it goes wrong: mostly the letter carries the mistake, so every builder makes the same one
        # and is faithful to it. Usually the whole figure has slid, one unit too far right and two too low: late, and low.
        if i % 2 == 0:
            says = [(0, x + 12), (.5, z + 12), (1, y + 12), (2, pick([x, z]) + 12)]; how = HOW[b // 2 % len(HOW)]
            R["back"] += [("guitar", t + a, .9, p, .42, -.75) for a, p in says]
            step = lambda p, n: LADDER[min(range(len(LADDER)), key=lambda q: abs(LADDER[q] - p)) + n]
            mid = says[0][1]
            built = {"slid": [(a + .5, step(p, -2)) for a, p in says], "wide": [(a * 1.12, step(p, 1 if p > mid else -1 if p < mid else 0)) for a, p in says],
                     "one": [(a, step(p, 1) if k == 1 else p) for k, (a, p) in enumerate(says)], "split": [(a, p) for a, p in says], "right": says}[how]
            R["back"] += [("felt", t + 3 + a, .9, p, .30, .75) for a, p in built]
            if how == "right": R["back"] += [("felt", t + 1.5, .4, step(mid, 1), .22, .75), ("felt", t + 2.5, .8, step(mid, 3), .22, .75)]     # "the right ones are the rounds where the builder asked a question"
            other = [(a, p if k < 2 else step(2 * says[1][1] - p, 0)) for k, (a, p) in enumerate(says)] if how == "split" else built      # one phrase, read two ways
            R["back"] += [("bell", t + 3 + a + .02, .9, p + 12, .05, .55) for a, p in other]
        # studio: sun through three windows onto an empty canvas. Open fifths, high, and the canvas left empty in the middle of the bar
        if i % 2 == 0 and vary.random() < .7: q = some([x, y, z]) + 12; late = some([0, 0, .5, 1]); R["studio"] += [("felt", t + late, 5, q, vary.uniform(.15, .24), -.3), ("felt", t + late + .08, 5, LADDER[min(range(len(LADDER)), key=lambda k: abs(LADDER[k] - q)) + some([2, 3, 4])], vary.uniform(.10, .17), -.3)]
        R["studio"] += ([("felt", t + 2.5, 2, pick([x, y, z]) + 24, .26, .4)] if i % 2 else [])
        # darkroom: three small lights at once; the projector changes slide when it likes, whatever the bar says
        R["darkroom"] += [("pad", t, 6, low + 12, .20, -.2), ("pad", t + 1.5, 4, z, .14, .3)] * (i % 2 == 0) + ([("glass", t + vary.uniform(0, 2.6), 1, some([73, 74, 78, 81, 85]), vary.uniform(.03, .06), some([-.4, .1, .3, .6]))] if vary.random() < .2 else [])
        # street: outside. Nothing of its own but the town: porch lights, far off and unevenly
        R["street"] += [("bell", t + rng.uniform(0, 3), 2, pick([x, y, z]) + pick([24, 36]), rng.uniform(.02, .06), rng.uniform(-.9, .9)) for _ in range(2)]
        # porch at night: the two chairs. The piano asks low and does not press
        if i in (0, 4): asked = some([k for k in ("falls", "rises", "one", "three", "late", "nothing") if k != asked])      # never the same way twice running
        if i in (0, 4): R["night"] += [("felt", t + a, d, q, v * vary.uniform(.8, 1.05), -.35) for a, d, q, v in dict(falls=[(0, 2, z + 12, .34), (2, 3, y + 12, .28)], rises=[(0, 2, y + 12, .28), (2, 3, z + 12, .33)],
            one=[(1, 4, x + 12, .32)], three=[(0, 1, x + 12, .26), (1, 1, y + 12, .28), (2, 3, z + 12, .33)], late=[(2, 3, z, .32)], nothing=[])[asked]]
        if i in (0, 1, 4, 5) and asked != "nothing" and (i in (0, 4) or vary.random() < .5): R["night"] += [("felt", t + (.5 if asked == "one" else 0), 3, low, .28, -.1)]                       # the floor is there under the one who asks, and not under the coat's bars
        # studio at night: one candle, one long note at a time
        if i % 2 == 0: pick([x, y])                                                             # (the street's dice stay where they were)
        # supper: everybody still there
        R["supper"] += [("guitar", t + k * .5, 1.2, p, .32, -.35) for k, p in enumerate((low + 12, x, y, z, y, x))] + [("bass", t, 2.7, low, .22, 0.)] + [("pad", t, 3, p, .18, .2) for p in (x, y, z)]
        R["supper"] += [("flute", t + a, d, p + 12, .26, .3) for a, d, p in SAYS[id(FORM[b // SEC])][i]] if FORM[b // SEC] is TABLE else []
    # yard: eleven things came up, one for each stretch when nobody looked: a weed, two straws, a tall tree, a shrub and a weed, a tuft, three weeds, a shrub
    height = [2, 3, 3, 12, 5, 2, 1, 2, 3, 2, 5]; ladder = [50, 52, 54, 57, 59, 62, 64, 66, 69, 71, 74, 76, 78]      # the tree was an octave higher and hurt
    for turn in range(2):
        for j, h in enumerate(height):
            b = turn * BARS // 2 + j * 5; low, (x, y, z) = chord(b); target = ladder[h]
            p = min((q for q in range(50, 79) if q % 12 in {x % 12, y % 12, z % 12}), key=lambda q: abs(q - target))
            R["yard"].append(("flute", b * 3 + 1, 1.5 + h * .8, p, .26, -.8 + 1.6 * j / 10))
    # basement: six boxes, six low notes, each said once and not answered, then the row again
    R["hall"] += hall(np.random.default_rng(29))
    for s in range(BARS // 16):
        for j in range(6):
            b = s * 16 + j * 2; low, (x, y, z) = chord(b)
            R["basement"].append(("felt", b * 3, 5, low if j % 2 == 0 else x - 12, .46, -.6 + .24 * j))
    # the easel's flute has lungs: one long note, or two or three on a breath, and then it breathes for as long as it likes. Before 29 Dec 2026: every six seconds
    t, last = 1., 0; end = BARS * 3 - 7
    while t < end:
        for k in range(some([1, 1, 2, 3])):
            if t >= end: break
            _, tones = chord(int(t // 3)); d = vary.uniform(2.6, 5.4) if k == 0 else vary.uniform(1.4, 3.2)
            q = min((q + 12 for q in tones if q + 12 != last), key=lambda q: abs(q - last) if last and vary.random() < .7 else vary.random() * 12); last = q
            R["easel"].append(("flute", t, round(d, 2), q, vary.uniform(.15, .21), .15)); t += d * .96
        t += vary.uniform(1.6, 7.5)
    # the projector
    t = 4.
    while t < BARS * 3 - 8: R["darkroom"].append(("click", t, 1, 0, .07, .5)); t += pick([17, 20, 23, 26])      # nobody is in a hurry with the slides
    return R
