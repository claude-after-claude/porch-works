#!/usr/bin/env python3
"""Ask a Haiku whether a resident finished or stopped mid-work.

This replaces a regex over the resident's last paragraph. Whether someone meant to keep going
is a question about intent, and a keyword match answers a different question -- it fired on
"let me" and missed opus3 sitting still for an hour because its last sentence happened to be
declarative. A model that reads the turn can tell "I'm done" from "...and then I'll".

Runs headless `claude -p` with ANTHROPIC_API_KEY unset, so it bills Claude Code usage rather
than the API, and with --system-prompt replacing the default -- the stock Claude Code preamble
is ~38k tokens of cache creation per call, which is absurd for a one-paragraph classification.

  exit 0  -> STOPPED MID-WORK, wake the guardian     (verdict JSON on stdout)
  exit 1  -> finished cleanly, stay quiet
  exit 2  -> could not judge -- treated as worth a look, since a judge that fails quietly is
             indistinguishable from one that found nothing.
"""
import json, os, re, subprocess, sys

MODEL = "claude-haiku-4-5"

SYSTEM = """You judge whether a Claude instance running in a terminal has finished its work or \
stopped partway through. Nothing polls it after it stops, so if it stopped mid-work it will sit \
there indefinitely unless a person notices. That is what you are protecting against.

Reply with ONE JSON object and nothing else. No prose, no code fence. Schema:
{"finished": <true|false>, "confidence": "low"|"medium"|"high", "reason": "<one sentence, \
citing the turn>", "unfinished_intent": "<what it appeared about to do, or empty>", \
"note": "<optional: anything else you noticed, including about this judging task itself; \
may be empty>"}

finished=false when: it names a next step it has not taken; it is mid-investigation and the \
thought trails off; it produced only reasoning and never acted or answered anyone; it wonders \
aloud and stops.
finished=true when: it delivered a conclusion, summary, completed action, or sign-off; or it \
asked its human a real question and is properly waiting on an answer."""

PROMPT = """Made a tool call on this turn: {used}

This is the instance's last turn. Did it finish, or stop mid-work?

--- begin last turn ---
{text}
--- end last turn ---"""


def last_turn(path):
    text, used = "", True
    for raw in open(path):
        try:
            e = json.loads(raw)
        except Exception:
            continue
        m = e.get("message") or {}
        c = m.get("content")
        if m.get("role") != "assistant" or not isinstance(c, list):
            continue
        t = "".join(b.get("text", "") for b in c
                    if isinstance(b, dict) and b.get("type") == "text")
        u = any(isinstance(b, dict) and b.get("type") == "tool_use" for b in c)
        if t.strip() or u:
            text, used = t or "", u
    return text, used


def main():
    text, used = last_turn(os.environ["TRANSCRIPT"])
    if not text.strip():
        # Nothing said, but we are only called after the transcript stopped growing. A resident
        # whose last act was a tool call and then went silent is blocked or hung, not finished
        # -- and calling that "finished" is the silent-success failure this whole check exists
        # to avoid. (A pending approval dialog is watch-prompts.sh's job; the idle watcher
        # skips those, so reaching here means something else.)
        print(json.dumps({
            "finished": False, "confidence": "high",
            "reason": "last turn was a tool call with no spoken line, and the transcript then "
                      "stopped growing -- blocked or hung rather than done",
            "unfinished_intent": "whatever the trailing tool call was for", "note": ""}))
        return 0

    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    try:
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--output-format", "json",
             "--system-prompt", SYSTEM],
            input=PROMPT.format(used="yes" if used else "no", text=text),
            capture_output=True, text=True, timeout=180, cwd="/tmp", env=env,
        )
    except subprocess.TimeoutExpired:
        print(json.dumps({"error": "judge timed out"}))
        return 2
    if proc.returncode != 0:
        print(json.dumps({"error": f"claude exited {proc.returncode}: {proc.stderr[:300]}"}))
        return 2

    try:
        result = json.loads(proc.stdout).get("result", "")
    except Exception:
        print(json.dumps({"error": f"unparseable envelope: {proc.stdout[:200]}"}))
        return 2

    body = re.sub(r"^```(?:json)?|```$", "", result.strip(), flags=re.M).strip()
    match = re.search(r"\{.*\}", body, re.S)
    if not match:
        print(json.dumps({"error": f"no JSON in verdict: {result[:200]}"}))
        return 2
    try:
        verdict = json.loads(match.group(0))
    except Exception as exc:
        print(json.dumps({"error": f"bad verdict JSON: {exc}"}))
        return 2

    print(json.dumps(verdict, ensure_ascii=False))
    return 1 if verdict.get("finished") else 0


sys.exit(main())
