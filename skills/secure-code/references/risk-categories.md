# Risk categories

OWASP Top 10:2025 names with common CWEs, the ASVS 5.0.0 chapters to read and what to check. Read only the rows that apply. Category names and CWE mappings come from OWASP; the ASVS chapter column and the checks are this plugin's guidance.

| Category | CWE | ASVS | Check |
| --- | --- | --- | --- |
| A01 Broken Access Control | 862, 639, 352, 22, 918 | V8, V3, V1, V5 | Authorization on the server for every object and action; identity taken from the session, not the request; deny by default; restrict outbound requests. |
| A02 Security Misconfiguration | 611, 776, 614, 942 | V13, V3, V1 | Disable DTDs and external entities; no default credentials or debug output; strict cookie flags, CORS and security headers. See config-and-pipeline.md. |
| A03 Software Supply Chain Failures | 1104, 1395 | V15 | Pin versions with a lockfile; audit dependencies; pin CI actions by hash; remove unused packages. See dependencies.md. |
| A04 Cryptographic Failures | 327, 916, 330, 319 | V11, V12 | Vetted libraries; TLS; slow salted password hashing; secure random source; keys outside the code. Approved algorithms and post-quantum standards: asvs/Appendix-C-Cryptography.md. |
| A05 Injection | 89, 79, 78, 94 | V1, V2 | Parameterized queries; context-aware output encoding; no `eval` or shell strings built from input; Content Security Policy as a second layer. |
| A06 Insecure Design | 841, 799 | V2, V15 | Enforce business flow order and limits; model abuse cases before building. |
| A07 Authentication Failures | 287, 307, 798, 384 | V6, V7, V9, V10 | Minimum password length and no composition rules; rate limiting; no hardcoded credentials; rotate the session on login; validate token signature, issuer, audience and expiry. |
| A08 Software or Data Integrity Failures | 502, 345, 829 | V15, V1 | No deserialization of untrusted objects; verify signatures of updates and artifacts. |
| A09 Security Logging & Alerting Failures | 778, 117, 532 | V16 | Log security events; neutralize line breaks; never log secrets; alert on repeated failures. See logging-and-errors.md. |
| A10 Mishandling of Exceptional Conditions | 209, 636, 755 | V16 | Fail closed; generic error messages; handle timeouts and resource limits. See logging-and-errors.md. |

The full CWE list of each category is in [top10-cwe](top10-cwe.md). ASVS chapters are in [asvs](asvs/). For APIs also read [api-top10](api-top10.md); for LLM features, [llm-top10](llm-top10.md).

Source: <https://github.com/OWASP/Top10/tree/master/2025/docs/en>.
