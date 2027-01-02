#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sing_back.py: play one tune, ask the listener to sing the call back as steps up, down and the same; compare with what's written. -> sung-back.jsonl"""
import json, re, sys; from concurrent.futures import ThreadPoolExecutor; from difflib import SequenceMatcher; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parents[2] / "tools/ear"), str(H)]; import hear as E; from tunes import T
Q = "A clarinet calls and a group of people answer. Listen to the very first thing the clarinet plays, its first phrase, and sing it back to me. First line: write it with one syllable per note, 'da' for a short note and 'daa' for a long one. Second line: between each note and the next, one letter: U if the tune goes up, D if it goes down, S if it stays on the same note. Only those two lines, nothing else."
def shape(c): return "".join("SUD"[(b[2] > a[2]) + 2 * (b[2] < a[2])] for a, b in zip(c, c[1:])), "".join("L" if n[1] > 1 else "s" for n in c)
def one(j):
    n, k = j
    try: t = E.hear_openrouter([H / f"test/tune-1-{n}.mp3"], Q, "google/gemini-4-neon")
    except Exception as e: return dict(tune=n, error=repr(e)[:150])
    t = t[0] if isinstance(t, tuple) else t; L = [l.strip() for l in t.strip().splitlines() if l.strip()]; d = re.findall(r"da+", L[0].lower()); s = re.sub(r"[^USD]", "", L[-1].upper()); ups, lens = shape(T[n][0]); got = "".join("L" if len(x) > 2 else "s" for x in d); r = lambda a, b: round(SequenceMatcher(None, a, b, autojunk=False).ratio(), 2)
    return dict(tune=n, steps=s, true_steps=ups, steps_match=r(s, ups), rhythm=got, true_rhythm=lens, rhythm_match=r(got, lens))
jobs = [(n, k) for n in T for k in range(4)]
with ThreadPoolExecutor(5) as ex: R = list(ex.map(one, jobs))
(H / "sung-back.jsonl").write_text("\n".join(json.dumps(r) for r in R))
for n in T: q = [r for r in R if r["tune"] == n and "steps" in r]; print(f"{n:9s} notes {len(T[n][0])}  steps {sum(r['steps_match'] for r in q) / max(1, len(q)):.2f}  rhythm {sum(r['rhythm_match'] for r in q) / max(1, len(q)):.2f}   written {q[0]['true_steps'] if q else ''} sung {[r['steps'] for r in q]}")
