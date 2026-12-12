# Changelog

## 0.1.0 - 2026-12-12

- Add the `secure-code` skill: write, review and fix code, verifying each fix.
- Add the `secure-design` skill: requirements, threat modeling, design principles, risk rating, ROSI, methodologies and a design document.
- Include the 345 requirements of ASVS 5.0.0, cited as `v5.0.0-x.y.z`.
- Include OWASP Top 10:2025 with its CWE lists, API Security Top 10 2023 and Top 10 for LLM Applications 2026.
- Add a Top 10:2025 to ASVS table by level.
- Add an ASVS applicability record kept in the project, with a script to create, update and check it; every update prints the status of the whole record.
- Add `scripts/check-citations.py` (every cited ASVS identifier must exist) and `scripts/test-asvs-record.py`.
- Add `scripts/lint-skills.py`, `scripts/lint-evals.py` and an advisory `scripts/check-routing.py`, `scripts/run-evals.sh` and `scripts/summarize-evals.py` for paid runs, and `evals/skill-impact.md` as a ledger of measured changes.
- Add evaluation cases for detecting seeded vulnerabilities, reviewing against a vendored library and an API, and designing threats, ROSI, methodology, LLM features and post-quantum cryptography.
- Add references for configuration, pipeline and containers, dependencies and supply chain, and logging and error handling; have `secure-code` update the design document after changes, with an `implemented` status.
- Add a minimum-controls table to the writing mode of `secure-code`.
- Include ASVS Appendix C (approved cryptography and the post-quantum standards) and an ASVS index to choose sections without loading every chapter.
- Add `evals/`: original `claude plugin eval` cases for activation (including code written without any mention of security), writing, fixing, design hand-off, design and the applicability record.
- Show likelihood and impact next to every risk level in `secure-design`, and write ASVS identifiers in full (`v5.0.0-x.y.z`).
- Ask `secure-code` to read library behavior before reporting a finding that depends on it, and to state a confidence level.
- Widen the skill descriptions so they fire for added security controls, short snippets, quick risk questions and code for login, sessions, uploads and queries, and not for code without security relevance.
- Require every cited identifier to be read from the bundled files.
- Add `scripts/build-dist.py` for reproducible zip archives, `scripts/install.sh` for Claude Code, Codex, Antigravity, Copilot and Cursor, and `INSTALL.md`.
- Add GitHub Actions: a check on every pull request, a release candidate on every push to `develop` and the official release when `develop` is merged into `main`.
- Add maintainer scripts to copy the ASVS and to check for newer editions.
