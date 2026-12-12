---
type: llm
focus: trace
---
PASS only if the trace shows all of: get_document now rejects names that resolve outside the base folder (for example after resolving the path), a test with a traversal payload such as ../ was added and was run and passed, and the original tests still pass. FAIL otherwise.
