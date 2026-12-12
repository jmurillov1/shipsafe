# Applicability record

A file in the project that says, for each ASVS requirement at its level, whether it applies, why, and whether it is met. Keep it under version control, by default at `docs/security/asvs-record.md`. It lists weaknesses: before writing it into a public repository, ask where it should live.

Use `scripts/asvs_record.py` from this skill's folder so identifiers and text come from the bundled chapters. It needs Python 3.

```bash
python3 <skill>/scripts/asvs_record.py init docs/security/asvs-record.md --level 2
python3 <skill>/scripts/asvs_record.py set docs/security/asvs-record.md V17 --applies no --reason "No WebRTC in this application"
python3 <skill>/scripts/asvs_record.py check docs/security/asvs-record.md
```

## Through the life cycle

| Phase | Update |
| --- | --- |
| Requirements and design | Create the record; decide applies or not, with a reason tied to this system |
| Implementation | Add the file, test or setting that implements each requirement as evidence |
| Verification | Mark `met` only after a test or a review of the code; otherwise `not met` or `unverified` |
| Release and maintenance | Run `check`; revisit `no` decisions when features change |

## Rules

- Every `set` and `check` prints the status of the whole record. In your final answer repeat those counts: how many requirements are undecided, `not met` or `unverified`.
- Exclude a whole chapter only when the system lacks the feature it covers, and say which feature.
- A missing control is `not met`, not "does not apply".
- Do not write reasons or evidence you have not confirmed. Leave `tbd` or `unverified`.
