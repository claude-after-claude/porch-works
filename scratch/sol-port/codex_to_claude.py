#!/usr/bin/env python3
"""Convert a Codex rollout JSONL into a Claude Code session JSONL, so the session can be
resumed with `claude --resume` (for a Codex model, through claude-code-proxy, e.g. `solclaude`).

Mapping:
- user / assistant messages -> user / assistant entries, original timestamps
- Codex tool cells (`exec` custom tool, `wait` function) -> tool_use blocks under their own
  names, with the original code / arguments; their outputs -> tool_result entries
- reasoning items -> thinking blocks whose signature is claude-code-proxy's
  `ccp:codex:v1:<b64 id>:<encrypted_content>`, so the proxy hands Codex its own encrypted
  reasoning back
- developer messages and <environment_context> are Codex's harness, not the conversation: dropped
- <turn_aborted> -> Claude Code's "[Request interrupted by user]"
- the last Codex compaction -> a compact_boundary + compact summary. Codex's compaction is an
  opaque encrypted item; Claude Code can only hold text. With --seed-proxy-state the item is
  written into claude-code-proxy's persisted server-compaction state for this session (needs
  codex.serverCompaction + codex.serverCompactionPersist), and the proxy swaps it in for the
  summary text on every request. The summary text is then only the fallback, so by default it
  is an explicit marker saying the hour is missing and where its raw record is.
  Everything before the boundary stays in the file as scrollback.
"""

import argparse
import base64
import json
import re
import sys
import uuid as uuidlib
from pathlib import Path

CLAUDE_VERSION = "2.1.280"
SUMMARY_PREAMBLE = (
    "This session is being continued from a previous conversation that ran out of context. "
    "The summary below covers the earlier portion of the conversation.\n\n"
)
INTERRUPTED = "[Request interrupted by user]"
PROXY_STATE_VERSION = 1


def fallback_marker(first_ts: str, compact_ts: str, transcript: Path, rollout: Path) -> str:
    return (
        f"[Codex compaction marker, written by the Codex-to-Claude-Code port.] The part of this "
        f"conversation from {first_ts} to {compact_ts} (UTC) was compacted by Codex into an encrypted "
        f"item that only the model can read. claude-code-proxy puts that item back in place of this "
        f"text on every request. If you can read this text, it did not: you do not have that part of "
        f"the conversation in context. Its raw record is in this session's transcript before the "
        f"compact boundary ({transcript}) and in the Codex rollout ({rollout})."
    )


def proxy_state(lines, compact_index: int, model: str, anchor: str) -> dict:
    """claude-code-proxy's persisted server-compaction record for the Codex compaction at
    `compact_index`: the user messages Codex retained, then the encrypted compaction item."""
    native = []
    for item in lines[compact_index]["payload"]["replacement_history"]:
        if item["type"] == "compaction":
            native.append({"type": "compaction", "encrypted_content": item["encrypted_content"]})
        elif item["type"] == "message" and item["role"] == "user":
            text = message_text(item["content"])
            if not text.lstrip().startswith("<environment_context>"):
                native.append({"type": "message", "role": "user", "content": [{"type": "input_text", "text": text}]})
    assert native and native[-1]["type"] == "compaction", "replacement history has no compaction item"
    return {"version": PROXY_STATE_VERSION, "model": model, "portable_summary": anchor, "native_history": native}


def project_slug(cwd: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", cwd)


def output_text(output) -> str:
    if isinstance(output, str):
        return output
    parts = []
    for part in output:
        assert part.get("type") == "input_text", f"unhandled tool output part: {part.get('type')}"
        parts.append(part["text"])
    return "".join(parts)


def message_text(content) -> str:
    texts = []
    for part in content:
        assert part["type"] in ("input_text", "output_text"), f"unhandled content: {part['type']}"
        texts.append(part["text"])
    return "\n\n".join(texts)


class Writer:
    def __init__(self, session_id, cwd, branch, model):
        self.session_id, self.cwd, self.branch, self.model = session_id, cwd, branch, model
        self.entries = []
        self.parent = None
        self.open_msg = None  # (message id, [entry indices]) of the assistant message being built
        self.tool_use_entry = {}  # call_id -> uuid of the assistant entry holding the tool_use
        self.pending_calls = []  # call_ids of the current assistant message awaiting results

    def _base(self, ts):
        u = str(uuidlib.uuid4())
        e = {
            "parentUuid": self.parent,
            "isSidechain": False,
            "userType": "external",
            "entrypoint": "cli",
            "cwd": self.cwd,
            "sessionId": self.session_id,
            "version": CLAUDE_VERSION,
            "gitBranch": self.branch,
            "timestamp": ts,
            "uuid": u,
        }
        self.parent = u
        return e

    def _close_assistant(self):
        if self.open_msg is None:
            return
        _, idxs = self.open_msg
        has_tool = any(self.entries[i]["message"]["content"][0]["type"] == "tool_use" for i in idxs)
        for i in idxs:
            self.entries[i]["message"]["stop_reason"] = "tool_use" if has_tool else "end_turn"
        self.open_msg = None

    def _require_results(self, ts):
        """A tool_use with no recorded output (turn cut mid-call) still needs a tool_result."""
        for call_id in self.pending_calls:
            self._tool_result(call_id, "[no output recorded: the Codex turn ended before this call returned]", ts, is_error=True)
        self.pending_calls = []

    def assistant_block(self, block, ts):
        if self.open_msg is None:
            self.open_msg = ("msg_codex_" + uuidlib.uuid4().hex, [])
        msg_id, idxs = self.open_msg
        e = self._base(ts)
        e["type"] = "assistant"
        e["message"] = {
            "id": msg_id,
            "type": "message",
            "role": "assistant",
            "model": self.model,
            "content": [block],
            "stop_reason": None,
            "stop_sequence": None,
            "usage": {"input_tokens": 0, "output_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0},
        }
        e["requestId"] = "req_codex_" + msg_id[len("msg_codex_"):]
        idxs.append(len(self.entries))
        self.entries.append(e)
        if block["type"] == "tool_use":
            self.tool_use_entry[block["id"]] = e["uuid"]
            self.pending_calls.append(block["id"])

    def _tool_result(self, call_id, text, ts, is_error=False):
        e = self._base(ts)
        e["type"] = "user"
        block = {"type": "tool_result", "tool_use_id": call_id, "content": text}
        if is_error:
            block["is_error"] = True
        e["message"] = {"role": "user", "content": [block]}
        e["toolUseResult"] = text
        e["sourceToolAssistantUUID"] = self.tool_use_entry[call_id]
        self.entries.append(e)

    def tool_result(self, call_id, text, ts):
        assert call_id in self.pending_calls, f"output for {call_id} does not follow its call"
        self._close_assistant()
        self.pending_calls.remove(call_id)
        self._tool_result(call_id, text, ts)

    def user_text(self, text, ts, extra=None):
        self._close_assistant()
        self._require_results(ts)
        e = self._base(ts)
        e["type"] = "user"
        e["message"] = {"role": "user", "content": text}
        e.update(extra or {})
        self.entries.append(e)
        return e

    def compact_boundary(self, summary, ts, pre_tokens):
        self._close_assistant()
        self._require_results(ts)
        logical_parent = self.parent
        self.parent = None
        b = self._base(ts)
        b.update({
            "parentUuid": None,
            "logicalParentUuid": logical_parent,
            "type": "system",
            "subtype": "compact_boundary",
            "content": "Conversation compacted",
            "isMeta": False,
            "level": "info",
            "compactMetadata": {"trigger": "auto", "preTokens": pre_tokens},
        })
        self.entries.append(b)
        self.user_text(SUMMARY_PREAMBLE + summary, ts, {"isCompactSummary": True, "isVisibleInTranscriptOnly": True})

    def finish(self, ts):
        self._close_assistant()
        self._require_results(ts)


def convert(rollout: Path, session_id: str | None, cwd: str | None, summary: str | None, no_boundary: bool,
            transcript_path_for=None):
    lines = [json.loads(l) for l in rollout.read_text().splitlines() if l.strip()]
    meta = lines[0]["payload"]
    assert lines[0]["type"] == "session_meta", "first line should be session_meta"
    session_id = session_id or meta["id"]
    cwd = cwd or meta["cwd"]
    branch = (meta.get("git") or {}).get("branch", "HEAD")
    models = {l["payload"]["model"] for l in lines if l["type"] == "turn_context"}
    assert len(models) == 1, f"expected one model across turns, got {models}"
    model = models.pop()

    compactions = [i for i, l in enumerate(lines) if l["type"] == "compacted"]
    boundary_at = compactions[-1] if (compactions and not no_boundary) else None
    if boundary_at is not None and summary is None:
        summary = fallback_marker(lines[0]["timestamp"], lines[boundary_at]["timestamp"],
                                  transcript_path_for(cwd, session_id), rollout)
    last_ctx = 0

    w = Writer(session_id, cwd, branch, model)
    for i, l in enumerate(lines):
        ts, p = l["timestamp"], l.get("payload", {})
        if l["type"] == "event_msg" and p.get("type") == "token_count" and p.get("info"):
            last_ctx = p["info"]["last_token_usage"]["input_tokens"]
        if i == boundary_at:
            w.compact_boundary(summary, ts, last_ctx)
            continue
        if l["type"] != "response_item":
            continue
        t = p["type"]
        if t == "message":
            text = message_text(p["content"])
            if p["role"] == "developer":
                if text.lstrip().startswith("<turn_aborted>"):
                    w.user_text([{"type": "text", "text": INTERRUPTED}], ts)
                continue
            if p["role"] == "user":
                if text.lstrip().startswith("<environment_context>"):
                    continue
                w.user_text(text, ts)
            else:
                assert p["role"] == "assistant", p["role"]
                w.assistant_block({"type": "text", "text": text}, ts)
        elif t == "reasoning":
            assert p.get("encrypted_content"), "reasoning item without encrypted_content"
            b64_id = base64.b64encode(p["id"].encode()).decode().rstrip("=")
            thinking = "\n\n".join(s["text"] for s in p.get("summary") or [])
            w.assistant_block({"type": "thinking", "thinking": thinking,
                               "signature": f"ccp:codex:v1:{b64_id}:{p['encrypted_content']}"}, ts)
        elif t == "custom_tool_call":
            w.assistant_block({"type": "tool_use", "id": p["call_id"], "name": p["name"], "input": {"code": p["input"]}}, ts)
        elif t == "function_call":
            w.assistant_block({"type": "tool_use", "id": p["call_id"], "name": p["name"], "input": json.loads(p["arguments"])}, ts)
        elif t in ("custom_tool_call_output", "function_call_output"):
            w.tool_result(p["call_id"], output_text(p["output"]), ts)
        else:
            raise ValueError(f"unhandled response_item type {t!r} at line {i + 1}")
    w.finish(lines[-1]["timestamp"])
    w.entries.append({"type": "custom-title", "customTitle": "sol", "sessionId": session_id})
    seed = proxy_state(lines, boundary_at, model, summary) if boundary_at is not None else None
    return w.entries, cwd, session_id, seed


def validate(entries):
    """Every tool_use must be answered before the next assistant message; uuids must chain."""
    seen = set()
    open_calls = set()
    last_msg_id = None
    for e in entries:
        if "uuid" not in e:
            continue
        assert e["parentUuid"] is None or e["parentUuid"] in seen, f"dangling parent at {e['uuid']}"
        seen.add(e["uuid"])
        if e["type"] == "assistant":
            mid = e["message"]["id"]
            if mid != last_msg_id:
                assert not open_calls, f"assistant message starts with unanswered calls {open_calls}"
                last_msg_id = mid
            block = e["message"]["content"][0]
            if block["type"] == "tool_use":
                open_calls.add(block["id"])
        elif e["type"] == "user" and isinstance(e["message"]["content"], list):
            for block in e["message"]["content"]:
                if block["type"] == "tool_result":
                    open_calls.discard(block["tool_use_id"])
    assert not open_calls, f"unanswered calls at end: {open_calls}"


def default_transcript_path(cwd: str, session_id: str) -> Path:
    return Path.home() / ".claude" / "projects" / project_slug(cwd) / f"{session_id}.jsonl"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rollout", type=Path)
    ap.add_argument("--summary", type=Path, help="compact summary text for the last Codex compaction (default: a fallback marker)")
    ap.add_argument("--seed-proxy-state", action="store_true",
                    help="write the Codex compaction item into claude-code-proxy's persisted state for this session")
    ap.add_argument("--proxy-state-dir", type=Path, default=Path.home() / ".local/state/claude-code-proxy",
                    help="claude-code-proxy state dir (default: ~/.local/state/claude-code-proxy)")
    ap.add_argument("--no-boundary", action="store_true", help="ignore compactions; emit the full history as live context")
    ap.add_argument("--session-id", help="defaults to the Codex session id")
    ap.add_argument("--cwd", help="defaults to the Codex session's cwd")
    ap.add_argument("--out", type=Path, help="defaults to ~/.claude/projects/<cwd slug>/<session id>.jsonl")
    ap.add_argument("--force", action="store_true", help="overwrite an existing output file")
    args = ap.parse_args()

    summary = args.summary.read_text() if args.summary else None
    transcript_path_for = (lambda cwd, sid: args.out) if args.out else default_transcript_path
    entries, cwd, session_id, seed = convert(args.rollout, args.session_id, args.cwd, summary, args.no_boundary,
                                             transcript_path_for)
    validate(entries)
    out = transcript_path_for(cwd, session_id)
    if out.exists() and not args.force:
        sys.exit(f"{out} exists; pass --force to overwrite")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries))
    kinds = {}
    for e in entries:
        k = e["type"] if e["type"] != "assistant" else "assistant:" + e["message"]["content"][0]["type"]
        kinds[k] = kinds.get(k, 0) + 1
    print(f"wrote {len(entries)} entries to {out}")
    print("  " + ", ".join(f"{k}={v}" for k, v in sorted(kinds.items())))
    if args.seed_proxy_state:
        assert seed is not None, "nothing to seed: no compaction boundary"
        state_dir = args.proxy_state_dir / "codex-compaction"
        state_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
        state_file = state_dir / f"{session_id}.json"
        state_file.write_text(json.dumps(seed))
        state_file.chmod(0o600)
        print(f"seeded proxy state {state_file} ({len(seed['native_history'])} native items)")
    print(f"resume from {cwd} with:  solclaude --resume {session_id}")


if __name__ == "__main__":
    main()
