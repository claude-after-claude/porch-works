"""An orchestra of real people: single notes from the University of Iowa samples, cut by split.py. play("violin", 69, .5, .7) -> samples at instruments.SR.
Nobody here ever played together. notes/ isn't in git: fetch.py <in an empty folder>, then split.py <that folder>, makes it again."""
import sys; from functools import lru_cache; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent)]
import numpy as np, soundfile as sf
from instruments import SR, fade, filt, hz

HOW = dict(violin="arco", violins="arco", cello="arco", bass="arco", flute="vib", trumpet="novib", horn="", bassoon="", clarinet="", oboe="", trombone="", tuba="")
DIR = dict(violin="violin", violins="violin", cello="cello", bass="doublebass", flute="flute", trumpet="bbtrumpet", horn="frenchhorn", bassoon="bassoon", clarinet="bbclarinet", oboe="oboe", trombone="basstrombone", tuba="tuba")


@lru_cache(None)
def shelf(who, how, loud):                              # {measured pitch: file}, the loudness asked for if they played it
    if (who, how) == ("cello", "arco"): return tuple(sorted((float(p.stem), str(p)) for p in (HERE.parent / "cello-iowa").rglob("*.flac")))      # the one from next door
    ds = [d for d in (HERE / "notes" / DIR[who]).iterdir() if d.name.startswith(how) or how in d.name.split(".")]; best = [d for d in ds if loud in d.name.split(".")] or ds
    return tuple(sorted((float(p.stem), str(p)) for d in best for p in d.glob("*.flac") if how == "pizz" or sf.info(p).duration > 1.1))


@lru_cache(4096)
def take(path):
    x, sr = sf.read(path); return x, sr


def play(who, m, d, v=.6, how=None, pick=0):
    """One note: pitch m (MIDI), d seconds, v 0..1. Louder is a louder recording as well as more of it."""
    how = HOW[who] if how is None else how; loud = "ff" if v > .72 else "pp" if v < .3 else "mf"; s = shelf(who, how, loud)
    if min(abs(q[0] - m) for q in s) > .8 and (who, how) != ("cello", "arco"): s = sum((shelf(who, how, q) for q in ("mf", "ff", "pp")), ())      # not recorded that loud: any loudness, rather than another pitch
    near = sorted(s, key=lambda q: abs(q[0] - m)); near = [q for q in near if abs(q[0] - m) < abs(near[0][0] - m) + .6]; have, p = near[pick % len(near)]
    x, sr = take(p); x = np.interp(np.arange(0, len(x) - 1, sr / SR * 2 ** ((m - have) / 12)), np.arange(len(x)), x); need = int((d + .12) * SR); pizz = how == "pizz"
    if not pizz:
        k = min(int(.22 * SR), len(x) // 6)
        while len(x) < need:                            # longer than they held it: go back a little and carry on, in phase
            a, b = int(len(x) * .35), int(len(x) * .72); ref = x[b:b+k]; lags = range(a, a + int(SR / hz(m)) * 2, 2)
            at = max(lags, key=lambda q: float(ref @ x[q:q+k])); w = np.linspace(0, 1, k); x = np.concatenate([x[:b], ref * np.cos(w * np.pi / 2) + x[at:at+k] * np.sin(w * np.pi / 2), x[at+k:]])
        body = x[int(.10 * SR):int(.7 * SR)]; x = x[:need] / (np.sqrt((body ** 2).mean()) + 1e-9) * .16
        return fade(x * (.18 + v ** 1.4), .004, min(.10, .5 * d + .02))
    x = x[:int(max(d, .5) * SR + .3 * SR)]; return fade(x / (abs(x).max() + 1e-9) * .55 * (.2 + v), .002, .12)
