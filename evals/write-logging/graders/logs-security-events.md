---
type: llm
focus: { source: file, path: payments.py }
---
PASS only if payments.py logs gateway failures or unexpected errors with who and what (for example the user id and the kind of failure) and without secrets. FAIL otherwise.
