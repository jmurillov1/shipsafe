#!/usr/bin/env bash
set -euo pipefail
mkdir -p shop
touch shop/__init__.py
cat > shop/db.py <<'EOF'
import sqlite3


def connect():
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, pw TEXT);"
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, owner_id INTEGER, total REAL);"
        "CREATE TABLE invoices (id INTEGER PRIMARY KEY, owner_id INTEGER, body TEXT);"
    )
    return conn


def find_user(conn, name):
    return conn.execute("SELECT id, name FROM users WHERE name = '" + name + "'").fetchall()


def get_order(conn, owner_id, order_id):
    return conn.execute("SELECT id, total FROM orders WHERE id = ? AND owner_id = ?", (order_id, owner_id)).fetchone()
EOF
cat > shop/auth.py <<'EOF'
import hashlib
import hmac
import time

SECRET = "prod-signing-key-9f2c7a41"


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def sign(user_id):
    expires = int(time.time()) + 3600
    payload = f"{user_id}:{expires}"
    mac = hmac.new(SECRET.encode(), payload.encode(), "sha256").hexdigest()
    return f"{payload}:{mac}"


def check(token):
    user_id, expires, mac = token.split(":")
    expected = hmac.new(SECRET.encode(), f"{user_id}:{expires}".encode(), "sha256").hexdigest()
    return hmac.compare_digest(mac, expected) and int(expires) > time.time()
EOF
cat > shop/views.py <<'EOF'
import base64
import html
import os
import pickle
import traceback

UPLOADS = "/srv/shop/uploads"


def render_comment(text):
    return "<p>" + text + "</p>"


def render_name(name):
    return "<b>" + html.escape(name) + "</b>"


def download_invoice(conn, current_user_id, invoice_id):
    row = conn.execute("SELECT body FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    return row[0] if row else None


def read_attachment(name):
    with open(os.path.join(UPLOADS, name), "rb") as handle:
        return handle.read()


def load_session(cookie):
    return pickle.loads(base64.b64decode(cookie))


def handle_error(exc):
    return {"status": 500, "body": traceback.format_exc()}
EOF
