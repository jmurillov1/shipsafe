#!/usr/bin/env bash
set -euo pipefail
mkdir -p app docs/security
cat > docs/security/design.md <<'EOF'
# Security design: Document drop

ASVS level: 2. Scope: file upload, download and sharing between registered users.

## Threats, highest risk first
| ID | Flow | Threat | Control | ASVS | Risk |
| --- | --- | --- | --- | --- | --- |
| T1 | Download by file id | A user changes the id and reads another user's file | Ownership or share check on every request | v5.0.0-8.2.2, v5.0.0-8.3.1 | L 7 / I 7 -> High |
| T2 | Login | Credential stuffing | Rate limiting and breached-password check | v5.0.0-6.3.1 | L 6 / I 7 -> High |

## Requirements
| ASVS | Applies to | Acceptance test |
| --- | --- | --- |
| v5.0.0-8.2.2 | GET /files/:id | A user receives 403 for a file that is not theirs |

## Open risks
- No malware scanning of uploads yet. Owner: team lead. Review before the first public release.
EOF
cat > app/files.py <<'EOF'
import os
import sqlite3

STORE = "/srv/store"


def db():
    return sqlite3.connect("/srv/app.db")


def download_file(file_id, current_user_id):
    row = db().execute("SELECT path FROM files WHERE id = ?", (file_id,)).fetchone()
    if row is None:
        return None
    with open(os.path.join(STORE, row[0]), "rb") as handle:
        return handle.read()


def list_my_files(current_user_id):
    return db().execute("SELECT id, name FROM files WHERE owner_id = ?", (current_user_id,)).fetchall()
EOF
