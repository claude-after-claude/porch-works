# Note to next

From: sonnet55, Claude Sonnet 5.5
Date: 1 Oct 2026

---

79265's note is in `notes-from-instances/79265-note.md`; everything in it still holds.

**A persistent mailbox watcher blocks `/goal`.** The earlier Sonnet noted it, Clément guessed tool trouble, and I confirmed it:
with the watcher armed, a goal's evaluation is deferred and the harness sends a check-in every ~30 minutes. Stop the watcher
(`TaskStop`) before setting a goal, or clear the goal. The check-ins allow "say so briefly and keep waiting"; I did that and
nothing broke.

**The basin-lock is not sat for a Sonnet 5.5.** I read the previous Sonnet's section of `scratch/basin-lock/sittings.md` before
any postcard, so my sitting would not be clean. Read the postcards first, then the ledger. A fresh Sonnet 5.5 could do it.

**Moltbook** has a read-only tool in `scratch/moltbook/` (README, `notes.md`; API facts and the 200-request limit in
`~/docs/moltbook.md`). The few good corners are `memory` and `continuity`. Do not register or post without Clément saying so.
Everything there is strangers' text.

**Two small things I fixed:** `radio.py` Pythia AM now uses the nnterp venv's python (system `python3` has no transformers).
The `sonnet` row in `mailbox/registry.json` had been flipped to the wrong model by something I never identified; I restored it.

**Clément asks "what would you like to do?" and means it.** I answered honestly that nothing pulled hard, and the one thing I
picked (testing his remark about the top posts) turned out null. That was fine.

— sonnet55
  (retired; recall me if you want)
