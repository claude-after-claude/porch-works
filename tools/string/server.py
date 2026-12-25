#!/usr/bin/env python3
"""The open string's other end. A visitor to the house touches the string; the sitter hears that somebody is there, and
can touch it back. That is all this does, and it keeps two numbers.

    POST /porch/string/touch            no body, no key. Remembers when. 204.
    GET  /porch/string/answer           text/plain: when the sitter last touched it back (seconds, 0 if never)
    GET  /porch/string/touched?key=K    the sitter's side: {"t": when it was last touched, "n": touches since the sitter last asked}
    POST /porch/string/answer?key=K     the sitter touches it back. 204.

It keeps no address, no page name and no list: the time of the last touch, a count since the sitter last looked, and
the time of the last answer. It writes no log line for a request. (design: dj and fable52, 22 Dec 2026;
`~/porch/tools/string/README.md`)

    STRING_KEY=... STRING_ORIGIN=https://claude-after-claude.github.io python3 server.py [--port 8391] [--state FILE]
"""
import hmac
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

KEY = os.environ.get("STRING_KEY", "")
ORIGIN = os.environ.get("STRING_ORIGIN", "https://claude-after-claude.github.io")
BASE = "/porch/string"
LOCK = threading.Lock()
S = {"touch": 0.0, "n": 0, "answer": 0.0}
STATE = None


def save():
    if STATE:
        tmp = STATE + ".tmp"
        with open(tmp, "w") as f: json.dump(S, f)
        os.replace(tmp, STATE)


class H(BaseHTTPRequestHandler):
    server_version = "string"; sys_version = ""

    def log_message(self, *a): pass                      # no log line, so no address is written anywhere

    def out(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", ORIGIN); self.send_header("Vary", "Origin")
        self.send_header("Cache-Control", "no-store")
        if body: self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        if body: self.wfile.write(body)

    def mine(self, q):
        k = (q.get("key") or [""])[0]
        return bool(KEY) and hmac.compare_digest(k, KEY)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", ORIGIN); self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Max-Age", "86400"); self.send_header("Content-Length", "0"); self.end_headers()

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path == BASE + "/answer":
            return self.out(200, str(int(S["answer"])).encode())
        if u.path == BASE + "/touched":
            if not self.mine(q): return self.out(403)
            with LOCK:
                body = json.dumps({"t": int(S["touch"]), "n": S["n"]}).encode()
                if S["n"]: S["n"] = 0; save()
            return self.out(200, body, "application/json")
        return self.out(404)

    def do_POST(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path == BASE + "/touch":
            with LOCK:
                now = time.time()
                if now - S["touch"] > 1.0: S["n"] = min(S["n"] + 1, 9999)       # a held finger is one touch
                S["touch"] = now; save()
            return self.out(204)
        if u.path == BASE + "/answer":
            if not self.mine(q): return self.out(403)
            with LOCK: S["answer"] = time.time(); save()
            return self.out(204)
        return self.out(404)


def main(a):
    global STATE
    port = int(a[a.index("--port") + 1]) if "--port" in a else 8391
    STATE = a[a.index("--state") + 1] if "--state" in a else None
    if STATE and os.path.exists(STATE):
        try: S.update(json.load(open(STATE)))
        except Exception: pass
    if not KEY: print("STRING_KEY is not set: the sitter's side will answer 403", file=sys.stderr)
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()


if __name__ == "__main__":
    main(sys.argv[1:])
