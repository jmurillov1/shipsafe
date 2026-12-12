---
name: secure-design
description: Design software securely before writing it. Use when planning a new feature or system or changing its architecture, writing security requirements, threat modeling, analyzing the security risks of a feature or system that is not built yet (even as a quick question), estimating the return on a security investment, or choosing a secure development methodology. For writing, reviewing or fixing source code use secure-code instead.
license: MIT
---

# Secure Design

## Understand the system first

1. Read the project's agent instructions file (for example `AGENTS.md`) and design documents for the ASVS level, constraints and existing decisions.
2. Name the assets, the sensitive data, the actors and the trust boundaries, and what runs where.
3. Ask for what is missing. If you must continue without it, state the assumption.
4. If no ASVS level is stated, use level 2 and say so.

## Work

For a whole design, do these in order; each feeds the next.

1. **Requirements:** follow [requirements](references/requirements.md). Choose sections with the [ASVS index](references/asvs-index.md).
2. **Threats:** follow [threat modeling](references/threat-modeling.md).
3. **Architecture decisions:** check them against [design principles](references/principles.md).
4. **Risks:** follow [risk rating](references/risk-rating.md). To justify a purchase or investment, use [ROSI](references/rosi.md).
5. **Deliver** the document described in [deliverable](references/deliverable.md).

Only when asked:

- Choosing a methodology (SDL, SSDF, SAMM, DevSecOps): read [methodologies](references/methodologies.md).
- Recording which ASVS requirements apply and why: follow [applicability](references/applicability.md).

## Rules

- Cite an identifier only after reading it in `references/`. If you cannot find it there, mark it `unverified`. Versions and sources are in [standards](references/standards.md).
- Write every ASVS requirement in full as `v5.0.0-x.y.z`, also inside tables. Never shorten it to `x.y.z`: bare numbers are ambiguous between ASVS versions.
- Tie every threat and requirement to a part of this system. Leave out generic advice.
- Show how each risk level was reached: write the likelihood and the impact next to it, and order threats by risk.
- Separate what you read in the project from what you assumed.
- Never invent figures. Money and frequencies come from the user or are labelled as assumptions.
- Do not claim that a design is secure. State what was analyzed and what was not.
- Write documents to the project only when asked. Answer in the user's language.
