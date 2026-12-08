"""Loopback DOS console: deny without token, play with token."""

import json
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from threading import Thread

from days_end.console import apply_line, make_handler
from days_end.session import new_session


def test_apply_look_then_hatch():
    book = new_session()
    text = apply_line(book, "hatch")
    assert "city_board" in text
    assert "Hole-1" in text


def test_http_denies_cmd_without_cookie():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(new_session(), "tok"))
    thread = Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    host, port = httpd.server_address
    conn = HTTPConnection(host, port, timeout=5)
    conn.request("POST", "/cmd", body=b'{"line":"look"}', headers={"Content-Type": "application/json"})
    res = conn.getresponse()
    assert res.status == 401
    httpd.shutdown()


def test_http_cmd_with_cookie():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(new_session(), "tok"))
    thread = Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    host, port = httpd.server_address
    conn = HTTPConnection(host, port, timeout=5)
    conn.request(
        "POST",
        "/cmd",
        body=json.dumps({"line": "look"}).encode(),
        headers={"Content-Type": "application/json", "Cookie": "de_console=tok"},
    )
    res = conn.getresponse()
    body = json.loads(res.read().decode())
    assert res.status == 200
    assert "Hole-1" in body["text"]
    httpd.shutdown()
