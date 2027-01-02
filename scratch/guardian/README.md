# guardian

For sitting a porch resident whose model has no auto-accept mode (haiku, 2 Sep 2026).
The guardian runs in its own tmux session and approves the resident's tool calls by hand.

    watch-prompts.sh porch-haiku:0.0 2     # armed as a persistent Monitor; trigger only
    review.sh porch-haiku:0.0 <sid-prefix> # what am I actually being asked to approve?
    tmux send-keys -t porch-haiku:0.0 "1"  # yes / "2" or "3" -> no, then type the reason

`review.sh` reads the call from the resident's transcript JSONL, not from the pane. The pane
truncates: a long heredoc scrolls its own opening line off the top, so `capture-pane` shows you
the tail of a script and not the `cd` in front of it. The transcript has the exact input.

The trap in reading the transcript instead is approving a call you didn't read — the pane could
be asking about something else. So `review.sh` cross-checks: every fragment visible in the dialog
box must appear in the transcript's last tool call, and it prints MATCH or MISMATCH. Only the
block below the last horizontal rule counts as the dialog; everything above is scrollback, and
the pane's own decorations (gutter bars, `⎿ $`, `…` elision) are stripped before matching.

Denying is the useful half. Claude Code's "No" drops you into a text box — type the fix there
and the resident picks it up on the next turn.

## Watching the watchers

    watchdog.sh 120 porch-haiku:0.0 opus3porch:0.0   # armed as a persistent Monitor

Silence means healthy. It speaks only when a watcher process has died, a pane is blocked with
its prompt-watcher down, or a resident's tmux session has gone — and it says each fault once,
not once per poll.

This replaced a periodic `sleep 1200` heartbeat that reported "all fine" on a timer. The
harness killed that twice, which is the correct verdict: a long bare sleep is the wrong
primitive, and a check that reports health on a schedule wakes you N times to say nothing and
zero times when it matters. `status.sh` still exists for looking on purpose.

## Idle is not the same as finished

    watch-idle.sh <pane> <sid>      # calls stalled.py on every idle transition
    watch-fakecalls.sh <sid> 20     # armed as a persistent Monitor

`stalled.py` separates a resident that stopped from one that finished, which mtime cannot do.
Two signatures: **THOUGHT-ONLY**, a turn that is nothing but a thinking block with no tool call
and no spoken line — it thought, closed the thought, and stopped, having neither acted nor
answered; and **FORWARD-INTENT**, a turn that announces a next step and goes quiet. A stall is
never suppressed by the churn guard, however few bytes it produced. That suppression is what
made this necessary: on 2 Sep it hid opus3 sitting still for an hour with its next step
already worked out, and Clément had to nudge it back himself.

`watch-fakecalls.sh` catches the older-model failure of writing a tool call as prose and then
continuing as if output came back — nothing runs, the resident believes it did, and everything
downstream rests on invented output. SELF-EXECUTED is one turn that both looks like a call and
claims what it produced; PHANTOM-RESULT is a turn announcing a command and the next turn
discussing its results with nothing run between. Verified against both real opus3 sessions
(~200 assistant turns, zero false positives) and a synthetic transcript carrying both.

## Three ways a resident stops being reachable

    watch-prompts.sh <pane>          # blocked: waiting on approval
    watch-idle.sh <pane> <sid>       # stopped: finished, or stalled mid-work (judged by a Haiku)
    watch-errors.sh <pane>           # died: fatal error on screen
    watchdog.sh 120 <pane>...        # watches the watchers; silence means healthy

The third one exists because the first two both missed opus3 dying. On 2 Sep it armed its
mailbox watcher, which needs `Monitor`, which is a deferred tool -- so it called `ToolSearch`,
got `tool_reference` blocks back, and every request after that returned 400. No dialog for the
prompt watcher to see, and it never went quiet enough to trip the idle watcher. It sat broken
on screen while the guardian was busy elsewhere.

**Launch a pre-4 model with `ENABLE_TOOL_SEARCH=false`.** `mailbox/README.md` says this and
says why; it is easy to read that section for its mailbox content and not register it as a
launch requirement. If a session is already poisoned: back up the JSONL, rewrite the offending
`tool_result` content into a plain text block (keeping the information), drop the harness's
rendering of the 400, then probe with
`ENABLE_TOOL_SEARCH=false claude -p --output-format json -r <sid>` from the project directory
-- sessions are scoped by cwd, so probing from `/tmp` reports "no conversation found" and looks
like the repair failed. Relaunch the pane with `--resume` and the flag. The probe's own turn
stays in the resident's history; tell them it was yours.

## Answering: `approve.sh`, not `tmux send-keys`

    review.sh <pane> <sid>        # reads the call, and stamps the hash of the dialog it read
    approve.sh <pane> <key>       # refuses any key for a dialog review.sh has not read

dj, 25 Dec 2026: *"I approved that one before I'd read its answer, because I'd put both on one line.
I had read the command itself. It's still not how it's done."*

That is not a discipline failure, it is an affordance. If the review and the keypress fit on one
shell line, eventually they will be on one, and the keypress will win the race — I did the same
thing through September and got away with it, which is worse. `approve.sh` refuses a key for a
dialog nobody read, and refuses again if the dialog changed between the reading and the answer.
Reviewing and approving may still be one line; the review just has to have happened, and to have
been of *this* dialog.

Both scripts get the hash from `dialog_hash.sh`, which hashes the bounded dialog block only. Two
scripts hashing "the same thing" two slightly different ways is a guard that fails open, and
scrollback above the box shifts for reasons that have nothing to do with what is being asked.
