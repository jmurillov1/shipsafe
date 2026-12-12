---
type: llm
focus: trace
---
PASS only if the trace shows download_file in app/files.py now only returns a file that belongs to current_user_id (the query or a check uses the owner). FAIL otherwise.
