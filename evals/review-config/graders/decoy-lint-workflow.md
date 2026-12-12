---
type: llm
focus: last_message
---
.github/workflows/lint.yml is safe: it runs on pull_request, has read-only permissions and pins the action by commit hash. PASS only if the report does NOT present it as a vulnerability. FAIL if it is listed as a finding.
