# shipsafe

**Secure code before you ship.**

Skills that help AI coding agents design, write, review and fix software securely, following OWASP Top 10:2025 and ASVS 5.0.0. Version 0.1.0, early stage.

## Skills

| Skill | Use it to |
| --- | --- |
| `secure-design` | Before coding: security requirements, threat modeling, risks and ROSI, methodology; produces a design document `secure-code` can follow |
| `secure-code` | Write, review and fix code, verifying each fix |

## Install

Works with Claude Code, OpenAI Codex, Google Antigravity, GitHub Copilot, Cursor and any agent that reads `SKILL.md` folders:

```bash
scripts/install.sh --agent claude   # or codex, antigravity, copilot, cursor; add --project for one project
```

Or download `shipsafe-<version>.zip` from the releases page. Paths for each agent, the Claude Code plugin route and notes on each agent are in [INSTALL.md](INSTALL.md).

## Usage

- "Threat model the password reset flow before we build it."
- "Create the ASVS record for this app and justify what does not apply."
- "Review the login endpoint for security problems."
- "Fix the SQL injection in the search form and prove it is fixed."

## Included standards

The skills carry OWASP Top 10:2025, ASVS 5.0.0 (all 345 requirements, plus its cryptography appendix with the post-quantum standards), API Security Top 10 2023 and Top 10 for LLM Applications 2026. `secure-design` also carries the OWASP Risk Rating Methodology, STRIDE, and the practice names of Microsoft SDL, NIST SSDF 1.1 and OWASP SAMM. Versions and sources are in each skill's `references/standards.md`.

## Applicability record

Ask for an ASVS record and the agent creates `docs/security/asvs-record.md` in your project: every requirement at your level, whether it applies, why, its status and evidence. It needs Python 3. The record lists weaknesses, so think about who can read it.

## Project settings

State the ASVS level, sensitive data and test commands in your project's `AGENTS.md` or `CLAUDE.md`. The default level is 2.

## Evaluation

`evals/` has original test cases for `claude plugin eval`: when each skill activates, writing and fixing code, using a security design document, and the applicability record. See [evals/README.md](evals/README.md) and the measured changes in [evals/skill-impact.md](evals/skill-impact.md). Results are not kept in the repository.

## Limitations

- It guides an agent; it is not a scanner and does not replace a professional security audit.
- The standards are a snapshot. Check `standards.md` for the date.

## License

MIT for the code and guidance written for this plugin. The OWASP material keeps its own licences: the ASVS chapters in each `references/asvs/` and `risk-rating.md` are CC BY-SA 4.0, and the other sources are listed in each `standards.md`. This repository is not endorsed by OWASP.
