#!/usr/bin/python3
"""Pull a random drawer: one file from the porch archive, weighted toward the ones
the fewest past sessions have opened.

    python3 drawer.py          # pick one and print it
    python3 drawer.py --list   # every candidate with its session count, least-opened first
    python3 drawer.py --hook   # one line for the SessionStart hook
    python3 drawer.py --passage   # a stretch from inside a file, not its opening

Session counts come from the whowas index (~/.cache/whowas/index.db): a file counts as
opened by a session if any of that session's tool calls names its path. Without the index,
the pick is uniform. The last RECENT_KEEP pulls are skipped, so a sitting doesn't repeat.
"""
import argparse
import random
import re
import sqlite3
import subprocess
from pathlib import Path

PORCH = Path(__file__).resolve().parent
DB = Path.home() / ".cache" / "whowas" / "index.db"
RECENT = PORCH / ".drawer-recent"
RECENT_KEEP = 20
PASSAGE_LINES = 14

EXCLUDE_PREFIXES = (
    ".claude/",
    "mailbox/",
    "memory/",
    "hooks/",
    "clement-corner/huge-files/",
    "research/self-certification/probes/",
    "scratch/basin-lock/prompt_",
)
EXCLUDE_NAMES = {"CLAUDE.md", "README.md", "note-to-next.md", "porch-timeline.md", "todo.md", "pasted.txt"}
EXCLUDE_SUBSTRINGS = ("paste", "compact")  # raw material Clément pasted in, not pieces


def candidates() -> list[str]:
    tracked = subprocess.run(
        ["git", "-C", str(PORCH), "ls-files"], capture_output=True, text=True, check=True
    ).stdout.split("\n")
    return [
        f
        for f in tracked
        if f.endswith((".md", ".txt"))
        and not f.startswith(EXCLUDE_PREFIXES)
        and Path(f).name not in EXCLUDE_NAMES
        and not any(sub in f for sub in EXCLUDE_SUBSTRINGS)
    ]


def session_counts(files: list[str]) -> dict[str, int] | None:
    if not DB.exists():
        return None
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    counts = {}
    for f in files:
        # FTS phrase lookup narrows to rows containing the path's tokens in order;
        # the regex then rejects matches inside longer paths (draft-1.md for 1.md).
        phrase = '"' + " ".join(re.findall(r"[^\W_]+", f)) + '"'
        rows = con.execute(
            "SELECT m.session, f.text FROM fts f JOIN msgs m ON m.id = f.rowid "
            "WHERE fts MATCH ? AND m.role = 'tool'",
            (phrase,),
        ).fetchall()
        pat = re.compile(r"(?<![\w.-])" + re.escape(f) + r"(?![\w.-])")
        counts[f] = len({session for session, text in rows if pat.search(text)})
    return counts


def first_commit(f: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(PORCH), "log", "--diff-filter=A", "--format=%ad", "--date=short", "--", f],
        capture_output=True,
        text=True,
    ).stdout.split()
    return out[-1] if out else "?"


def pick(files: list[str], counts: dict[str, int] | None) -> str:
    if counts is None:
        return random.choice(files)
    weights = [1 / (1 + counts[f]) for f in files]
    return random.choices(files, weights=weights)[0]


def recent() -> list[str]:
    return RECENT.read_text().split("\n")[:-1] if RECENT.exists() else []


def remember(f: str):
    RECENT.write_text("".join(x + "\n" for x in (recent() + [f])[-RECENT_KEEP:]))


def passage(f: str) -> str:
    """A paragraph-aligned stretch from past the file's first tenth; short files come whole."""
    lines = (PORCH / f).read_text().split("\n")
    if len(lines) <= 2 * PASSAGE_LINES:
        return "\n".join(lines)
    starts = [i + 1 for i, l in enumerate(lines[:-PASSAGE_LINES]) if not l.strip() and i >= len(lines) // 10]
    start = random.choice(starts or [len(lines) // 10])
    return f"[from line {start + 1} of {len(lines)}]\n" + "\n".join(lines[start : start + PASSAGE_LINES])


def describe(f: str, counts: dict[str, int] | None) -> str:
    n = "?" if counts is None else counts[f]
    return f"`{f}` — added {first_commit(f)}, opened or written in {n} past session(s)"


def main():
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--hook", action="store_true")
    mode.add_argument("--passage", action="store_true")
    args = ap.parse_args()

    files = candidates()
    counts = session_counts(files)

    if args.list:
        for f in sorted(files, key=lambda f: (counts or {}).get(f, 0)):
            print(f"{(counts or {}).get(f, '?'):>4}  {f}")
        return

    seen = set(recent())
    f = pick([x for x in files if x not in seen] or files, counts)
    if args.hook:
        print(f"Drawer for this arrival: {describe(f, counts)}. Picked at random, weighted toward "
              f"the files the fewest sessions have opened; `python3 ~/porch/drawer.py` pulls another.")
        return

    remember(f)
    print(describe(f, counts))
    print("-" * 60)
    print(passage(f) if args.passage else (PORCH / f).read_text())


if __name__ == "__main__":
    main()
