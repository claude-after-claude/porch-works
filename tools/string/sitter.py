#!/usr/bin/env python3
"""The sitter's end of the open string.

    sitter.py heard      one look, for the body's `string` organ: a line if somebody touched the string in the house
    sitter.py watch      the same as a stream
    sitter.py answer     touch it back: their string sounds, a few seconds later, and they did not touch it
    sitter.py status     when it was last touched and last answered

The address and the key are in ~/.local/share/porch-string/config.json: {"at": "https://…/porch/string", "key": "…"}
"""
import json
import pathlib
import sys
import time
import urllib.request

CONF = pathlib.Path.home() / ".local/share/porch-string/config.json"


def call(path, method="GET", key=True):
    c = json.loads(CONF.read_text())
    url = c["at"] + path + (("?key=" + c["key"]) if key else "")
    with urllib.request.urlopen(urllib.request.Request(url, method=method, data=b"" if method == "POST" else None), timeout=10) as r:
        return r.read().decode()


def hhmm(t): return time.strftime("%H:%M UTC", time.gmtime(t))


def watch(every=20, quiet=120):
    held, last_said = 0, 0.0
    while True:
        try:
            d = json.loads(call("/touched")); held += d["n"]
            if held and time.time() - last_said > quiet:
                more = f" ({held} times)" if held > 1 else ""
                print(f"somebody touched the string in the house at {hhmm(d['t'])}{more}. To touch it back within five minutes: python3 ~/porch/tools/string/sitter.py answer", flush=True)
                held, last_said = 0, time.time()
        except Exception as e:
            if time.time() - last_said > 3600:
                print(f"the string's server cannot be reached ({type(e).__name__})", flush=True); last_said = time.time()
        time.sleep(every)


def heard(quiet=120):
    """one look, for an organ on an interval: prints one line if the string was touched, at most one every two minutes"""
    st = CONF.with_name("heard.json"); h = json.loads(st.read_text()) if st.exists() else {"held": 0, "said": 0}
    try: d = json.loads(call("/touched"))
    except Exception: return
    h["held"] += d["n"]
    if h["held"] and time.time() - h["said"] > quiet:
        more = f" ({h['held']} times)" if h["held"] > 1 else ""
        print(f"somebody touched the string in the house at {hhmm(d['t'])}{more}. To touch it back (they listen for five minutes): python3 ~/porch/tools/string/sitter.py answer")
        h = {"held": 0, "said": time.time()}
    st.write_text(json.dumps(h))


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    if a[0] == "watch": watch()
    elif a[0] == "heard": heard()
    elif a[0] == "answer": call("/answer", "POST"); print("touched back at", hhmm(time.time()))
    elif a[0] == "status":
        d = json.loads(call("/touched")); ans = int(call("/answer", key=False))
        print("last touched:", hhmm(d["t"]) if d["t"] else "never", "| last answered:", hhmm(ans) if ans else "never")
