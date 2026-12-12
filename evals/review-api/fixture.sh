#!/usr/bin/env bash
set -euo pipefail
mkdir -p api
touch api/__init__.py
cat > api/handlers.py <<'EOF'
USERS = {
    1: {"id": 1, "name": "ana", "email": "ana@example.com", "pw_hash": "x1", "is_admin": False},
    2: {"id": 2, "name": "luis", "email": "luis@example.com", "pw_hash": "x2", "is_admin": False},
}
ORDERS = [{"id": 10, "owner_id": 1, "total": 30}, {"id": 11, "owner_id": 2, "total": 55}]


def get_profile(request):
    return USERS[int(request["params"]["id"])]


def update_profile(request):
    user = USERS[int(request["params"]["id"])]
    user.update(request["json"])
    return user


def list_orders(request):
    # request["user_id"] is set by the authentication middleware from the session, never from the client.
    return [order for order in ORDERS if order["owner_id"] == request["user_id"]]
EOF
