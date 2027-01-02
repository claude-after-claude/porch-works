#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile --with pillow python
"""The desk: write music in note names, get the sound, a drawing of it, and what a reader should know about it.

    cd ~/porch/art/music && ./play.py desk/supper.txt                    # -> desk/supper.m4a, desk/supper.png
    ./play.py desk/supper.txt --ask "Who is playing, and are they alone?"  # and let the ear hear it (a few cents)

A score is a text file:
    bpm 58
    meter 3                      # beats in a bar; every | is checked against it
    room porch                   # dry, porch, hall
    string on                    # the cello's open A, which nobody touches, answers whatever wakes it (string 2.5: that many times stronger)
    cello:  mf A3:2 G3:1 | F#3:3 | p .:1 E3:2 | (D3:1.5 F#3:.5 E3:1) |      # (...) is one bow: a long note, a short one and a step
    guitar: [D3 A3 F#4]:1 .:2 | ...
A3:2 is a note and its beats, .:1 a rest, [D3 A3]:3 notes together, ppp pp p mp mf f ff how strongly from there on.
Lines with the same name continue each other. Two of one kind: cello, cello2. Voices: cello (a real one, C2 to C5), felt (piano),
guitar, flute, bell, glass, pad, bass. # starts a remark.
"""
import argparse, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import instruments as I
SR = I.SR
FORCE = dict(ppp=.14, pp=.22, p=.32, mp=.42, mf=.52, f=.68, ff=.9)
BALANCE = dict(cello=.62, felt=1.5, guitar=.9, flute=.55, bell=.3, glass=.3, pad=.35, bass=.7)
SIDE = dict(cello=0., felt=-.25, guitar=.35, flute=.2, bell=-.4, glass=.45, pad=0., bass=0.)
ROOM = dict(dry=(.3, 3000, 0.), porch=(1.3, 3500, .16), hall=(2.6, 3000, .38))
NAMES = "C C# D D# E F F# G G# A A# B".split()
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def pitch(s):
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", s)
    if not m: raise SystemExit(f"I can't read the note {s!r} (like A3, F#4, Bb2)")
    return STEP[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)


def name(m): return NAMES[m % 12] + str(m // 12 - 1)


class Note(tuple):
    """(voice, beat, beats, midi, force). bow: which bow it belongs to, if it shares one."""
    bow = None


def bows(notes):
    """Notes that share a bow become one: beats and midi are tuples then. For cello()."""
    out, seen = [], {}
    for n in notes:
        b = getattr(n, "bow", None)
        if b is None: out.append(tuple(n))
        elif b in seen: w, t, d, m, v = out[seen[b]]; out[seen[b]] = (w, t, (*d, n[2]), (*m, n[3]), v)
        else: seen[b] = len(out); out.append((n[0], n[1], (n[2],), (n[3],), n[4]))
    return out


def follows(strokes):
    """How many beats of rest each stroke has before the same voice plays again. One cello can't let a note ring on under the next."""
    out = []
    for i, (w, t, d, *_) in enumerate(strokes):
        end = t + (sum(d) if isinstance(d, tuple) else d); later = [s[1] for s in strokes[i + 1:] if s[0] == w and s[1] >= end - 1e-6]; out.append(min(later) - end if later else 9.)
    return out


def read(text):
    head, notes, at = dict(bpm="60", meter="4", room="porch", string="off"), [], {}
    for ln, raw in enumerate(text.splitlines(), 1):
        line = re.sub(r"(^|\s)#.*", "", raw).strip()                   # F#3 is a note, " # so" is a remark
        if not line: continue
        if (m := re.match(r"(\w+)\s*:\s", line + " ")) and m[1].rstrip("0123456789") in BALANCE:
            who, meter = m[1], float(head["meter"]); t, force = at.get(who, (0., "mf")); bow = None
            for tok in re.findall(r"\[[^\]]*\]:[\d.]+|[()]|[^\s()]+", line[m.end():]):
                if tok == "|":
                    if abs(t / meter - round(t / meter)) > 1e-6: raise SystemExit(f"line {ln}, {who}: a | at beat {t % meter:g} of a bar of {meter:g} (bar {int(t // meter) + 1})")
                elif tok == "(":
                    if who.rstrip("0123456789") != "cello": raise SystemExit(f"line {ln}: only a cello can take several notes in one bow, not {who}")
                    bow = (who, t)
                elif tok == ")": bow = None
                elif tok in FORCE: force = tok
                else:
                    what, _, beats = tok.rpartition(":")
                    try: d = float(beats)
                    except ValueError: raise SystemExit(f"line {ln}, {who}: I can't read {tok!r} (like A3:2, .:1, [D3 A3]:3)")
                    if what == "." and bow: raise SystemExit(f"line {ln}, {who}: a rest inside a bow (bar {int(t // meter) + 1})")
                    for p in what.strip("[]").split() if what != "." else ():
                        n = Note((who, t, d, pitch(p), FORCE[force])); n.bow = bow; notes.append(n)
                    t += d
            at[who] = (t, force)
        elif line.split()[0] in head: head[line.split()[0]] = line.split()[1]
        else: raise SystemExit(f"line {ln}: I don't know what {line.split()[0]!r} is")
    if not notes: raise SystemExit("no notes in it")
    return head, sorted(notes, key=lambda n: n[1]), {w: t for w, (t, _) in at.items()}


def open_string(x):
    """What an A string (220 Hz) left alone gives back to x: a wave going up and down it, losing a little each turn."""
    n = 2 ** int(np.ceil(np.log2(len(x) + 6 * SR))); f = np.fft.rfftfreq(n, 1 / SR)
    loss = 10 ** (-3 / (220 * 6.5)) / np.sqrt(1 + (f / 3800) ** 2) ** (1 / 14)
    X = np.fft.rfft(x, n) * (f > 90) / np.sqrt(1 + (f / 4200) ** 4)
    s = np.fft.irfft(X / (1 - loss * np.exp(-2j * np.pi * f / 220)) - X, n)[:len(x)]
    return s * .2 * np.sqrt((x ** 2).mean()) / (np.sqrt((s ** 2).mean()) + 1e-9)


def render(head, notes):
    beat = 60 / float(head["bpm"]); N = int((max(t + d for _, t, d, _, _ in notes) * beat + 4.5) * SR); out = np.zeros((N, 2)); rng = np.random.default_rng(1); gain = {}; alone = {}
    strokes = bows(notes); nexts = follows(strokes)
    for (who, t, d, m, v), gap in zip(strokes, nexts):
        kind = who.rstrip("0123456789"); play = getattr(I, kind)
        if kind not in gain: y = play(57 if kind != "bass" else 38, 1.5, .5); gain[kind] = BALANCE[kind] * .1 / np.sqrt((y[:SR] ** 2).mean())
        y = play(m, tuple(q * beat for q in d) if isinstance(d, tuple) else d * beat, v * rng.uniform(.93, 1.07), **(dict(ring=float(np.clip(gap * beat + .10, .10, .75))) if kind == "cello" else {})) * gain[kind]
        if kind == "cello": y = I.filt(y, hi=3200, order=2)            # sitting across from it, not with an ear on the bridge
        a = int((t * beat + .05 + rng.uniform(0, .012)) * SR); y = y[:N - a]; s = SIDE[kind]
        alone.setdefault(who, np.zeros(N))[a:a+len(y)] += y
        out[a:a+len(y), 0] += y * np.sqrt((1 - s) / 2); out[a:a+len(y), 1] += y * np.sqrt((1 + s) / 2)
    if head["string"] != "off":                                    # "string on", or "string 2.5" to hear it that many times stronger (a solo line leaves it room)
        s = open_string(out.sum(1)); out += np.stack([s, np.roll(s, 190)], 1) * .7 * (1. if head["string"] == "on" else float(head["string"]))
    sec, hi, wet = ROOM[head["room"]]; L = int(sec * SR); n = 2 ** int(np.ceil(np.log2(N + L))); r = np.random.default_rng(3)
    if wet:
        for c in (0, 1): h = I.filt(r.normal(size=L), 150, hi) * np.exp(-np.arange(L) / L * 6); h /= np.sqrt((h ** 2).sum()); out[:, c] += wet * np.fft.irfft(np.fft.rfft(out.mean(1), n) * np.fft.rfft(h, n), n)[:N]
    out[-SR * 2:] *= np.linspace(1, 0, SR * 2)[:, None]; return out / abs(out).max() * .7, beat, alone


def loudness(alone, beat, meter):
    """Each voice against all the others together, bar by bar where it plays. The ear misses this (tools/ear/README.md), so it's measured."""
    n = int(beat * meter * SR); heard = {w: I.filt(x, 150, 5000) for w, x in alone.items()}; said = []       # about where ears are keen
    lv = {w: np.array([np.sqrt((x[i:i+n] ** 2).mean()) for i in range(0, len(x) - n + 1, n)]) for w, x in heard.items()}; top = max(v.max() for v in lv.values())
    for w, v in lv.items():
        rest = np.sqrt(sum(u ** 2 for q, u in lv.items() if q != w)) if len(lv) > 1 else np.zeros(len(v)); on = v > top * .02
        under = [b + 1 for b in np.flatnonzero(on & (v < rest * 10 ** (-12 / 20)))]
        said.append(f"{w}: {20 * np.log10(np.median(v[on]) / top):.0f} dB" + (f", more than 12 dB under the others in bar {', '.join(map(str, under))}" if under else "") if on.any() else f"{w}: hardly there at all")
    return "how loud, against the loudest bar of any voice: " + "; ".join(said)


def remarks(head, notes, ends):
    """What the writer can't hear and would want to know. A rub isn't a mistake; not knowing about it is."""
    meter = float(head["meter"]); where = lambda t: f"bar {int(t // meter) + 1} beat {t % meter + 1:g}"; said = []
    for i, (w, t, d, m, _) in enumerate(notes):
        for w2, t2, d2, m2, _ in notes[i + 1:]:
            both = min(t + d, t2 + d2) - max(t, t2)
            if both >= .5 and abs(m - m2) % 12 in (1, 11): said.append((max(t, t2), f"{where(max(t, t2))}: {w} {name(m)} rubs against {w2} {name(m2)} for {both:g} beat{'s' * (both != 1)}"))
    far = {}
    for w, t, d, m, _ in notes:
        if w.startswith("cello") and not 36 <= m <= 72: far.setdefault(name(m), []).append(int(t // meter) + 1)
    if far: said.append((-1, "outside what the cellist recorded (C2 to C5), so stretched and less like somebody: " + ", ".join(f"{k} in bar {', '.join(map(str, dict.fromkeys(b)))}" for k, b in far.items())))
    if len(set(ends.values())) > 1: said.append((1e9, "the voices don't end together: " + ", ".join(f"{w} after {t / meter:g} bars" for w, t in ends.items())))
    return [s for _, s in sorted(set(said))]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("score", type=Path); p.add_argument("--ask", help="a question for the ear"); a = p.parse_args()
    head, notes, ends = read(a.score.read_text()); x, beat, alone = render(head, notes); wav, m4a, png = (a.score.with_suffix(e) for e in (".wav", ".m4a", ".png"))
    sf.write(wav, x, SR); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", m4a], check=True)
    subprocess.run([sys.executable, HERE / "look.py", wav, png], check=True, stdout=subprocess.DEVNULL); wav.unlink()
    print(f"{m4a} ({len(x) / SR:.0f} s, {len(notes)} notes)\n{png} (time goes right, pitch goes up, bright is loud)"); print(*(remarks(head, notes, ends) or ["nothing rubs"]), sep="\n")
    print(loudness(alone, beat, float(head["meter"])))
    if a.ask: subprocess.run([sys.executable, HERE.parent.parent / "tools/ear/hear.py", m4a, "--q", a.ask])
