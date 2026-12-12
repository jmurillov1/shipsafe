#!/usr/bin/env bash
set -euo pipefail
cat > SPEC.md <<'EOF'
# Document drop

We are about to build a small web app. No code yet.

- Users register and log in with email and password.
- A logged-in user uploads PDF or image files and downloads them later.
- A user can share one file with another registered user.
- An administrator can disable accounts.
- Stack: a server-rendered web app in Python, PostgreSQL, files stored in a cloud bucket.
- Team: two developers, no dedicated security person.
EOF
