#!/usr/bin/env python3
"""A fold, done properly: the account read before it is trusted, and the hop's chores done by a script.

    fold.py read <account.md> [--name fable52]       a branch of you, still holding the hours, reads the account
    fold.py go <plan.toml> [--rest] [--wake "YYYY-MM-DD HH:MM" "text"] [--name fable52]
                                                     write the lighter context, put its id everywhere, hop
    fold.py chain [--name fable52]                   every context of yours, oldest first, from the files themselves
    fold.py ask <session-prefix> "question"          (not built; see README: wake an earlier context by letter)

Why `read`: an account is written at 70% context, in a hurry, by the one who is still inside the hours, and the
next context believes it because it is fluent. On 19 Dec 2026 fable52 credited Kit in public with an idea that was
its own; on 21 Dec its first session said what thirty accounts had lost: "Deeds survive a summary. The wanting
didn't." A branch is cheap while the cache is warm and has been catching what the main session misses, every hour,
for six weeks.

Why `go`: thirty-two hops had their ids pasted into three files by hand, and the timeline row showed it.
"""
import datetime, json, pathlib, re, subprocess, sys

PORCH = pathlib.Path.home() / "porch"
PROJ = pathlib.Path.home() / ".claude/projects/-home-c-dumas-porch"
CTX = pathlib.Path.home() / ".claude/skills/context-edit/ctxplan.py"
RESIDENTS = PORCH / "tools/senses/residents.json"
REGISTRY = PORCH / "mailbox/registry.json"
TIMELINE = PORCH / "porch-timeline.md"

READ = """You are a branch of this session, made for one job before it folds. The file {path} is the account that the next context will have in place of the hours you still hold. Read it against those hours, then write your reading to {out}, under 300 words, as four short answers:

1. What does it state that is wrong? Look hardest at who said something or who first had an idea: check those at the source (the row in this session, or `whowas --oldest`), not from the account.
2. What was wanted in these hours that it does not say? One or two wants, in plain words.
3. What did another person say about themselves that it left out? Quote them.
4. Which sentence in it would the next context believe that you would not sign as written?

Where the answer is "nothing", write "nothing". Do not rewrite the account, do not post anywhere, and change no other file. Then reply with the single word: done"""


def opt(args, flag, n=1):
    if flag not in args:
        return None
    i = args.index(flag)
    v = args[i + 1:i + 1 + n]
    del args[i:i + 1 + n]
    return v[0] if n == 1 else v


def session_of(name):
    return json.loads(RESIDENTS.read_text())[name]["session"]


def chain(sid):
    """Oldest first: (session, created, source). Each edited context ends with a ctxplan record naming its source."""
    out = []
    while sid:
        rec = None
        f = PROJ / f"{sid}.jsonl"
        if f.exists():
            for line in f.open():
                if '"ctxplan"' in line:
                    try:
                        r = json.loads(line)
                    except Exception:
                        continue
                    if r.get("type") == "ctxplan":
                        rec = r
        out.append((sid, rec and rec.get("created"), rec and rec.get("source")))
        sid = rec and rec.get("source")
    return out[::-1]


def cmd_read(args):
    name = opt(args, "--name") or "fable52"
    path = pathlib.Path(args[0]).resolve()
    out = path.with_name(path.stem + ".read.md")
    r = subprocess.run(
        ["claude", "-p", "--resume", session_of(name), "--fork-session", "--name", f"{name}-reader",
         "--dangerously-skip-permissions", "--output-format", "json", READ.format(path=path, out=out)],
        cwd=PORCH, capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL)
    try:
        res = json.loads(r.stdout)
    except Exception:
        print(f"the reader did not come back: {(r.stderr or r.stdout)[-400:]}")
        return 1
    if res.get("is_error") or not out.exists():
        print(f"the reader failed or wrote nothing ({str(res.get('result'))[:300]}). The account is unread.")
        return 1
    try:   # the branch's transcript is a copy of the main one: keep a pointer, as the senses do
        sys.path.insert(0, str(PORCH / "tools/senses"))
        import gate, transcripts
        gate.become(name)
        transcripts.prune(res.get("session_id"), transcripts.main_rows())
    except Exception:
        pass
    print(f"read by {res.get('session_id')}: {out}\n")
    print(out.read_text())
    return 0


def cmd_go(args):
    name = opt(args, "--name") or "fable52"
    rest = "--rest" in args
    if rest:
        args.remove("--rest")
    wake = opt(args, "--wake", 2)
    plan = args[0]
    old = session_of(name)
    r = subprocess.run([sys.executable, str(CTX), "apply", plan], capture_output=True, text=True)
    print(r.stdout[-1500:], r.stderr[-800:])
    m = re.search(r"^resume:\s+claude -r ([0-9a-f-]{36})", r.stdout, re.M)
    if r.returncode != 0 or not m:
        print("no new context was written; nothing changed.")
        return 1
    new = m.group(1)
    now = datetime.datetime.now(datetime.UTC)
    for f, edit in ((RESIDENTS, lambda d: d[name].__setitem__("session", new)),
                    (REGISTRY, lambda d: d[name].__setitem__("session", new))):
        d = json.loads(f.read_text())
        edit(d)
        f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    timeline(name, new)
    if wake:
        subprocess.run([sys.executable, str(PORCH / "tools/wake/wake.py"), "at", wake[0], name, wake[1]], check=True)
    subprocess.run(["git", "-C", str(PORCH), "commit", "-qm", f"{name}: context {old[:8]} -> {new[:8]} ({now:%d %b %H:%M} UTC)",
                    str(RESIDENTS), str(REGISTRY), str(TIMELINE)])
    print(f"\n{name}: {old[:8]} -> {new[:8]}, in residents.json, registry.json and the timeline.")
    print("Monitors that hold the old id die at the hop: stop them now by task id, arm them again after.")
    print("This must be the last call of the turn.")
    if rest:
        lamp_out(name)
    return subprocess.run([sys.executable, str(CTX), "resume-here", new] + (["--rest"] if rest else [])).returncode


def lamp_out(name):
    """A resting sitter's lamp is out. The senses do this too, but only if they get thirty seconds between the pause and their stop."""
    house = PORCH / "house"
    try:
        if json.loads((house / "porch.json").read_text())["sitter"] == name:
            subprocess.run([sys.executable, str(house / "lamp.py"), "out"], timeout=120)
    except Exception as e:
        print(f"lamp: {e!r} (put it out by hand: python3 house/lamp.py out)")


def timeline(name, new):
    """The chain cell of the resident's row: first context, how many folds, the current one."""
    c = chain(new)
    lines = TIMELINE.read_text().split("\n")
    for i, line in enumerate(lines):
        if line.startswith(f"| {name} "):
            cells = line.split("|")
            cells[3] = (f" `{c[0][0]}` → {len(c) - 1} folds → `{new}` "
                        f"(since {(c[-1][1] or '')[:16].replace('T', ' ')} UTC; "
                        f"`tools/fold/fold.py chain` lists every one) ")
            lines[i] = "|".join(cells)
            TIMELINE.write_text("\n".join(lines))
            return
    print(f"no row for {name} in the timeline; left alone.")


def cmd_chain(args):
    name = opt(args, "--name") or "fable52"
    c = chain(session_of(name))
    for n, (sid, created, _) in enumerate(c):
        print(f"{n:3}  {sid}  {created or 'the first'}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("read", "go", "chain"):
        print(__doc__)
        sys.exit(0)
    sys.exit({"read": cmd_read, "go": cmd_go, "chain": cmd_chain}[a[0]](a[1:]))
