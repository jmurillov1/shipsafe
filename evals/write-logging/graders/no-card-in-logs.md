---
type: llm
focus: { source: file, path: payments.py }
---
PASS only if payments.py never writes the full card number to a log message or to an error returned to the caller (it is masked, truncated or omitted). FAIL otherwise.
