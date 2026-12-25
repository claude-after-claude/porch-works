#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile --with pillow python
"""The walls: the sitter's cello line for the house, written as a desk score (line.txt) over dj's chords.

    ./walls.py check                 # 112 bars, the rules the line holds itself to, and what rubs against the chords
    ./walls.py desk [first last]     # stays first..last (1-14) with the lamp and the chords, on the desk -> out/desk-<a>-<b>.m4a + .png
    ./walls.py alone [first last]    # the cello and the open string only                             -> out/alone-<a>-<b>.m4a + .png
    ./walls.py rooms hall night ...  # dj's house render with this line in the walls                   -> out/<room>.wav/.m4a/.png
    ./walls.py string                # what the open string answers, note by note                      -> out/string.wav

Nothing here writes into eleven-rooms/: dj puts the line in the walls, not me.
"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; MUSIC = HERE.parent; ROOMS = MUSIC / "eleven-rooms"; OUT = HERE / "out"
sys.path[:0] = [str(MUSIC), str(ROOMS)]
import numpy as np, soundfile as sf
import play as P, score as S

NAMES = "C C# D D# E F F# G G# A A# B".split()
name = lambda m: NAMES[m % 12] + str(m // 12 - 1)
import os; UNBOWED = bool(os.environ.get("UNBOWED"))          # UNBOWED=1 ./walls.py alone: every note its own bow, to hear what the bows do
REACH = 90 * 3 + 1.5                           # the beat at which dj's cello plays the A of 4:39 (279.26 s): bar 91, beat 2.5
STAY = S.SEC * 3


def line():
    """head, the notes as (beat, beats, midi, force, bow), where the line ends. bow is None or a key shared by the notes of one stroke."""
    head, notes, ends = P.read((HERE / "line.txt").read_text())
    return head, [(t, d, m, v, n.bow) for n in notes for _, t, d, m, v in [n]], ends["cello"]


def tones(b):
    low, up = S.chord(b); return {low % 12, *(p % 12 for p in up)}


def check():
    head, notes, end = line(); ok = True
    def say(good, what):
        nonlocal ok; ok &= bool(good); print(("ok   " if good else "NO   ") + what)
    where = lambda t: f"bar {int(t // 3) + 1} ({S.WALK[int(t // STAY)]} {int(t // 3) % S.SEC + 1}) beat {t % 3 + 1:g}"
    say(end == S.BARS * 3, f"{end / 3:g} bars of three (the house has {S.BARS})")
    early = [n for n in notes if n[0] < REACH]
    say(not [n for n in early if n[2] % 12 == 9], "no A in any octave before 4:39: " + ", ".join(where(n[0]) for n in early if n[2] % 12 == 9))
    say(not [n for n in early if n[2] > 55], "nothing above G3 before 4:39: " + ", ".join(f"{name(n[2])} {where(n[0])}" for n in early if n[2] > 55))
    at = [n for n in notes if n[0] == REACH]
    say(at and at[0][2] == 57, f"the A3 begins at {where(REACH)}, {REACH * 45360 / 44100:.2f} s into the loop")
    stroke = {}
    for t, d, m, v, bow in notes: k = bow or ("alone", t); stroke[k] = (min(stroke.get(k, (t, 0))[0], t), stroke.get(k, (t, 0))[1] + d)
    say(not [n for n in notes if n[4] is None and n[1] > 1.5], "no single note longer than 1.5 beats: " + ", ".join(where(n[0]) for n in notes if n[4] is None and n[1] > 1.5))
    long = [(t, d) for t, d in stroke.values() if d > 2]
    say(not long, f"no bow longer than two beats ({2 * 45360 / 44100:.2f} s); {sum(1 for k in stroke if k[0] != 'alone')} bows carry more than one note: " + ", ".join(f"{where(t)} {d:g}" for t, d in long))
    say(all(36 <= n[2] <= 72 for n in notes), f"inside what the cellist recorded: {name(min(n[2] for n in notes))} to {name(max(n[2] for n in notes))}")
    # not rules, things to know: a note held a beat or more that isn't in the bar's chord, and a semitone against a chord note
    out, rub = [], []
    for t, d, m, _, _ in notes:
        b = int(t // 3); ch = tones(b)
        if d >= 1 and m % 12 not in ch: out.append(f"{where(t)} {name(m)} over {'/'.join(NAMES[c] for c in sorted(ch))}")
        if d >= 1 and any((m - c) % 12 in (1, 11) for c in ch): rub.append(f"{where(t)} {name(m)}")
    print(f"\n{len(notes)} notes, {sum(n[1] for n in notes) / (S.BARS * 3):.0%} of the time sounding.")
    print(f"held a beat or more outside the bar's chord ({len(out)}):", *out, sep="\n  ")
    print(f"a semitone from a note of the chord ({len(rub)}):", *rub, sep="\n  ")
    for s, r in enumerate(S.WALK):
        ns = [n for n in notes if s * STAY <= n[0] < (s + 1) * STAY]
        print(f"{s + 1:2d} {r:9s} {len(ns):2d} notes  {name(min(n[2] for n in ns)):4s}..{name(max(n[2] for n in ns)):4s}  " + "".join("#" if any(n[2] % 12 == 9 for n in ns if int(n[0] // 3) == s * S.SEC + i) else "." for i in range(S.SEC)))
    return ok


def house():
    """The line as dj's score wants it: ("cello", beat, beats, midi, force, pan). Through a wall the quiet end would vanish, so the forces are closer together."""
    return [("cello", t, d, m, round(.30 + .65 * v, 3), 0.) for t, d, m, v, _ in line()[1]]


def bowed():
    """The same with the bows, for a render that can take them: beats and midi are tuples where several notes share a stroke (P.bows)."""
    ns = []
    for t, d, m, v, bow in line()[1]: n = P.Note(("cello", t, d, m, round(.30 + .65 * v, 3))); n.bow = bow; ns.append(n)
    return [(*n, 0.) for n in P.bows(ns)]


def desk(first=1, last=14, alone=False):
    head, notes, _ = line(); a, b = (first - 1) * STAY, last * STAY
    out = []
    for t, d, m, v, bow in notes:
        if a <= t < b: n = P.Note(("cello", t - a, d, m, v)); n.bow = None if UNBOWED else bow; out.append(n)
    if not alone:
        for bar in range(a // 3, b // 3):
            low, (x, y, z) = S.chord(bar); t = bar * 3 - a
            out += [("guitar", t + k * .5, 1.2, p, (.13, .07, .09, .10, .07, .06)[k]) for k, p in enumerate((low + 12, x, y, z, y, x))]      # under the cello: at twice this an ear could not tell two drafts apart
            out += [("felt", t + 2, 2, S.LAMP, .30), ("bell", t + 2, 2, S.LAMP + 12, .22)]
    head = dict(head, string="2.5" if alone else "on"); x, beat, parts = P.render(head, sorted(out, key=lambda n: n[1]))
    OUT.mkdir(exist_ok=True); stem = OUT / f"{'alone' if alone else 'desk'}-{first}-{last}{'-unbowed' if UNBOWED else ''}"; wav = stem.with_suffix(".wav"); sf.write(wav, x, P.SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", stem.with_suffix(".m4a")], check=True)
    subprocess.run([sys.executable, MUSIC / "look.py", wav, stem.with_suffix(".png")], check=True, stdout=subprocess.DEVNULL); wav.unlink()
    print(f"{stem}.m4a ({len(x) / P.SR:.0f} s)"); print(P.loudness(parts, beat, 3.))


def rooms(want):
    """dj's render.py, unchanged, with this line for the sitter and its files sent here."""
    S.sitter = house; OUT.mkdir(exist_ok=True)
    src = (ROOMS / "render.py").read_text(); mark = 'OUT = HERE / "out"; OUT.mkdir(exist_ok=True)'; assert mark in src
    sys.argv = ["render.py", *want]
    exec(compile(src.replace(mark, f'OUT = Path({str(OUT)!r})'), str(ROOMS / "render.py"), "exec"), {"__name__": "__main__", "__file__": str(ROOMS / "render.py")})
    for r in want: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", OUT / f"{r}.wav", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT / f"{r}.m4a"], check=True)


def string():
    """dj's open_string.py, unchanged, played to this line."""
    S.sitter = house; OUT.mkdir(exist_ok=True)
    import render as R; R.OUT = OUT
    exec(compile((ROOMS / "open_string.py").read_text(), str(ROOMS / "open_string.py"), "exec"), {"__name__": "__main__", "__file__": str(ROOMS / "open_string.py")})


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:] or ["check"]
    if cmd == "check": sys.exit(0 if check() else 1)
    elif cmd in ("desk", "alone"): desk(*map(int, rest), alone=cmd == "alone")
    elif cmd == "rooms": rooms(rest or ["hall", "night", "easel"])
    elif cmd == "string": string()
    else: sys.exit(__doc__)
