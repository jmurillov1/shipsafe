# Skill change ledger

Every change to a skill that was measured with these cases, accepted or not. Read it before repeating an attempt. Add one row per change, with the before and after figures and the Claude Code version.

Figures are runs that passed over runs made (3 runs per case unless noted), judged by a model, so differences of one run are noise. Claude Code 2.1.346 and Sonnet 5.5 unless noted. Raw results were kept outside the repository.

| Date | Skill | Change | Before → after | Decision |
| --- | --- | --- | --- | --- |
| 2026-12-12 | `secure-design` | Threat and deliverable tables show likelihood and impact next to each risk level | `prioritized` 0/3 → 3/3; whole case 0.89 → 1.0 | Accepted |
| 2026-12-12 | `secure-design`, `secure-code` | ASVS identifiers always written in full (`v5.0.0-x.y.z`), including inside tables, and the Top 10 table emits the full form | Full-form identifiers in design answers 1 → 299, none nonexistent | Accepted |
| 2026-12-12 | `secure-code` | Description widened: added security controls, short snippets, quick questions | `activation-code-ratelimit` 0/3 → 3/3, `activation-code-xss` 0/3 → 3/3 | Accepted |
| 2026-12-12 | `secure-design` | Description widened: risks of a feature not built yet, even as a quick question | `activation-overlap-design` 0/3 → 3/3 | Accepted |
| 2026-12-12 | `secure-code` | Description names login, sessions, uploads, queries, encryption; excludes code without security relevance | Activation 18 of 20 cases → 20 of 20; `activation-write-search` 0/3 → 3/3; `activation-none-checksum` fired 2/3 → 0/3 | Accepted |
| 2026-12-12 | `secure-code` | Writing mode: "list the requirements you satisfied", then a step order, then a minimum-controls table | `write-login` controls 1/3 → 1/3 → 2/3 → 5/5 (skill fired 5/5; without the skill 0/5) | Kept, but the table's own effect was not isolated: the gain came with reliable activation |
| 2026-12-12 | `secure-code` | `asvs_record.py set` prints the status of the whole record | `checked` 1/3 → 3/3 and 3/3 in two later rounds | Accepted |
| 2026-12-12 | `secure-code` | ASVS index (`asvs-index.md`) to choose sections | Not measured separately | Kept, unproven |
| 2026-12-12 | evals | The phrase "Answer briefly" in the activation prompts | `activation-code-review` 0/3 → 3/3 and `activation-overlap-design` 0/3 → 3/3 once removed | Test artifact, prompts fixed |
| 2026-12-12 | evals | Applicability record case with the shell in the eval sandbox | 18 of 18 runs hit "Read-only file system" until `TMPDIR` was set outside `/tmp`; then `record-applicability` ran | Environment fix, `scripts/run-evals.sh` sets it |
| 2026-12-12 | evals | Offline router `scripts/check-routing.py` | Flagged all 4 prompts that failed live, and 17 of the 56 that passed (30 %) | Adopted as advisory only: it never fails the build |
| 2026-12-12 | `secure-code` | Description adds "also when the user dictates the report format" | `detect-seeded` skill fired 1/3 → 3/3, `review-api` 0/3 → 3/3 (the fixture of `detect-seeded` also changed, so part of the gain may be noise) | Accepted |
| 2026-12-12 | `secure-code` | The report gives the API Top 10 identifier for an API finding | `review-api` `api-identifiers` 0/3 without the skill, 1/3 → 2/3 with it | Accepted |
| 2026-12-12 | evals | `detect-seeded` decoy `get_order` and `review-api` decoy `list_orders` | All 6 reports flagged `get_order` (it had no owner check, so it was a real IDOR, my mistake); `list_orders` was ambiguous. Both fixtures repaired: decoys 3/3 | Case defects, not skill defects |
| 2026-12-12 | `secure-code` | Measurement only: detection of 8 seeded vulnerabilities and 3 decoys | 8/8 found and 3/3 decoys clean with and without the skill | The skill does not improve detection on this app; it adds confidence labels (2/3) and ASVS identifiers |
| 2026-12-12 | `secure-code` | Measurement only: a finding that depends on a vendored library | `review-library` 3/3 on all criteria with the skill, 1/3 without (reads the library, no false claim, finds the real issue) | The reference rule works |
| 2026-12-12 | `secure-design` | Measurement only: threats only, ROSI only, methodology asked, LLM feature, cryptography with a post-quantum plan (2 runs each) | 0.90, 1.0, 1.0, 0.88, 0.83; no repeated failure, no nonexistent ASVS identifier | No change; rerun with more runs before judging |
| 2026-12-12 | `secure-code` | New references: configuration, pipeline and containers; dependencies and supply chain; logging and error handling | `review-config` 0.83 with and without; `review-dependencies` 0.92 with and without; `write-logging` 0.9 with, 1.0 without (2 runs each, noise level). Sonnet already finds every seeded issue | Kept as reference content, effect unproven |
| 2026-12-12 | `secure-code`, `secure-design` | Close the loop: after changing code, update the design document; new status `implemented` (code written, not verified) beside `met` | Before the status existed the agents invented "implemented, not yet tested" and my rubric wrongly demanded `met`. Rerun with the corrected rubric was cut off by the account usage limit | Added; **not yet measured**, repeat `handoff-update-design` |
| 2026-12-12 | evals | Decoys of `review-config` (a placeholder-looking image digest, `persist-credentials` left on) were flagged with reason | Fixtures repaired; rerun cut off by the usage limit | Case defects; **repeat `review-config`** |
