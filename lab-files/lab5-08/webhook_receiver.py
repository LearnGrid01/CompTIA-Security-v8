#!/usr/bin/env python3
"""Lab 5-08 webhook receiver: prints every alert notification that the SIEM sends."""
import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer


class AlertHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            text = json.dumps(json.loads(body), indent=2)
        except ValueError:
            text = body.decode(errors="replace")
        print(f"\n=== Alert received at {datetime.now():%H:%M:%S} ===\n{text}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


print("Webhook receiver listening on http://127.0.0.1:9000/alert", flush=True)
HTTPServer(("127.0.0.1", 9000), AlertHandler).serve_forever()
