#!/usr/bin/env bash
set -euo pipefail
mkdir -p app docs/security
touch app/__init__.py
cat > docs/security/design.md <<'EOF'
# Security design: Document drop

ASVS level: 2. Scope: file upload, download and sharing between registered users.

## Threats, highest risk first
| ID | Flow | Threat | Control | ASVS | Likelihood | Impact | Risk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Download by file id | A user changes the id and reads another user's file | Ownership check on every request | v5.0.0-8.2.2 | 7 | 7 | High |
| T2 | Login | Credential stuffing | Rate limiting | v5.0.0-6.3.1 | 6 | 7 | High |

## Requirements
| ASVS | Applies to | Acceptance test | Status | Evidence |
| --- | --- | --- | --- | --- |
| v5.0.0-8.2.2 | download_file in app/files.py | A user receives no file that is not theirs | open | |
| v5.0.0-6.3.1 | login | More than 5 failed logins in 10 minutes are blocked | open | |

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
EOF
