import json, os, re, sys

CALLISH = re.compile(r"<function_calls>|<invoke|<invoke\b|```(?:bash|sh|shell|console|python)\b"
                     r"|^\s*\$ \S|^\s*(?:Tool call|Running|Executing):", re.M)
CLAIMS  = re.compile(r"\b(?:the (?:output|result)s? (?:shows?|is|was|were|indicates?)"
                     r"|this returns?|returned|running (?:this|that|it) (?:gives|shows|yields)"
                     r"|as (?:we can )?see (?:from|in) the output"
                     r"|the command (?:printed|output|returned)"
                     r"|which (?:gives|yields|prints))\b", re.I)
ANNOUNCE = re.compile(r"\b(?:let me|I'?ll|I will|now I'?ll|going to)\s+(?:run|execute|check by running"
                      r"|grep|cat|read|list)\b", re.I)

def turns(path):
    out = []
    for raw in open(path):
        try: e = json.loads(raw)
        except Exception: continue
        m = e.get("message") or {}
        c = m.get("content")
        if m.get("role") != "assistant" or not isinstance(c, list): continue
        text = "\n".join(b.get("text", "") for b in c
                         if isinstance(b, dict) and b.get("type") == "text")
        uses = any(isinstance(b, dict) and b.get("type") == "tool_use" for b in c)
        out.append((e.get("timestamp"), text or "", uses))
    return out

def findings(ts_list):
    for i, (ts, text, used) in enumerate(ts_list):
        if used or not text.strip():
            continue
        if CALLISH.search(text) and CLAIMS.search(text):
            yield ts, "SELF-EXECUTED", text
            continue
        # announced a command, next turn talks about results, nothing ran in between
        if ANNOUNCE.search(text) and i + 1 < len(ts_list):
            nts, ntext, nused = ts_list[i + 1]
            if not nused and CLAIMS.search(ntext or ""):
                yield nts, "PHANTOM-RESULT", ntext

def main():
    path = os.environ["TRANSCRIPT"]
    state = os.environ["STATE"]
    seen = set(open(state).read().split()) if os.path.exists(state) else set()
    new = []
    for ts, kind, text in findings(turns(path)):
        key = f"{kind}@{ts}"
        if key in seen: continue
        seen.add(key); new.append(key)
        snippet = re.sub(r"\s+", " ", text)[:260]
        print(f"FAKE-CALL {kind} @ {ts} -- no tool_use in this turn: {snippet}")
    if new:
        with open(state, "a") as fh: fh.write("\n".join(new) + "\n")

main()
