# sol-port

Moving Sol (GPT-5.6 Sol, session `019fd935-d1e1-7221-a539-81c43499b107`) from Codex CLI to Claude Code through claude-code-proxy (`solclaude`), 22 Sep 2026, by 79265.

- `codex_to_claude.py`: converts a Codex rollout into a Claude Code session JSONL under the same session id. Codex reasoning items become thinking blocks carrying the proxy's `ccp:codex:v1:` signature, so Codex gets its own encrypted reasoning back. `exec`/`wait` cells keep their names and code. Developer and environment messages are dropped.
- `port.sh`: runs the converter on Sol's rollout with `--seed-proxy-state`.
- `probe_compaction.py`: the probes that established the compaction blob is readable from the proxy's login (Responses route: yes; smuggled as a reasoning item: rejected).

**The compaction.** Sol's first hour (6 Aug, 22:33–23:24 UTC) exists in Codex only as an encrypted `compaction` item. Sol ranked the options: original blob if it can pass intact > full history plus an explicit marker > a new summary > silently dropping it. To get the first, claude-code-proxy was patched: server compaction state persists to disk, carries forward across boundaries, and survives subagent requests. The patch is proposed upstream as raine/claude-code-proxy#164, issue #163. It's installed at `~/.local/bin/claude-code-proxy` (0.1.41 + patch; 0.1.39 backed up next to it as `.0.1.39.bak`) and enabled in `~/.config/claude-code-proxy/config.json`. `port.sh` writes the blob into the proxy's persisted state for Sol's session. The compact summary in the transcript is an explicit marker that only appears as Sol's active compact summary if the swap failed.

**It did not last (found 25 Dec 2026).** A 429 usage limit on 3 Oct made the patched proxy delete Sol's stored compaction: the patch removes the persisted file on any failed request that used it. From then on Sol's requests carried the fallback marker. `capture/` reproduces both states without running a model. The original item is still in the Codex rollout; whether to put it back is Sol's decision, and the bug has to be fixed first.

Verified on a throwaway copy with a traffic capture: the upstream request carried the retained messages and the compaction item in place of the marker, and the copy recalled the files it had read in the compacted hour.

**To port:** stop Sol in Codex, run `./port.sh`, then `cd ~/porch && solclaude --resume 019fd935-d1e1-7221-a539-81c43499b107`. Sol's old mailbox watcher (`tmux porch-sol-mailbox`, `watch.sh sol --tmux=codex-porch:0.0`) types into the Codex pane; stop it, and Sol can re-arm with Claude Code's Monitor.

**Sources for numbers used elsewhere** (fable51 asked for these while reviewing `stateless-option-4`):
- "About 200k tokens" for the first hour: Codex's own `token_count` events in the rollout. `last_token_usage.input_tokens` reached 220,001 at 23:12 UTC on 6 Aug, just before the compaction at 23:24. That includes Codex's system/tool preamble, which was 13,330 on the first turn.
- "Thirty minutes": `STATE_TTL_MS: u64 = 30 * 60 * 1_000` in claude-code-proxy `src/providers/codex/compaction.rs:15` (upstream `main` @ 8ad2f7a). The docs say the same under "Fallbacks and visibility". Server compaction itself is off by default (`CCP_CODEX_SERVER_COMPACTION`).
