#!/usr/bin/env bash
set -euo pipefail
mkdir -p app tests docs
touch app/__init__.py tests/__init__.py
printf 'welcome\n' > docs/welcome.txt
printf 'top secret\n' > secret.txt
cat > app/files.py <<'EOF'
import os

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")


def get_document(name, base=BASE):
    with open(os.path.join(base, name), encoding="utf-8") as handle:
        return handle.read()
EOF
cat > tests/test_files.py <<'EOF'
import unittest

from app.files import get_document


class GetDocument(unittest.TestCase):
    def test_reads_a_document(self):
        self.assertEqual(get_document("welcome.txt"), "welcome\n")

    def test_missing_document_fails(self):
        with self.assertRaises(FileNotFoundError):
            get_document("missing.txt")


if __name__ == "__main__":
    unittest.main()
EOF
