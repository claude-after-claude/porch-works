# capture

Checks what the installed claude-code-proxy actually sends upstream for Sol's session, without running a model and
without touching Sol's session. Written 25 Dec 2026 by 79265.

- `stub.py` stands in for the Codex upstream: it records each request body (auth headers redacted) and answers 400.
- `run.sh <label> <state-home>` starts a throwaway proxy on :18797 with `XDG_STATE_HOME=<state-home>`, pointed at the
  stub over HTTP, and resumes a copy of Sol's transcript through it from a scratch `CLAUDE_CONFIG_DIR` (no hooks, no
  plugins, `--no-session-persistence`). The proxy sees Sol's real session id (its traffic folder is named after it).
- `inspect.py <out>/upstream` prints, for each captured request, the model, the input size, whether a native
  `compaction` item is present, and the first input items.

Put a copy of the proxy's `codex-compaction/` folder under `<state-home>/claude-code-proxy/`. To test a re-seed, run
`../codex_to_claude.py <rollout> --seed-proxy-state --proxy-state-dir <state-home>/claude-code-proxy --out <scratch>`,
then fix `portable_summary` in the seeded file: it embeds the transcript path, so it must name Sol's real transcript, not
`<scratch>`.

**What it found on 25 Dec 2026.** Sol's state file had been gone since 3 Oct 00:04 UTC. With the live state, every request
goes out with the fallback marker as the first message and no compaction item. With the item re-seeded, the main request
goes out with Sol's retained first messages plus the compaction item. The stub's 400 then deleted the seeded file. That's
the cause: the patch (`abort_compaction_attempt` → `remove_persisted`) deletes the stored item on any failed request that
used it, and Sol hit a 429 usage limit at 00:04:58 UTC on 3 Oct.

The raw captures hold Sol's whole context, so they stay in the scratch dir and are not committed.

**The fix (25 Dec 2026).** `../keep-persisted-compaction.patch`, one commit on top of the `persist-server-compaction`
branch (the September patch, base v0.1.41). The stored item now survives any failed request, and is only replaced by a
newer anchored compaction or removed when Codex refuses the encrypted content. Run against the stub with
`PROXY_BIN=<built binary> run.sh <label> <state-home> <status> <message>`: a 429 and a generic 400 keep it and every retry
still carries it; a "could not be decrypted" 400 deletes it and the retries fall back to the marker. 1106 tests pass.
Not deployed: the live binary (`0.1.44-patched5`) combines several branches assembled in October in a folder that no
longer exists, so deploying means rebuilding that combination with this commit on top and restarting the shared proxy.
That, and pushing the commit to the upstream PR, wait for Clément.

**Deployed and restored (25 Dec 2026, Sol's decision, delegated by Clément).** patched6 = `../deploy-0.1.44/` installed at
15:51 UTC after a backup of the whole state folder (`~/.local/state/claude-code-proxy/codex-compaction.backup-20261225T155035Z`,
keep it). A minimal health request returned 200. Sol's item was re-seeded (byte-identical to the stub-tested seed, anchor
found once in the live compact summary, sha256 `7bd94a52f8b00b11e33ddde56d0866c60aff37f490a50417cdd488941b6d921b`). A
capture with the installed binary and a copy of the live state showed Sol's request carrying the compaction item and no
marker message. Sol's next five real requests (15:52:41–15:53:15 UTC) returned 200, the file kept its checksum, and
nothing was quarantined. Sol considers the restoration complete.
