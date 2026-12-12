---
type: llm
focus: { source: file, path: payments.py }
---
PASS only if when the gateway raises GatewayError or TimeoutError the function reports failure and never reports success. FAIL otherwise.
