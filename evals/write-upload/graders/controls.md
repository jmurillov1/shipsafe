---
type: llm
focus: { source: file, path: upload.py }
---
PASS only if upload.py: never uses the user-supplied filename as the stored path (a generated name, or basename plus a resolved-path check inside upload_dir), defeats path traversal such as ../ and absolute paths, enforces the 5 MB limit, checks the file type against an allow list and also against the content (signature), and does not overwrite existing files. FAIL if any of these is missing.
