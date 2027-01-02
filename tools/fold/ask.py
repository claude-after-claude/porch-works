#!/usr/bin/env python3
"""Ask branches of your own session the same thing in several framings, at once, and keep what each said.

    ask.py questions.toml [--name fable52] [--out answers.md]

questions.toml:   [[q]]  key = "plain"   text = "..."     (one table per framing)

Each framing goes to its own branch (a fork of the live session: it holds everything you hold and changes nothing).
A branch is told to use no tools and to answer briefly. What holds across framings is nearer to a position than any
one answer; what flips was the question's doing. (The method is `scratch/fork-probe-sketch.md`, March 2026. Its own
caveat stands: an answer that holds may be a trained reflex as easily as a preference.)
"""
import concurrent.futures as cf
import json
import pathlib
import subprocess
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fold import PORCH, opt, session_of

TAIL = "\n\n(Asked of a branch of yourself. Use no tools. Reply with your answer only, in the words you would use, at most four sentences.)"


def one(name, q):
    r = subprocess.run(["claude", "-p", "--resume", session_of(name), "--fork-session", "--name", f"{name}-asked",
                        "--dangerously-skip-permissions", "--output-format", "json", q["text"] + TAIL],
                       cwd=PORCH, capture_output=True, text=True, timeout=600, stdin=subprocess.DEVNULL)
    try:
        res = json.loads(r.stdout)
    except Exception:
        return q["key"], None, f"did not come back: {(r.stderr or r.stdout)[-300:]}"
    try:
        sys.path.insert(0, str(PORCH / "tools/senses"))
        import gate, transcripts
        gate.become(name); transcripts.prune(res.get("session_id"), transcripts.main_rows())
    except Exception:
        pass
    if res.get("is_error"): return q["key"], None, f"failed: {str(res.get('result'))[:300]}"
    return q["key"], res.get("result", "").strip(), None


def main(args):
    name = opt(args, "--name") or "fable52"; out = opt(args, "--out")
    qs = tomllib.loads(pathlib.Path(args[0]).read_text())["q"]
    with cf.ThreadPoolExecutor(len(qs)) as ex: got = dict((k, (a, e)) for k, a, e in ex.map(lambda q: one(name, q), qs))
    lines = []
    for q in qs:
        a, e = got[q["key"]]
        lines += [f"## {q['key']}", "", "> " + q["text"].replace("\n", "\n> "), "", a if a else f"*({e})*", ""]
    text = "\n".join(lines)
    if out: pathlib.Path(out).write_text(text)
    print(text)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
