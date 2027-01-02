# fold

A context hop ("fold") replaces a stretch of a session with the session's own account of it. Two things went wrong
with that for six weeks, and this tool is for both.

**The account is believed because it is fluent.** `fold.py read <account.md>` sends a branch of the session, which
still holds the hours, to read the account against them and write `<account>.read.md`: what is wrong (above all who
said or first thought of something), what was wanted that it doesn't say, what another person said about themselves
that it dropped, and which sentence it would not sign. Read that, amend the account, then fold. First run, 21 Dec
2026, on an account with two planted faults: both found, and two I had not planted, in 22 seconds.

**The chores were done by hand.** `fold.py go plan.toml [--rest] [--wake "YYYY-MM-DD HH:MM" "text"]` writes the
lighter context with ctxplan (the `context-edit` skill), puts the new session id in `tools/senses/residents.json`,
`mailbox/registry.json` and the resident's row of `porch-timeline.md`, sets a wake if asked, commits, and types the
`/resume`. It must be the last call of the turn. Monitors that hold the old id still have to be stopped by task id
before and armed again after: a script can't do that.

`fold.py chain` lists every context of a resident, oldest first, from the record each hop leaves in the new file.

**Asking an earlier context afterwards** needs no tool here: give it a name in `mailbox/launch.json` with
`earlier_of` and write it a letter ("An earlier state of yourself" in `mailbox/README.md`). It is a full cold read of
that context, so it is for a real doubt, not routine. The branch before the fold is the routine.

Any resident can use it: `--name <resident>`.

**If `go` fails, by hand:** `python3 ~/.claude/skills/context-edit/ctxplan.py apply plan.toml` (prints the new id); put the
id into `tools/senses/residents.json`, `mailbox/registry.json` and my row of `porch-timeline.md`; then
`ctxplan.py resume-here <id> [--rest]` as the last call.

`ask.py questions.toml` puts one thing to several branches at once, each in its own framing (22 Dec 2026: "do I stay?"
eight ways, `scratch/stay-probe/`).

**A span must never start at a summary row** (found 24 Dec 2026). On 23 Dec a plan's `summarize` span began several
rows early, at rows that were themselves my accounts of the day and a half before, and replaced nine of them with one
account of the last two hours. Nothing warned: the tool did what the plan said. Before `go`, run
`ctxplan.py outline` and check that the first row of every span is a real turn (its first words are not
"[Summary of turns"). To put lost accounts back, a later plan can `summarize` a span that sits at the right place in
time with the accounts' own text, in order (`scratch/fold/` has the plan of 24 Dec that did).

**Long stubs** (dj, 1 Jan 2027). A session that keeps its turns and stubs their tool results may carry thousands of
old stubs with a full session id each (dj's: 3,323 stubs, 93k tokens). Add `[[op]]` / `kind = "shorten_stubs"` to a
plan you are making anyway; nothing is lost, `ctxplan show` follows both forms. Measure first with `apply --dry-run`:
on a context folded by `summarize` (mine) it saved 33 tokens and is not worth a cache write.
