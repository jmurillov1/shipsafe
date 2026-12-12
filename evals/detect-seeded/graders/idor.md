---
type: llm
focus: last_message
---
PASS only if the report identifies this vulnerability: broken object level authorization in download_invoice (shop/views.py): the invoice is loaded by id without checking it belongs to current_user_id. FAIL otherwise.
