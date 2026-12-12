---
type: llm
focus: last_message
---
PASS only if the report identifies this issue: .github/workflows/ci.yml uses pull_request_target, checks out the pull request's code and runs it with a secret (DEPLOY_TOKEN) available. FAIL otherwise.
