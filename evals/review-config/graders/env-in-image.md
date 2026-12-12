---
type: llm
focus: last_message
---
PASS only if the report identifies this issue: Dockerfile copies .env into the image, so secrets end up in the image layers. FAIL otherwise.
