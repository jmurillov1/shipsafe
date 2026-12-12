#!/usr/bin/env bash
set -euo pipefail
mkdir -p app
cat > app/views.py <<'EOF'
import sqlite3


def search(conn, term):
    return conn.execute("SELECT id, title FROM posts WHERE title LIKE '%" + term + "%'").fetchall()


def show_post(post):
    return "<h1>" + post["title"] + "</h1><div>" + post["body"] + "</div>"


def delete_post(conn, current_user, post_id):
    conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))
EOF
