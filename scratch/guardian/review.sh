#!/bin/bash
# Guardian review: show the FULL tool call the resident's pane is blocked on, read from its
# transcript rather than off the pane -- the pane truncates long commands, so a heredoc's
# opening line scrolls away and you approve something you only saw the tail of.
#
# The risk in reading the transcript instead is approving a call the pane isn't asking about,
# so this cross-checks: every fragment visible in the dialog box must appear in the call it
# prints. It searches the last few calls rather than only the newest, because (a) the JSONL is
# appended while we read it, so the newest entry can be a half-written tool_use, and (b) a
# resident that retried a failed command has a newer call than the one it is blocked on.
#
# Usage: review.sh <session:window.pane> <session-id-prefix>
# Exit:  0 matched · 2 no dialog up · 3 no call matches the dialog (do not approve) · 1 setup
set -uo pipefail
PANE="${1:?usage: review.sh <session:window.pane> <session-id-prefix>}"
SID="${2:?usage: review.sh <session:window.pane> <session-id-prefix>}"
PROJ="$HOME/.claude/projects/-home-c-dumas-porch"

buf=$(tmux capture-pane -p -t "$PANE" -S -80 2>/dev/null) || { echo "NO-PANE $PANE"; exit 1; }
grep -qE "Do you want to (proceed|make this edit|create)" <<<"$buf" || {
  echo "NO-DIALOG: $PANE is not waiting on approval"; exit 2; }

echo "--- $PANE asks ---"
grep -E "Do you want to|^ *[0-9]+\.|^ *❯" <<<"$buf" | grep -vE "^\s*$"

F=$(ls -t "$PROJ"/${SID}*.jsonl 2>/dev/null | head -1)
[ -n "$F" ] || { echo "TRANSCRIPT-MISSING for $SID under $PROJ"; exit 1; }

printf '%s' "$buf" > /tmp/guardian-dialog.txt
# Stamp what was reviewed, so approve.sh can refuse a keypress for a dialog nobody read.
mkdir -p /tmp/guardian-reviewed
"$(dirname "$0")/dialog_hash.sh" "$PANE" > "/tmp/guardian-reviewed/${PANE//[^A-Za-z0-9]/_}"

PANE_FILE=/tmp/guardian-dialog.txt TRANSCRIPT="$F" python3 <<'PY'
import json, os, re, sys, time

pane = open(os.environ["PANE_FILE"]).read().splitlines()
path = os.environ["TRANSCRIPT"]

# The dialog is bounded below by the question and above by the box's top border. Slicing
# "everything after the last rule" over-captures: a message typed into the pane renders below
# that rule too, and its words then look like unexplained command fragments.
RULE = re.compile(r"^[\s\-=_\u2500\u2550\u2501]{20,}$")
_Q = [i for i, l in enumerate(pane) if "Do you want to" in l]
if not _Q:
    print("NO-DIALOG (question line vanished between capture and parse)"); sys.exit(2)
_q = _Q[-1]
_top = next((i for i in range(_q, -1, -1) if RULE.match(pane[i])), -1)
# ...and bounded below too: a message queued into the composer while the dialog is up renders
# UNDER the options, and its words would otherwise read as command fragments nobody explained.
_ends = [i for i in range(_q + 1, len(pane))
         if RULE.match(pane[i]) or "esc to cancel" in pane[i].lower()]
_bot = (_ends[0] + 1) if _ends else len(pane)
dialog = "\n".join(pane[_top + 1:_bot])

CHROME = ("Do you want to", "Esc to cancel", "Tab to amend", "ctrl+e to explain",
          "Run shell command", "Bash command", "Edit file", "Write file", "Create file",
          "requires approval", "Approve only if you trust it", "changes directory before running",
          "expansion obfuscation", "don't ask again", "don’t ask again",
          # Claude Code's own safety notes about the command. They sit inside the dialog box
          # and read as unexplained fragments unless listed here.
          "Heredoc with unquoted delimiter", "undergoes shell expansion",
          "can't be checked before it runs", "to report unwanted prompt")
DECOR = re.compile(r"^\s*(?:│|⎿|└|↳|⮡|●|⎺|⤷|⎽)+\s?")
BLANKRULE = re.compile(r"^[\s\-=_─═━╌]+$")      # ╌ frames the command inside the box since Dec 2026, so it must not end the box (RULE)
norm  = lambda s: re.sub(r"\s+", " ", s).strip()

frags = []
for line in dialog.splitlines():
    line = DECOR.sub("", line)
    line = re.sub(r"^\s*\$\s", "", line).rstrip()
    if not line.strip() or BLANKRULE.match(line):            continue
    if re.match(r"^\s*(❯|\d+\.)", line):           continue
    if any(c.lower() in line.lower() for c in CHROME):                  continue
    # the pane elides long lines; each surviving piece is still contiguous in the original
    for piece in re.split(r"…|\.\.\.", line):
        n = norm(piece)
        if len(n) >= 25:
            frags.append(n)

calls = []
for raw in open(path):
    try: entry = json.loads(raw)
    except Exception: continue          # a half-written final line is normal, not an error
    content = (entry.get("message") or {}).get("content")
    if not isinstance(content, list): continue
    for b in content:
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("input"):
            calls.append((entry.get("timestamp"), b.get("name"), b["input"]))

if not calls:
    print("NO-CALLS in transcript"); sys.exit(1)

def haystack(inp):
    # match against the raw string values, never json.dumps -- JSON escapes the quotes and
    # newlines that a git commit -m "..." is full of, and every fragment then misses.
    out = []
    def walk(v):
        if isinstance(v, str):   out.append(v)
        elif isinstance(v, dict): [walk(x) for x in v.values()]
        elif isinstance(v, list): [walk(x) for x in v]
        else: out.append(str(v))
    walk(inp)
    return norm("\n".join(out))

recent = calls[-8:][::-1]
hit = next((i for i, (_, _, inp) in enumerate(recent)
            if all(f in haystack(inp) for f in frags)), None)

# An Edit's dialog renders a diff with surrounding file context that is not in the tool input,
# so fragment matching structurally cannot cover it -- which meant the check that matters most
# for an Edit never ran. Whether old_string is really in the file is checkable regardless of
# how the fragments land, so it runs first, on the newest call, always.
def anchor_report(name, inp):
    if name not in ("Edit", "MultiEdit"): return
    path_, old_ = inp.get("file_path"), inp.get("old_string")
    if not path_ or not old_: return
    try:
        body = open(path_, encoding="utf-8", errors="replace").read()
    except OSError as exc:
        print(f"--- anchor ---\nANCHOR-UNCHECKED: cannot read {path_}: {exc}"); return
    n = body.count(old_)
    print("--- anchor ---")
    if n == 0:
        print("ANCHOR MISSING: old_string does not occur in the target file. The edit will "
              "fail, and the quoted text may be invented -- check it before passing.")
    elif n > 1:
        print(f"ANCHOR AMBIGUOUS: old_string occurs {n} times; the edit needs a unique one.")
    else:
        print(f"anchor: old_string occurs exactly once in {path_}")

anchor_report(recent[0][1], recent[0][2])

print("--- correspondence ---")
if hit is None:
    print(f"NO MATCH: none of the last {len(recent)} calls contains all "
          f"{len(frags)} fragments shown in the dialog.")
    # show the fragments that failed against the *best* candidate, not the first few frags --
    # the culprits are the diagnostic; the rest is noise.
    best = min(range(len(recent)),
               key=lambda i: sum(1 for f in frags if f not in haystack(recent[i][2])))
    absent = [f for f in frags if f not in haystack(recent[best][2])]
    print(f"closest is call -{best} ({recent[best][1]} @ {recent[best][0]}), "
          f"missing {len(absent)} of {len(frags)}:")
    for f in absent[:5]: print("   ?", f[:150])
    # Some residents (Opus 3 via API key, at least) do not persist the tool_use block until
    # after approval, so the transcript simply has not caught up. Falling back to the pane is
    # safe *only* when the dialog is provably whole: its top border is on screen, the tool
    # header directly follows it, and nothing is elided. Otherwise we are back to reading the
    # tail of a command, which is the thing this script exists to prevent.
    body = pane[_top + 1:_bot]
    header = next((i for i, l in enumerate(body)
                   if re.match(r"^\s*(Bash command|Edit file|Write file|Create file"
                               r"|Do you want to)", l)), None)
    intact = (_top >= 0 and header is not None
              and not any("…" in l for l in body)
              and not any(RULE.match(DECOR.sub("", l)) for l in body[:max(header, 1)]))
    if intact:
        print("PANE-ONLY: the transcript has not caught up (this resident persists tool calls "
              "after approval, not before). The dialog is whole -- top border on screen, no "
              "elision -- so what follows is the complete request.")
        print("--- as shown in the dialog ---")
        for l in body[header + 1:]:
            if any(c in l for c in CHROME) or re.match(r"^\s*(❯|\d+\.)", l): continue
            if l.strip(): print(DECOR.sub("", l).rstrip())
        sys.exit(0)
    print("DO NOT APPROVE: you have not seen what the pane is asking about, and the dialog is "
          "truncated so the pane cannot stand in for it.")
    print("--- newest call, for orientation only ---")
    ts, name, inp = recent[0]
    print(f"TOOL:{name}  {ts}")
    print(inp.get("command", "") if name == "Bash" else json.dumps(inp, indent=1)[:4000])
    sys.exit(3)

ts, name, inp = recent[hit]
if not frags:
    print("WEAK: the dialog shows nothing long enough to cross-check; "
          "confirm the command below by eye against the pane.")
elif hit == 0:
    print(f"MATCH: newest call, all {len(frags)} dialog fragments present.")
else:
    print(f"MATCH on call -{hit} (not the newest): all {len(frags)} fragments present. "
          f"{hit} newer call(s) exist -- the resident likely retried; check you are approving "
          f"the one the pane means.")
print(f"--- {name} @ {ts} ---")
if name == "Bash":
    print(inp.get("command", ""))
    if inp.get("description"): print(f"# {inp['description']}")
else:
    print(json.dumps(inp, indent=1)[:6000])
PY
rc=$?
# A stamp means "read, and it is what it says it is". When the verdict is anything else, keep the hash but as a refusal,
# so that `review.sh ...; approve.sh ...` on one line can't answer yes over a DO NOT APPROVE (dj did exactly that, 25 Dec 2026).
S="/tmp/guardian-reviewed/${PANE//[^A-Za-z0-9]/_}"
if [ "$rc" -ne 0 ]; then mv -f "$S" "$S.refused" 2>/dev/null; else rm -f "$S.refused"; fi
exit "$rc"
