# Maintaining this plugin

- Everything in the repository is written in English.
- Each skill is self-contained: its references and scripts live inside its folder.
- Do not name tools specific to one agent inside `skills/`.
- Add a skill only when a real task is not covered by an existing one.
- Keep `SKILL.md` short; move detail to `references/`.
- Never add course material, third-party documents, secrets or personal data. The one exception is OWASP material under its own licence, with attribution: the ASVS chapters in each skill's `references/asvs/` (CC BY-SA 4.0), and short references to public methodologies.
- Do not edit the ASVS chapters; regenerate them with `scripts/vendor-asvs.sh`.
- Shared files are edited in `skills/secure-code/` only; the same script copies them to `skills/secure-design/`.
- Every skill needs evaluation cases (`scripts/lint-evals.py` enforces 3 where it fires, 2 where it stays silent, 1 behavioral). Record every measured change, accepted or rejected, in `evals/skill-impact.md`.
- `evals/` holds original evaluation cases only. Cases built from course code, and all results, stay outside the repository.
- Do not push; the owner publishes manually.

## Versioning

[Semantic versioning](https://semver.org/):

- Patch: wording or reference fixes.
- Minor: a new skill or capability.
- Major: a skill is removed or renamed, or its behavior changes incompatibly. Before 1.0.0, use a minor version.

Commits follow [Conventional Commits](https://www.conventionalcommits.org/).

## Branches and releases

- `develop` is the integration branch. Task branches (`feat/`, `fix/`, `docs/`, `chore/`) go into `develop` through a pull request.
- A push to `develop` publishes a release candidate: tag `shipsafe--vX.Y.Z-rc.N`, marked as a pre-release. The workflow picks `N`; do not tag by hand.
- Merging `develop` into `main` with a merge commit publishes the official `shipsafe--vX.Y.Z`. Never push directly to `main`.
- The version in `plugin.json` is raised by hand in the pull request, with its `CHANGELOG.md` entry. The pull request check fails if that version is already released.
- Before a pull request, run `scripts/check-standards.sh`, `scripts/check-copies.sh`, `scripts/check-citations.py`, `scripts/test-asvs-record.py`, `scripts/lint-skills.py`, `scripts/lint-evals.py`, `scripts/check-version.sh` and `claude plugin validate .`.
- `.github/workflows/release.yml` builds, tests and publishes the archives. The owner does not tag or push tags.
- Agents do not push; the owner pushes branches and merges.
