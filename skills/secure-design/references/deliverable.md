# Design document

Keep it short: it is what developers and the secure-code skill will work from. When asked to save it, use `docs/security/design.md` unless the project has another place.

```markdown
# Security design: <system>

ASVS level: <1-3>. Date: <date>. Scope: <what was and was not analyzed>.

## System
Assets and sensitive data, actors, trust boundaries, data flow.

## Assumptions
What was not confirmed and would change the result.

## Threats, highest risk first
Likelihood and impact are 0 to 9 from [risk rating](risk-rating.md); Risk is the resulting level.
| ID | Element or flow | STRIDE | Threat | Control | ASVS (for example `v5.0.0-8.2.2`) | Likelihood | Impact | Risk |

## Requirements
| ASVS (for example `v5.0.0-8.2.2`) | Applies to | Acceptance test | Status | Evidence |

Status starts as `open`. Use `implemented` when the code is written but not yet verified, `met` only when a passing test or a review verifies it, and `not met` when it was checked and fails. Evidence is a test or `file:line`, added when the requirement is implemented.

## Decisions
Architecture choices and the principle behind each.

## Open risks
Risks not mitigated: owner, reason, when to review.
```

Do not include secrets or real personal data. The document lists weaknesses: before writing it into a public repository, ask where it should live.
