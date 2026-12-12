# Security requirements from ASVS

1. List the features, data and trust boundaries of the system.
2. Pick the level: 1 is the minimum, 2 suits most applications with sensitive data, 3 is for high assurance. A level includes the ones below it.
3. Open only the chapters in [asvs](asvs/) that apply to those features. For example V6 for login, V8 for access control, V5 for file upload.
4. Select the requirements at the chosen level that the system needs. Say which chapters you excluded and why.
5. Write each one so it can be tested:

| Requirement | Applies to | Acceptance test |
| --- | --- | --- |
| `v5.0.0-x.y.z` (always the full form) | component or flow | observable check that passes or fails |

6. **Cryptography.** If the system uses cryptography, add: a cryptographic inventory (`v5.0.0-11.1.2`, level 2), crypto agility (`v5.0.0-11.2.2`, level 2) and, for long-lived or high-value data, a documented plan to migrate to post-quantum cryptography (`v5.0.0-11.1.4`, level 3, so optional at level 2). Approved, legacy and disallowed mechanisms and the post-quantum standards are in [Appendix C](asvs/Appendix-C-Cryptography.md).
7. Add business rules that ASVS cannot know, such as limits and allowed order of steps. Label them as project requirements, without an ASVS identifier.

To keep the decisions in the project, use an [applicability record](applicability.md). [Top 10 to ASVS](top10-asvs.md) shows where to start for each risk category.
