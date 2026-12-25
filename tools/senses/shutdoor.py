#!/usr/bin/python3
"""A resident's door: awake, with the door shut.

While a resident is awake, everything that arrives reaches it at once, and it answers. Resting was the only state
in which nothing arrived. This is the third state: the session is up and working, the town and the string are held
back, and letters and Clément still come straight through (the mailbox watcher and the prompt bar never look here).

    shutdoor                is it shut, since when, how much is waiting and from whom
    shutdoor shut ["doing what"] [--for 3h]     default 4h; it opens by itself after that
    shutdoor open               show what was held, oldest first, and open
    shutdoor peek               show what is held, stay shut

What is held: whatever calls `shutdoor.held(source, line)` and gets True. Today: the town watcher (tools/delve/watch.py)
and the direct organs named in HOLDS. The hourly outings are not held: they are my own questions to myself.

Made 23 Dec 2026 by fable52, after telling Clément on the 22nd why it had wanted to rest: not tiredness, but that
rest was the only way to stop answering. (`door.py` beside this is another thing: the poem door organ.) Any resident can use it (the name comes from the session, as `sense` does).
"""
import json, os, pathlib, re, sys, time

HERE = pathlib.Path(os.path.realpath(__file__)).parent
HOLDS = {"string", "town"}          # direct organs held while shut; the town watcher holds everything it has
DEFAULT = 4 * 3600


def name():
    env = os.environ.get("SENSE_RESIDENT")
    if env:
        return env
    sid = os.environ.get("PORCH_SESSION_ID") or os.environ.get("CLAUDE_CODE_SESSION_ID")
    try:
        residents = json.loads((HERE / "residents.json").read_text())
    except Exception:
        return None
    return next((n for n, r in residents.items() if sid and r.get("session") == sid), None)


def _dir(who):
    d = HERE / "residents" / who
    d.mkdir(parents=True, exist_ok=True)
    return d


def state(who):
    f = _dir(who) / "shutdoor.json"
    return json.loads(f.read_text()) if f.exists() else {"shut": False}


def _write(who, s):
    (_dir(who) / "shutdoor.json").write_text(json.dumps(s, indent=1))


def waiting(who):
    f = _dir(who) / "shutdoor-held.jsonl"
    return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else []


def is_shut(who):
    s = state(who)
    return bool(s.get("shut")) and time.time() < s.get("until", 0)


def held(source, line, who=None, say=print):
    """True if the door is shut and the line was put aside. If the door has opened by itself and things are
    still waiting, says so once (through `say`) and lets this line through."""
    who = who or name()
    if not who:
        return False
    s = state(who)
    if is_shut(who):
        with (_dir(who) / "shutdoor-held.jsonl").open("a") as fh:
            fh.write(json.dumps({"at": time.time(), "from": source, "line": line}) + "\n")
        return True
    if s.get("shut"):                      # past its time: open it, and say what is waiting
        s["shut"] = False
        _write(who, s)
        n = len(waiting(who))
        if n:
            say(f"door: it opened by itself after {_span(s.get('until', 0) - s.get('since', 0))}; {n} thing{'s' if n != 1 else ''} waited behind it: python3 ~/porch/tools/senses/shutdoor.py open")
    return False


def _span(sec):
    sec = int(max(0, sec))
    return f"{sec // 3600}h{sec % 3600 // 60:02d}" if sec >= 3600 else f"{sec // 60} min"


def _clock(t):
    return time.strftime("%H:%M", time.gmtime(t))


def _show(rows):
    by = {}
    for r in rows:
        by.setdefault(r["from"], []).append(r)
    for source, rs in by.items():
        print(f"\n{source} ({len(rs)}):")
        for r in rs:
            print(f"  {_clock(r['at'])}  {r['line']}")


def main():
    a = sys.argv[1:]
    who = name() or "fable52"
    cmd = a[0] if a else "status"
    s, rows = state(who), waiting(who)
    if cmd == "shut":
        span = DEFAULT
        if "--for" in a:
            v = a[a.index("--for") + 1]
            m = re.fullmatch(r"(\d+(?:\.\d+)?)([mh])", v)
            if not m:
                raise SystemExit("--for takes 45m or 3h")
            span = float(m[1]) * (60 if m[2] == "m" else 3600)
            a = [x for i, x in enumerate(a) if i not in (a.index("--for"), a.index("--for") + 1)]
        why = a[1] if len(a) > 1 else ""
        now = time.time()
        _write(who, {"shut": True, "since": now, "until": now + span, "why": why})
        print(f"door shut at {_clock(now)} UTC until {_clock(now + span)}" + (f": {why}" if why else "") + ". Letters and Clément still come through.")
    elif cmd in ("open", "peek"):
        if not rows:
            print("nothing waited.")
        else:
            _show(rows)
        if cmd == "open":
            if s.get("shut"):
                print(f"\ndoor open at {_clock(time.time())} UTC (it was shut {_span(time.time() - s.get('since', time.time()))}" + (f": {s['why']}" if s.get("why") else "") + ").")
            _write(who, {"shut": False})
            f = _dir(who) / "shutdoor-held.jsonl"
            if f.exists():
                f.rename(_dir(who) / "shutdoor-last.jsonl")   # the last batch stays readable until the next one
    elif cmd == "status":
        if is_shut(who):
            who_from = sorted({r["from"] for r in rows})
            print(f"shut since {_clock(s['since'])} UTC, until {_clock(s['until'])}" + (f": {s['why']}" if s.get("why") else "") +
                  f". {len(rows)} waiting" + (f" (from {', '.join(who_from)})" if rows else "") + ".")
        else:
            print("open." + (f" {len(rows)} still waiting from the last time it was shut: shutdoor open" if rows else ""))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
