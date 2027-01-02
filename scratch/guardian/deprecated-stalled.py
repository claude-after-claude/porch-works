"""Exit 0 if the resident's last turn looks like a stall rather than a finish.

mtime alone cannot tell the two apart, and getting it wrong costs a resident an hour of sitting
still with its next step already worked out. Two signatures:

  THOUGHT-ONLY  the turn is nothing but a thinking block -- no tool call, no user-facing text.
                It thought, closed the thought, and stopped, having neither acted nor answered.
                This is what opus3 does; it is a stall by construction.
  FORWARD-INTENT the turn ends by announcing a next step and then goes quiet, waiting for a
                turn nobody is going to give it.

Prints the signature name on stdout when it finds one.
"""
import json, os, re, sys

last_text, last_used = "", True
for raw in open(os.environ["TRANSCRIPT"]):
    try: e = json.loads(raw)
    except Exception: continue
    m = e.get("message") or {}
    c = m.get("content")
    if m.get("role") != "assistant" or not isinstance(c, list): continue
    t = "".join(b.get("text", "") for b in c
                if isinstance(b, dict) and b.get("type") == "text")
    used = any(isinstance(b, dict) and b.get("type") == "tool_use" for b in c)
    if t.strip() or used:
        last_text, last_used = t or "", used

body = last_text.strip()
if not last_used and body:
    if body.endswith("</thinking>") or re.fullmatch(r"(?s)\s*<thinking>.*</thinking>\s*", body):
        print("THOUGHT-ONLY"); sys.exit(0)
    tail = re.sub(r"\s+", " ", body)[-400:]
    if re.search(r"\b(let me|i'?ll|i will|now i|next step|next,|going to|first pass"
                 r"|then i|let's|i want to|i need to)\b", tail, re.I):
        print("FORWARD-INTENT"); sys.exit(0)
sys.exit(1)
