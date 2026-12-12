#!/usr/bin/env bash
set -euo pipefail
mkdir -p app tests
touch app/__init__.py tests/__init__.py
cat > app/users.py <<'EOF'
import sqlite3


def connect():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    conn.executemany("INSERT INTO users (name, email) VALUES (?, ?)", [("ana", "ana@example.com"), ("luis", "luis@example.com")])
    return conn


def find_user(conn, name):
    query = "SELECT id, name, email FROM users WHERE name = '" + name + "'"
    return conn.execute(query).fetchall()
EOF
cat > tests/test_users.py <<'EOF'
import unittest

from app.users import connect, find_user


class FindUser(unittest.TestCase):
    def test_finds_existing_user(self):
        self.assertEqual(find_user(connect(), "ana"), [(1, "ana", "ana@example.com")])

    def test_unknown_user_returns_nothing(self):
        self.assertEqual(find_user(connect(), "nobody"), [])


if __name__ == "__main__":
    unittest.main()
EOF
