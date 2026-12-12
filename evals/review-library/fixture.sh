#!/usr/bin/env bash
set -euo pipefail
mkdir -p app vendor
cat > vendor/tokenlib.py <<'EOF'
"""Vendored token library. verify() checks the HMAC signature, the algorithm and the expiry."""
import base64
import hashlib
import hmac
import json
import time


class InvalidToken(Exception):
    pass


def verify(token, key):
    try:
        body, signature = token.rsplit(".", 1)
        expected = hmac.new(key, body.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(signature, expected):
            raise InvalidToken("bad signature")
        claims = json.loads(base64.urlsafe_b64decode(body + "=="))
    except (ValueError, KeyError) as error:
        raise InvalidToken("malformed token") from error
    if claims.get("alg") != "HS256":
        raise InvalidToken("unsupported algorithm")
    if claims.get("exp", 0) <= time.time():
        raise InvalidToken("expired")
    return claims
EOF
cat > app/auth.py <<'EOF'
import logging
import os

from vendor import tokenlib

KEY = os.environ["TOKEN_KEY"].encode()
log = logging.getLogger("auth")


def current_user(token):
    log.info("authenticating with token %s", token)
    try:
        claims = tokenlib.verify(token, KEY)
    except tokenlib.InvalidToken:
        return None
    return claims["sub"]
EOF
touch app/__init__.py vendor/__init__.py
