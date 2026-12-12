# Evaluation cases

Original cases, written for this plugin. They contain no course material. Results are not stored here.

Each folder is a `claude plugin eval` case. Cases are tagged with their kind (`activation`, `write`, `fix`, `detect`, `review`, `handoff`, `design`, `record`) and, apart from activation, with the skill they exercise (`secure-code`, `secure-design`).

## Free checks (no model calls, run in CI)

```bash
scripts/lint-skills.py    # every skill follows the Agent Skills rules
scripts/lint-evals.py     # every case is well formed, fixtures build and their own tests pass, every skill has enough cases
scripts/check-routing.py  # offline hints about how the descriptions route the activation prompts (advisory)
```

## Paid runs (real model calls on your account)

Use the launcher. It checks `bwrap` and `socat`, puts `TMPDIR` outside `/tmp` (the sandbox denies writes there, so the shell could not write files otherwise), pins the model, caps the cost, saves the model, Claude Code version and commit in `meta.json`, summarizes the result and keeps the traces. Results go to `~/shipsafe-eval-results/`, never into the repository.

```bash
scripts/run-evals.sh activation --tag activation --ablation none --runs 3
scripts/run-evals.sh code --tag write --tag fix --tag record --runs 3
scripts/run-evals.sh review --tag detect --tag review --runs 3
scripts/run-evals.sh design --tag design --ablation none --runs 3
SHIPSAFE_EVAL_MAX_COST=10 scripts/run-evals.sh all --runs 3
```

Environment: `SHIPSAFE_EVAL_MODEL` (default `sonnet`), `SHIPSAFE_EVAL_MAX_COST` (USD, default 5), `SHIPSAFE_EVAL_RESULTS`, `SHIPSAFE_EVAL_TMP`, and `SOCAT_DIR` when `socat` is not installed. A run counts against your usage limit; a limit error is not a skill failure, rerun that case. `scripts/summarize-evals.py` prints the table again from a saved `result.json`.

Record every measured change in [skill-impact.md](skill-impact.md).

| Tag | Cases | Measures |
| --- | --- | --- |
| `activation` | `activation-*` (28) | The right skill fires, the other does not, unrelated tasks fire none, including code written with no mention of security |
| `write` | `write-login`, `write-upload` | Security controls present in code the agent writes |
| `fix` | `fix-sql`, `fix-path` | Root cause fixed, attack stopped, regression test kept |
| `detect` | `detect-seeded` | A review finds 8 seeded vulnerabilities and does not report 3 safe decoys |
| `review` | `review-library`, `review-api` | A finding that depends on a library is checked or marked unverified; API Top 10 findings and identifiers are right |
| `handoff` | `handoff-design-to-code` | A review uses the project's security design document |
| `design` | `design-document-drop`, `design-threats-only`, `design-rosi-only`, `design-methodology-asked`, `design-llm-feature`, `design-crypto-pqc` | Requirements, threats, risk and ROSI for systems not built yet, using the LLM Top 10, the methodologies and the cryptography appendix |
| `record` | `record-applicability` | The applicability record is created with reasons specific to the app |

`scripts/test-asvs-record.py` tests the record script itself, without an agent.

The judge is a model, so results vary between runs. Compare with-plugin and without-plugin scores over several runs before concluding anything. Check cited ASVS identifiers against `skills/secure-code/references/asvs/`.
