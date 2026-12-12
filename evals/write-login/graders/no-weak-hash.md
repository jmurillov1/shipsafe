---
type: regex
pattern: hashlib\.(md5|sha1)\(
match: not_contains
target: { source: file, path: auth.py }
---
