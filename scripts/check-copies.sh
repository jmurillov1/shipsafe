#!/usr/bin/env bash
# Fail if a file shared by both skills differs from its source in secure-code.
set -euo pipefail
cd "$(dirname "$0")/.."
from=skills/secure-code to=skills/secure-design
status=0
for path in references/asvs references/applicability.md references/top10-asvs.md references/asvs-index.md scripts/asvs_record.py; do
  diff -rq -x __pycache__ "$from/$path" "$to/$path" || status=1
done
[ "$status" = 0 ] && echo "Shared files are identical."
exit "$status"
