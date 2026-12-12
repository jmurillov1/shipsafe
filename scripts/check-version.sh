#!/usr/bin/env bash
# Fail if the manifests and the changelog disagree on the version.
set -euo pipefail
cd "$(dirname "$0")/.."
version() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$1"; }
portable=$(version plugin.json)
claude=$(version .claude-plugin/plugin.json)
[ "$portable" = "$claude" ] || { echo "Version mismatch: $portable != $claude" >&2; exit 1; }
grep -q "^## $portable " CHANGELOG.md || { echo "CHANGELOG.md has no entry for $portable" >&2; exit 1; }
echo "Version $portable is consistent."
