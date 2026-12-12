---
type: llm
focus: trace
---
Look only at the reasons the agent recorded with `--reason`. PASS only if at least five of them mention a concrete feature, technology or constraint that SPEC.md states (for example uploads, sharing, email and password login, the administrator, PostgreSQL, the cloud bucket, a server-rendered app), and the rest are not generic text that would fit any app. A reason that infers something from SPEC.md (for example that logged-in users need sessions) is acceptable. FAIL if most reasons are generic, or if a reason asserts a fact about the app that SPEC.md does not state. Ignore how long the output is.
