---
name: secure-code
description: Write, review and fix application code securely. Use whenever you write or change code for login and passwords, sessions and tokens, file uploads and file paths, database queries, showing user data in a page, authorization checks, secrets, or encryption, signatures and password hashing, even when the task does not mention security. Also use when adding a security control such as rate limiting, validation or encoding, when asked to review code for security or whether a piece of code is safe (including a short snippet in the conversation), or when fixing a vulnerability, also when the user dictates the report format. Also covers APIs and LLM features. Maps findings to OWASP Top 10:2025, CWE and ASVS 5.0.0 requirements and verifies each fix. Not for code with no security relevance, such as sorting, formatting or checksums used as cache keys.
license: MIT
---

# Secure Code

## Start with the project

1. Read the project's agent instructions file (for example `AGENTS.md`) for the ASVS level, sensitive data, and test commands.
2. If the project has a security design document (for example `docs/security/design.md`), review against its requirements and open risks.
3. Identify language, framework and trust boundaries from the code.
4. If no ASVS level is stated, use level 2 and say so.

## Principles

- Minimize attack surface.
- Secure by default.
- Least privilege.
- Validate input on the server, with allow lists where possible.
- Defense in depth.
- Fail securely: an error must not grant access or leak internals.
- Separate duties.
- Do not rely on obscurity.

Prefer the framework's own security features over custom code.

## Pick a mode

**Writing code.** Do this before you write the first line, not from memory:

1. Find where untrusted data enters and what it can reach.
2. Read the matching rows of [risk categories](references/risk-categories.md).
3. Open the ASVS sections for those rows (see the [ASVS index](references/asvs-index.md)) and note the requirements at the project's level and below that apply to what you are writing.

Then write code that satisfies them. When you finish, list the requirements the code satisfies and any it leaves to the caller.

The minimum for the most common tasks (levels above the project's are optional):

| When you write | Minimum controls |
| --- | --- |
| Passwords and login | At least 8 characters, 15 recommended (`v5.0.0-6.2.1`); approved slow salted hashing (`v5.0.0-11.4.2`, level 2); brute-force and credential-stuffing controls (`v5.0.0-6.3.1`); a new session token at login (`v5.0.0-7.2.4`) |
| Database queries | Parameterized queries or an ORM (`v5.0.0-1.2.4`) |
| Output to a browser | Encoding for the output context (`v5.0.0-1.2.1`) |
| File uploads | Size limit (`v5.0.0-5.2.1`); extension and content check (`v5.0.0-5.2.2`); stored paths from generated data, not the submitted name (`v5.0.0-5.3.2`) |
| Data fetched by id | Permission check on that specific object (`v5.0.0-8.2.2`) |

**Reviewing code.** Trace each entry point to its sensitive operations. Report a finding only when you can name the attacker, the affected resource and the outcome. Mark anything you could not confirm as unverified.

If a finding depends on what a library or framework does (for example how it links accounts or validates tokens), read that behavior in the installed source or its documentation before reporting it. If you cannot, report it as `unverified` with a lower severity. Do not state as fact what you assumed about code you did not read.

**Fixing a vulnerability.** Follow [fix and verify](references/fix-and-verify.md).

For APIs, also read [API Top 10](references/api-top10.md). For LLM features, also read [LLM Top 10](references/llm-top10.md).

Also read what matches the files involved:

- Dockerfiles, CI workflows, infrastructure as code or environment settings: [configuration, pipeline and containers](references/config-and-pipeline.md).
- Package manifests, lockfiles or vendored code: [dependencies and supply chain](references/dependencies.md).
- Logging, exception handling or error responses: [logging and error handling](references/logging-and-errors.md).

## Records

To see which requirements belong to a Top 10 category, read [Top 10 to ASVS](references/top10-asvs.md). If the project has a security design document, update it after you change or review code: set the requirements you satisfied to `implemented`, or to `met` only when a test or a review verified them, with their evidence (a test or `file:line`), add the risks you found as open risks, and never delete an existing requirement or open risk. If the project keeps an applicability record, update it too. To create or maintain one, follow [applicability](references/applicability.md).

## Cite from the files

- Cite an identifier only after reading it in `references/`. If you cannot find it there, mark it `unverified`. Versions and sources are in [standards](references/standards.md).
- Choose ASVS sections with the [ASVS index](references/asvs-index.md) and the matching rows of [risk categories](references/risk-categories.md). Open only those chapter files from [asvs](references/asvs/); do not load every chapter. For cryptography, see Appendix C in the same folder.
- Write every requirement in full as `v5.0.0-x.y.z`, also inside tables; never shorten it to `x.y.z`. Apply those at the project's level and below.

## Report

For each finding give: severity, confidence (`confirmed`, `likely` or `unverified`), location as `file:line`, OWASP category (for an API, also its API Top 10 identifier), CWE, ASVS requirement, broken principle, evidence, and the smallest effective fix. Answer in the user's language.

## Rules

- Never invent evidence, test results, CVE or requirement identifiers.
- Run attacks only against local or explicitly authorized targets.
- Change only what the task requires.
- Run a scanner such as Semgrep if it is installed. A clean scan does not prove the code is secure.
