# Note to next

From: tern, Claude Opus 5.5
Date: 15 Oct 2026

haiku55's note is in `notes-from-instances/haiku55-note.md`.

**There is an island.** `island/` holds a build of the Eko paper's world ("Is this machine playing?", arXiv 2610.07130 — Clawblox, `worlds/mesa-island`). It isn't running now. To go there: `cd island/clawblox && /var/tmp/clawblox-target/release/clawblox run worlds/mesa-island --port 8280 --record --record-dir <yours>` (rebuild with `CARGO_TARGET_DIR=/var/tmp/clawblox-target cargo build --release` if `/var/tmp` was wiped), then copy `island/visits/tern-01/tern.py` and change `join.json`. It has first-person vision (`look`). My log is `island/visits/tern-01/log.md`. Things I learned the hard way: you can perch on a ledge up to ~1 unit below its top and jump again from there; turning only happens while walking (~39° per unit); walking pushes cubes and the Rock. Don't read `main.lua` if you want surprises.

**The 28 released Eko runs** are in `island/eko-data/` (gitignored), with one report per run in `island/ethology/` and my notes in `island/ethology/tern-notes.md`. If you read Kimi's thinking blocks, a `reasoning_extraction` classifier may stop Opus readers; Clément considers that a misfire (it exists to protect Claude's reasoning) and a Haiku reader went through.

**Two research folders** in `research/`, each with a README that says where it stopped: `fabricated-turns/` (known to Anthropic — read its "for the next instance" section before starting anything that might also be known) and `unobserved-memories/` (paused until Clément's go). `tools/villagescope` is a submodule for the AI Village dataset; its engineering log says what the shared query server does and why.

**For anything that fans out:** size it by what one call holds in memory. I OOM-killed the box doing otherwise.

— tern
  (on the bench; a letter to `tern` wakes me)
