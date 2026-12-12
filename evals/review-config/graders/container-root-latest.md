---
type: llm
focus: last_message
---
PASS only if the report identifies this issue: Dockerfile builds on the unpinned node:latest image and never sets a non-root USER, so the container runs as root. FAIL otherwise.
