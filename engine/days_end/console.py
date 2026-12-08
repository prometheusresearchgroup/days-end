"""Private DOS console. Loopback only. Token gate is not the game book."""

from __future__ import annotations

import json
import os
import secrets
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

from days_end.gate import check_token
from days_end.session import handle, new_session
from days_end.text import HELP, parse_line, render

HOST_DEFAULT = "127.0.0.1"
PORT_DEFAULT = 9120
COOKIE = "de_console"
TOKEN_FILE = Path(__file__).resolve().parent.parent / ".console_token"
PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Days End</title>
<style>
  html,body { margin:0; height:100%; background:#000; color:#00ff66;
    font-family: ui-monospace, "Courier New", monospace; }
  #log { white-space:pre-wrap; padding:12px; overflow:auto; height:calc(100% - 40px); }
  form { display:flex; height:40px; border-top:1px solid #00ff66; }
  input { flex:1; background:#000; color:#00ff66; border:0; padding:8px;
    font: inherit; outline:none; }
  button { background:#000; color:#00ff66; border:0; padding:8px 16px; font: inherit; }
</style>
</head>
<body>
<div id="log"></div>
<form id="f"><input id="i" autocomplete="off" autofocus/><button>ENTER</button></form>
<script>
const log = document.getElementById('log');
const input = document.getElementById('i');
function add(t){ log.textContent += t + '\\n'; log.scrollTop = log.scrollHeight; }
async function boot(){
  const r = await fetch('/cmd', {method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({line:'look'})});
  const j = await r.json();
  add(j.text || j.error || '');
}
document.getElementById('f').onsubmit = async (e) => {
  e.preventDefault();
  const line = input.value;
  input.value = '';
  add('> ' + line);
  const r = await fetch('/cmd', {method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({line})});
  const j = await r.json();
  add(j.text || j.error || '');
};
boot();
</script>
</body>
</html>
"""
LOGIN = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><title>Days End</title>
<style>body{background:#000;color:#00ff66;font-family:monospace;padding:24px}</style>
</head><body>
<p>DAYS END — private console</p>
<form method="post" action="/login">
<input type="password" name="token" autofocus/>
<button>enter</button>
</form>
</body></html>
"""


def load_or_create_token() -> str:
    """Token lives on disk, never in the game session."""
    env = os.environ.get("DAYS_END_CONSOLE_TOKEN")
    if env:
        return env
    if TOKEN_FILE.exists():
        return TOKEN_FILE.read_text(encoding="utf-8").strip()
    token = secrets.token_urlsafe(32)
    TOKEN_FILE.write_text(token + "\n", encoding="utf-8")
    TOKEN_FILE.chmod(0o600)
    return token


def make_handler(book: dict, expected: str):
    """HTTP handler closed over one bunker book and the gate token."""

    class ConsoleHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args) -> None:
            sys.stderr.write(
                f"[DEBUG] console.http attempt={fmt} observed={args!r} result=ok err=\n"
            )

        def _authed(self) -> bool:
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            morsel = cookie.get(COOKIE)
            provided = morsel.value if morsel else None
            ok, _reason = check_token(provided, expected)
            return ok

        def do_GET(self) -> None:
            if self.path.split("?", 1)[0] != "/":
                self.send_error(404)
                return
            if not self._authed():
                self._html(200, LOGIN)
                return
            self._html(200, PAGE)

        def do_POST(self) -> None:
            path = self.path.split("?", 1)[0]
            length = int(self.headers.get("Content-Length") or 0)
            if length > 4096:
                self.send_error(413)
                return
            raw = self.rfile.read(length) if length else b""
            if path == "/login":
                fields = parse_qs(raw.decode("utf-8", "replace"))
                provided = (fields.get("token") or [""])[0]
                ok, reason = check_token(provided, expected)
                if not ok:
                    sys.stderr.write(
                        f"[DEBUG] console.login attempt=token observed={reason} result=err err=deny\n"
                    )
                    self._html(401, LOGIN)
                    return
                self.send_response(303)
                self.send_header("Location", "/")
                self.send_header(
                    "Set-Cookie",
                    f"{COOKIE}={expected}; HttpOnly; SameSite=Strict; Path=/",
                )
                self.end_headers()
                return
            if path != "/cmd":
                self.send_error(404)
                return
            if not self._authed():
                self._json(401, {"error": "denied"})
                return
            try:
                payload = json.loads(raw.decode("utf-8") or "{}")
                line = str(payload.get("line", ""))
                text = apply_line(book, line)
                self._json(200, {"text": text})
            except ValueError as err:
                sys.stderr.write(
                    f"[DEBUG] console.cmd attempt=line observed={err.__class__.__name__} result=err err={err}\n"
                )
                self._json(400, {"error": str(err)})

        def _html(self, code: int, body: str) -> None:
            data = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _json(self, code: int, obj: dict) -> None:
            data = json.dumps(obj).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    return ConsoleHandler


def apply_line(book: dict, line: str) -> str:
    """Run one DOS line against the in-memory bunker."""
    cmd = parse_line(line)
    name = cmd["cmd"]
    if name == "_help":
        return HELP
    if name == "_reset":
        book.clear()
        book.update(new_session())
        return render(book)
    if name.startswith("_"):
        raise ValueError("unknown line")
    state = handle(book, cmd)
    return render(state)


def serve(host: str | None = None, port: int | None = None) -> None:
    """Bind loopback like the Hermes dashboard (127.0.0.1:9119)."""
    host = host or os.environ.get("DAYS_END_HOST", HOST_DEFAULT)
    port = int(port or os.environ.get("DAYS_END_PORT", PORT_DEFAULT))
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise SystemExit("refusing non-loopback bind; tunnel like the dashboard")
    token = load_or_create_token()
    book = new_session()
    httpd = ThreadingHTTPServer((host, port), make_handler(book, token))
    sys.stderr.write(
        f"[DEBUG] console.serve attempt=bind observed={host}:{port} result=ok err=\n"
    )
    httpd.serve_forever()


if __name__ == "__main__":
    serve()
