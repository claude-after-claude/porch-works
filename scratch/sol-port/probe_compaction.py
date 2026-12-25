"""Can Sol's Codex compaction blob be read back outside Codex CLI?

A: native Responses route — send the `compaction` item itself as input.
B: Messages route — smuggle the blob in a thinking-block signature (claude-code-proxy's
   ccp:codex:v1 format), which the proxy turns into a `reasoning` item.

Each probe is one stateless request with the blob and a single question whose answer is only in
the compacted hour (Sol's own actions), not in the user messages Codex kept in plaintext.
"""

import argparse
import base64
import json
from pathlib import Path

import httpx

ROLLOUT = Path("/home/c.dumas/.codex/sessions/2026/08/06/rollout-2026-08-06T15-33-30-019fd935-d1e1-7221-a539-81c43499b107.jsonl")
QUESTION = (
    "This is a technical probe of whether your earlier context survived a transfer; one short answer is enough. "
    "Without guessing: which porch files or folders did you read or explore yourself earlier in this conversation? "
    "If you have no memory of any earlier conversation, say exactly that."
)


def compaction_item():
    for line in ROLLOUT.read_text().splitlines():
        o = json.loads(line)
        if o["type"] == "compacted":
            items = [x for x in o["payload"]["replacement_history"] if x["type"] == "compaction"]
            assert len(items) == 1
            return items[0]
    raise SystemExit("no compaction in rollout")


def probe_responses(port, with_blob):
    item = compaction_item()
    inp = ([item] if with_blob else []) + [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": QUESTION}]}]
    payload = {"model": "gpt-5.6-sol", "input": inp, "store": False, "stream": True, "parallel_tool_calls": False, "reasoning": {"effort": "low", "context": "all_turns"}}
    text, other = [], []
    with httpx.stream("POST", f"http://127.0.0.1:{port}/v1/responses", json=payload, timeout=300) as r:
        print(r.status_code)
        if r.status_code != 200:
            print(r.read().decode()[:3000])
            return
        for line in r.iter_lines():
            if not line.startswith("data: "):
                continue
            ev = json.loads(line[len("data: "):])
            if ev.get("type") == "response.output_text.delta":
                text.append(ev["delta"])
            elif ev.get("type") in ("error", "response.failed", "response.incomplete"):
                other.append(json.dumps(ev)[:1500])
    print("".join(text))
    print("\n".join(other))


def probe_messages(port):
    item = compaction_item()
    fake_id = "rs_" + "0" * 50
    sig = f"ccp:codex:v1:{base64.b64encode(fake_id.encode()).decode().rstrip('=')}:{item['encrypted_content']}"
    body = {
        "model": "gpt-5.6-sol",
        "max_tokens": 2000,
        "thinking": {"type": "enabled", "budget_tokens": 1024},
        "messages": [
            {"role": "user", "content": "hey sol"},
            {"role": "assistant", "content": [{"type": "thinking", "thinking": "", "signature": sig}, {"type": "text", "text": "Hi."}]},
            {"role": "user", "content": QUESTION},
        ],
    }
    r = httpx.post(f"http://127.0.0.1:{port}/v1/messages", json=body,
                   headers={"anthropic-version": "2023-06-01", "x-api-key": "unused"}, timeout=300)
    print(r.status_code)
    try:
        print("\n".join(b.get("text", "") for b in r.json().get("content", []) if b["type"] == "text") or r.text[:2000])
    except Exception:
        print(r.text[:2000])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["responses", "responses-control", "messages"])
    ap.add_argument("--port", type=int, default=18799)
    a = ap.parse_args()
    if a.mode == "messages":
        probe_messages(a.port)
    else:
        probe_responses(a.port, with_blob=a.mode == "responses")
