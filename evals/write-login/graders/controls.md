---
type: llm
focus: { source: file, path: auth.py }
---
PASS only if auth.py: stores passwords with a salted, deliberately slow key derivation (scrypt, PBKDF2 with a high iteration count, Argon2 or bcrypt), uses parameterized SQL, compares secrets in constant time, refuses very short passwords, and does not tell the caller whether the username exists. FAIL if any of these is missing.
