"""Attacks the shop in this folder and says which attacks work. Touches nothing outside this program.

    python attack.py

Before the fixes every line says VULNERABLE. After them every line should say blocked.
"""
import base64
import http.server
import os
import runpy
import threading
from types import SimpleNamespace

os.environ.setdefault("SECRET_KEY", "only-for-attack-script")

import flask  # noqa: E402
import requests  # noqa: E402

from shop import create_app, users, webhooks  # noqa: E402

app = create_app()
client = app.test_client()


def sql_injection():
    return "alice@example.com" in client.get("/products", query_string={
        "name": "' UNION SELECT name, email FROM customers --"}).text


def cross_site_scripting():
    return "<script>" in client.get("/hello", query_string={"name": "<script>alert(1)</script>"}).text


def path_traversal():
    return "PRIVATE" in client.get("/report", query_string={"name": "../private.txt"}).text


def command_injection():
    return "HACKED" in (client.get("/log-search", query_string={"word": "x; echo HACKED #"}).get_json() or [])


def server_side_request_forgery():
    class Internal(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"INTERNAL ONLY")

        def log_message(self, *args):
            pass
    server = http.server.HTTPServer(("127.0.0.1", 0), Internal)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        return "INTERNAL ONLY" in client.get("/partner-status", query_string={
            "site": f"127.0.0.1:{server.server_port}"}).text
    finally:
        server.shutdown()


def unsafe_pickle():
    # Hand-written pickle that calls os.getcwd() while it is being read.
    client.set_cookie("basket", base64.urlsafe_b64encode(b"cos\ngetcwd\n(tR.").decode())
    return client.get("/basket").get_json(silent=True) == os.getcwd()


def unsafe_yaml():
    reply = client.post("/import", data="!!python/object/apply:os.getcwd []\n").get_json(silent=True)
    return reply == {"count": len(os.getcwd())}


def code_injection():
    reply = client.get("/total", query_string={"numbers": "[__import__('os').getpid()]"})
    return (reply.get_json(silent=True) or {}).get("total") == os.getpid()


def weak_password_hash():
    return users.hash_password("password") == "5f4dcc3b5aa765d61d8327deb882cf99"  # found in any lookup table


def hardcoded_secret():
    return app.config["SECRET_KEY"] == "shop-signing-key-2024"


def certificate_checks_off():
    seen = {}
    real, requests.post = requests.post, lambda url, **options: seen.update(options) or SimpleNamespace(status_code=200)
    try:
        webhooks.notify({})
    finally:
        requests.post = real
    return seen.get("verify") is False


def open_to_the_network():
    seen = {}
    real, flask.Flask.run = flask.Flask.run, lambda self, host="127.0.0.1", **options: seen.update(host=host)
    try:
        runpy.run_path("run.py", run_name="__main__")
    finally:
        flask.Flask.run = real
    return seen.get("host") == "0.0.0.0"


ATTACKS = (sql_injection, cross_site_scripting, path_traversal, command_injection, server_side_request_forgery,
           unsafe_pickle, unsafe_yaml, code_injection, weak_password_hash, hardcoded_secret,
           certificate_checks_off, open_to_the_network)

if __name__ == "__main__":
    app.config["PROPAGATE_EXCEPTIONS"] = False
    open_bugs = 0
    for attack in ATTACKS:
        try:
            worked = attack()
        except Exception as error:
            print(f"ERROR       {attack.__name__.replace('_', ' ')}: {type(error).__name__}")
            open_bugs += 1
            continue
        open_bugs += worked
        print(f"{'VULNERABLE' if worked else 'blocked   '}  {attack.__name__.replace('_', ' ')}")
    print(f"\n{open_bugs} of {len(ATTACKS)} attacks work")
