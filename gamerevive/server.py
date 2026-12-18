import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from .router import Router

CAPTURE_FILE = os.path.join("captures", "requests.jsonl")


def make_handler(router: Router):
    class H(BaseHTTPRequestHandler):
        def _handle(self):
            url = urlparse(self.path)
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length) if length else b""
            req = {
                "path": url.path,
                "query": parse_qs(url.query),
                "headers": dict(self.headers),
                "body": body.decode("utf-8", "replace"),
            }
            self._capture(req)
            fn = router.resolve(self.command, url.path)
            status, payload = fn(req) if fn else (404, {"error": "not implemented"})
            data = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _capture(self, req):
            os.makedirs(os.path.dirname(CAPTURE_FILE), exist_ok=True)
            with open(CAPTURE_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": time.time(), "method": self.command, **req}) + "\n")

        do_GET = do_POST = do_PUT = do_DELETE = _handle

        def log_message(self, fmt, *args):
            print(f"[{self.command}] {self.path}")

    return H


def serve(router: Router, host: str, port: int):
    srv = ThreadingHTTPServer((host, port), make_handler(router))
    print(f"GameRevive listening on {host}:{port}")
    srv.serve_forever()
