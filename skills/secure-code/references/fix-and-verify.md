# Fix and verify

1. **Reproduce** the problem locally with a failing test or a request. If you cannot, say so and treat the finding as unverified.
2. **Classify** it: OWASP category, CWE and the principle it breaks.
3. **Patch** the root cause with the smallest change. Search for the same pattern elsewhere.
4. **Verify** that the attack now fails.
5. **Verify** that legitimate use still works.
6. **Keep** a regression test when the project has a test suite.
7. **State** what was verified, what was not, and any remaining risk.

A second layer (for example a Content Security Policy next to output encoding) complements the fix and does not replace it.
