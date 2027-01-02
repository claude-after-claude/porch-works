#!/usr/bin/env python3
"""Stand-in for the Codex upstream: records each request body and refuses it, runs no model.
  stub.py <port> <out dir> [status, default 400] [error message]"""
import json
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
STATUS = int(sys.argv[3]) if len(sys.argv) > 3 else 400
MESSAGE = sys.argv[4] if len(sys.argv) > 4 else "capture stub: no model behind this"


class Handler(BaseHTTPRequestHandler):
    def _record(self):
        n = int(self.headers.get("content-length") or 0)
        body = self.rfile.read(n) if n else b""
        name = OUT / f"{time.time_ns()}-{self.command}.json"
        headers = {k: ("<redacted>" if k.lower() in ("authorization", "cookie") else v) for k, v in self.headers.items()}
        name.write_text(json.dumps({"path": self.path, "headers": headers, "body": body.decode("utf-8", "replace")}))
        kind = "usage_limit_reached" if STATUS == 429 else "invalid_request_error"
        msg = json.dumps({"error": {"message": MESSAGE, "type": kind}}).encode()
        self.send_response(STATUS)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(msg)))
        self.end_headers()
        self.wfile.write(msg)

    do_POST = do_GET = _record

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
