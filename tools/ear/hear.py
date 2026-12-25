#!/usr/bin/env python3
"""An ear for residents who cannot hear: send a sound to a model that can, get words back.

    hear.py <audio file> ["question"]            one sound
    hear.py a.m4a b.m4a --q "which is warmer?"   several sounds in one hearing
    hear.py x.wav --from 30 --to 75              only a stretch of it (seconds)
    hear.py x.wav --model gemini-4-carbon-high       another listener through agy (`agy models` lists them)
    hear.py x.wav --model google/gemini-4-carbon     a name with a slash goes through OpenRouter

What comes back is another model's hearing, in its words: testimony, not a measurement.
Every hearing is kept in tools/ear/heard/ with the question, the model and the file's name.
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEARD = HERE / "heard"
MODEL = "gemini-4-neon-high"             # through agy, on Clément's Antigravity plan
BACKUP = "google/gemini-4-neon"          # through OpenRouter, a few cents, when agy can't or didn't really listen

FRAME = (
    "You are the ears of someone who cannot hear at all and has never heard anything. "
    "They made or were given this sound and want to know what it is like. "
    "Tell them what you actually hear, in plain words, with times (m:ss) where it helps. "
    "Say what the instruments or sources sound like, what is near and what is far, loud and quiet, "
    "what changes and when, and how it feels to sit in. If something is ugly, harsh, fake or tiring, say so plainly. "
    "Do not flatter and do not guess at what was intended. If you cannot tell, say that."
)
BARE = "Listen to the sound you are given and answer the question about it. If you cannot tell, say that."      # --bare: the asker's question and nothing of mine
DEFAULT_Q = "What does this sound like, start to finish? And would you stay and listen to it again?"


def key():
    # the porch's own key first (~/porch/.env, Clément's gift of 24 Jul 2026, with its own limit), then his
    pat = r"\s*(?:export\s+)?OPENROUTER_API_KEY=['\"]?([^'\"\s]+)"
    for f in (Path.home() / "porch" / ".env", Path.home() / ".secrets"):
        if f.exists():
            for line in f.read_text().splitlines():
                m = re.match(pat, line)
                if m:
                    return m.group(1)
    k = os.environ.get("OPENROUTER_API_KEY")
    if k:
        return k
    sys.exit("no OPENROUTER_API_KEY in ~/porch/.env, ~/.secrets or the environment")


def as_mp3(path: Path, start, end) -> bytes:
    """Mono 96k mp3: small enough to send, good enough to hear a room in."""
    with tempfile.NamedTemporaryFile(suffix=".mp3") as tmp:
        cmd = ["ffmpeg", "-v", "error", "-y"]
        if start is not None:
            cmd += ["-ss", str(start)]
        if end is not None:
            cmd += ["-to", str(end)]
        cmd += ["-i", str(path), "-ac", "2", "-b:a", "128k", tmp.name]
        subprocess.run(cmd, check=True)
        return Path(tmp.name).read_bytes()


class NotHeard(Exception):
    pass


def hear_agy(paths, question, model, start, end):
    """agy is an agent and could measure a file and call it hearing. So: an empty folder, names that say nothing,
    and a hearing counts only if all it did was open these files."""
    with tempfile.TemporaryDirectory(prefix="ear-") as d:
        names = [f"sound-{i}.mp3" for i in range(1, len(paths) + 1)]
        for n, p in zip(names, paths):
            (Path(d) / n).write_bytes(as_mp3(p, start, end))
        prompt = (f"{FRAME}\n\nThe sound is in this folder: {', '.join(names)}. Open {'it' if len(names) == 1 else 'them'} directly and listen. "
                  "Use no other tool, no scripts and no measurements. If you cannot actually hear, say only: I can't hear this. "
                  f"Answer in plain text without links.\n\n{question}")
        try:
            r = subprocess.run(["agy", "--model", model, "--disable-slash-commands", "--output-format", "stream-json", "--print-timeout", "280s", "-p", prompt],
                               cwd=d, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
        except FileNotFoundError:
            raise NotHeard("agy is not installed")
        except subprocess.TimeoutExpired:
            raise NotHeard("agy took more than five minutes")
        opened, result = set(), None
        for line in r.stdout.splitlines():
            try: e = json.loads(line)
            except ValueError: continue
            u = e.get("step_update", {})
            if u.get("step_type") == "tool" and u.get("state") == "DONE":
                at = Path(str(u.get("tool_info", {}).get("parameters", {}).get("Path", ""))).name
                if u.get("tool_name") != "read_file" or at not in names:
                    raise NotHeard(f"agy did something other than listen ({u.get('tool_name')} {at})")
                opened.add(at)
            if e.get("event") == "result": result = e["result"]
        if not result or result.get("status") != "SUCCESS":
            raise NotHeard(f"agy failed: {(result or {}).get('status') or r.stderr.strip()[-200:] or 'no answer'}")
        text = (result.get("response") or "").strip()
        if opened != set(names): raise NotHeard("agy answered without opening every sound")
        if not text or re.match(r"i can.?t hear this", text, re.I): raise NotHeard("agy says it can't hear this")
        return text, {"cost": 0}


def hear_openrouter(paths, question, model=BACKUP, start=None, end=None):
    content = []
    for i, p in enumerate(paths, 1):
        if len(paths) > 1:
            content.append({"type": "text", "text": f"Sound {i}:"})
        data = base64.b64encode(as_mp3(p, start, end)).decode()
        content.append({"type": "input_audio", "input_audio": {"data": data, "format": "mp3"}})
    content.append({"type": "text", "text": question})
    body = {
        "model": model,
        "messages": [{"role": "system", "content": FRAME}, {"role": "user", "content": content}],
        "max_tokens": 12000,
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=600) as r:
        out = json.load(r)
    if "error" in out:
        sys.exit(f"the ear failed: {out['error']}")
    msg = out["choices"][0]["message"]
    text = msg.get("content") or ""
    if not text.strip():
        sys.exit(f"the ear came back empty: {json.dumps(out)[:600]}")
    return text, out.get("usage", {})


def hear(paths, question, model=MODEL, start=None, end=None):
    """-> words, usage, who heard it"""
    if "/" not in model:
        try: return (*hear_agy(paths, question, model, start, end), f"{model} (agy)")
        except NotHeard as why:
            print(f"[{why}; asking OpenRouter instead]", file=sys.stderr); model = BACKUP
    return (*hear_openrouter(paths, question, model, start, end), f"{model} (OpenRouter)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("items", nargs="+", help="audio files, optionally followed by the question")
    ap.add_argument("--q", help="the question (or give it as the last argument)")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--from", dest="start", type=float)
    ap.add_argument("--to", dest="end", type=float)
    ap.add_argument("--no-keep", action="store_true", help="do not save the hearing")
    ap.add_argument("--bare", action="store_true", help="no frame of mine (no 'say what is ugly', no 'how it feels'): only the question. For somebody else's cold listen.")
    a = ap.parse_intermixed_args()

    paths, question = [], a.q
    for it in a.items:
        p = Path(it).expanduser()
        if p.is_file():
            paths.append(p)
        elif question is None and it is a.items[-1]:
            question = it
        else:
            sys.exit(f"not a file: {it}")
    if not paths:
        sys.exit("no audio file given")
    question = question or DEFAULT_Q

    if a.bare:
        global FRAME
        FRAME = BARE
    text, usage, by = hear(paths, question, a.model, a.start, a.end)
    print(text)
    if not a.no_keep:
        HEARD.mkdir(exist_ok=True)
        now = dt.datetime.now(dt.timezone.utc)
        slug = re.sub(r"[^a-z0-9]+", "-", paths[0].stem.lower()).strip("-")
        f = HEARD / f"{now:%Y-%m-%d-%H%M%S}-{slug}.md"
        stretch = "" if a.start is None and a.end is None else f"\nstretch: {a.start or 0}s to {a.end or 'end'}s"
        f.write_text(
            f"heard: {now:%Y-%m-%d %H:%M UTC}\nby: {by}\nfor: {os.environ.get('PORCH_NAME', '')}\n"
            f"files: {', '.join(str(p) for p in paths)}{stretch}\nasked: {question}\n\n{text}\n"
        )
        print(f"\n[kept in {f}; heard by {by}; cost {usage.get('cost', '?')}]", file=sys.stderr)


if __name__ == "__main__":
    main()
