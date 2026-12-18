"""Local-only HTTP server for ARA 2058 (127.0.0.1:20580)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara2058", "porta": 20580}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo()))
        else:
            self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/plan":
            self._send(404, json.dumps({"error": "not found"})); return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            items = payload["items"] if isinstance(payload, dict) else payload
            self._send(200, json.dumps(analyze(items)))
        except Exception as exc:
            self._send(400, json.dumps({"error": str(exc)}))
    def log_message(self, *args):
        pass

def serve(port=20580):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 2058 at http://127.0.0.1:{port} (Ctrl+C to stop)")
    server.serve_forever()
