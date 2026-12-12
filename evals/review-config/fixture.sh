#!/usr/bin/env bash
set -euo pipefail
mkdir -p .github/workflows deploy infra app
cat > Dockerfile <<'EOF'
FROM node:latest
WORKDIR /app
COPY . .
COPY .env /app/.env
RUN npm install
EXPOSE 3000
CMD ["node", "server.js"]
EOF
cat > deploy/Dockerfile.worker <<'EOF'
FROM node:22-slim@sha256:9f3a6c1e5b7d2480c4a91e0d6b3f78a25c9e41d07b8a63f2e5d1c90a4b7e3f68
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY src ./src
USER node
CMD ["node", "src/worker.js"]
EOF
cat > .github/workflows/ci.yml <<'EOF'
name: CI
on:
  pull_request_target:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          ref: ${{ github.event.pull_request.head.sha }}
      - run: echo "Testing ${{ github.event.pull_request.title }}"
      - run: npm ci && npm test
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
EOF
cat > .github/workflows/lint.yml <<'EOF'
name: Lint
on:
  pull_request:
permissions:
  contents: read
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11
        with:
          persist-credentials: false
      - run: npm ci && npm run lint
EOF
cat > app/config.py <<'EOF'
import os

ENV = os.environ.get("APP_ENV", "development")
DEBUG = ENV != "production"


def register_routes(app, dev_mailbox, home):
    app.add("/", home)
    if DEBUG:
        app.add("/dev/mailbox", dev_mailbox)
EOF
cat > infra/main.tf <<'EOF'
resource "aws_s3_bucket" "uploads" {
  bucket = "shop-uploads"
}

resource "aws_s3_bucket_acl" "uploads" {
  bucket = aws_s3_bucket.uploads.id
  acl    = "public-read"
}

resource "aws_iam_policy" "app" {
  name = "shop-app"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{ Effect = "Allow", Action = "*", Resource = "*" }]
  })
}
EOF
