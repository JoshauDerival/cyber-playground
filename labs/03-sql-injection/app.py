#!/usr/bin/env python3
"""DELIBERATELY VULNERABLE web app for practising SQL injection.

!! Do not deploy this anywhere. It only listens on 127.0.0.1 (your own machine). !!

Run:   python app.py
Open:  http://127.0.0.1:8003
"""
import html
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST, PORT = "127.0.0.1", 8003


def make_db() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.executescript(
        """
        CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT);
        INSERT INTO users (username, password, role) VALUES
            ('admin', 'x9$Lq!vB7#rT2wZp', 'admin'),
            ('jdoe',  'correcthorse',     'user'),
            ('guest', 'guest',            'user');

        CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL);
        INSERT INTO products (name, price) VALUES
            ('USB Rubber Duck', 49.99), ('Lock Pick Set', 29.95),
            ('WiFi Adapter', 34.50),    ('Raspberry Pi', 59.00);

        -- Nothing on the site reads this table... or does it?
        CREATE TABLE secrets (id INTEGER PRIMARY KEY, note TEXT);
        INSERT INTO secrets (note) VALUES
            ('backup codes rotated'),
            ('FLAG{un10n_s3l3ct_dump3d_1t_4ll}');
        """
    )
    return db


DB = make_db()

PAGE = """<!doctype html><html><head><title>Hackme Shop</title>
<style>body{{font-family:sans-serif;max-width:720px;margin:2rem auto}}
pre{{background:#eee;padding:.5rem;white-space:pre-wrap}}</style></head><body>
<h1>Hackme Shop</h1>
<p><a href="/">Login</a> | <a href="/search">Product search</a></p>
{body}
</body></html>"""

LOGIN_FORM = """<h2>Staff login</h2>
<form method="post" action="/login">
  <input name="username" placeholder="username"> <input name="password" type="password" placeholder="password">
  <button>Log in</button>
</form>"""

SEARCH_FORM = """<h2>Product search</h2>
<form method="get" action="/search"><input name="q" value="{q}"> <button>Search</button></form>"""


class Handler(BaseHTTPRequestHandler):
    def send_page(self, body: str, status: int = 200) -> None:
        data = PAGE.format(body=body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def debug(self, query: str) -> str:
        # Showing the query helps you learn. Real apps should never do this!
        return f"<p><small>SQL ran:</small></p><pre>{html.escape(query)}</pre>"

    def do_GET(self) -> None:
        url = urlparse(self.path)
        if url.path == "/":
            self.send_page(LOGIN_FORM)
        elif url.path == "/search":
            q = parse_qs(url.query).get("q", [""])[0]
            body = SEARCH_FORM.format(q=html.escape(q))
            if q:
                # VULNERABLE: user input is pasted straight into the SQL string.
                query = f"SELECT name, price FROM products WHERE name LIKE '%{q}%'"
                body += self.debug(query)
                try:
                    rows = DB.execute(query).fetchall()
                    body += "<ul>" + "".join(
                        f"<li>{html.escape(str(r[0]))} - ${html.escape(str(r[1]))}</li>" for r in rows
                    ) + "</ul>"
                except sqlite3.Error as e:
                    body += f"<p style='color:red'>Database error: {html.escape(str(e))}</p>"
            self.send_page(body)
        else:
            self.send_page("<p>Not found</p>", 404)

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/login":
            self.send_page("<p>Not found</p>", 404)
            return
        length = int(self.headers.get("Content-Length", 0))
        form = parse_qs(self.rfile.read(length).decode())
        user = form.get("username", [""])[0]
        pw = form.get("password", [""])[0]

        # VULNERABLE: string formatting instead of parameterised queries.
        query = f"SELECT username, role FROM users WHERE username = '{user}' AND password = '{pw}'"
        body = LOGIN_FORM + self.debug(query)
        try:
            row = DB.execute(query).fetchone()
        except sqlite3.Error as e:
            self.send_page(body + f"<p style='color:red'>Database error: {html.escape(str(e))}</p>")
            return

        if row is None:
            body += "<p>Invalid username or password.</p>"
        elif row[1] == "admin":
            body += f"<h2>Welcome, {html.escape(row[0])} (admin)</h2><p>FLAG{{sql_1nj3ct10n_l0g1n_byp4ss}}</p>"
        else:
            body += f"<h2>Welcome, {html.escape(row[0])}</h2><p>Nothing interesting for regular users.</p>"
        self.send_page(body)


if __name__ == "__main__":
    print(f"Vulnerable app running on http://{HOST}:{PORT}  (Ctrl+C to stop)")
    try:
        HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
