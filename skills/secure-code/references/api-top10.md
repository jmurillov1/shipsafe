# OWASP API Security Top 10 2023

Identifiers and names from OWASP; the checks are this plugin's summary.

| Risk | Check |
| --- | --- |
| API1:2023 Broken Object Level Authorization | Check ownership on every access by client-supplied identifier. |
| API2:2023 Broken Authentication | Protect login, recovery and token handling; limit attempts; validate tokens. |
| API3:2023 Broken Object Property Level Authorization | Return and accept only the properties this caller may read or write. |
| API4:2023 Unrestricted Resource Consumption | Limit rate, payload and page size, execution time and paid third-party calls. |
| API5:2023 Broken Function Level Authorization | Check role on every operation, especially administrative ones. |
| API6:2023 Unrestricted Access to Sensitive Business Flows | Limit automated abuse of flows such as purchase or sign-up. |
| API7:2023 Server Side Request Forgery | Validate user-supplied URLs against an allow list before fetching. |
| API8:2023 Security Misconfiguration | Harden every layer: TLS, CORS, headers, methods, error detail. |
| API9:2023 Improper Inventory Management | Track hosts and versions; retire old and debug endpoints. |
| API10:2023 Unsafe Consumption of APIs | Validate third-party responses like user input; restrict redirects and timeouts. |

Source: <https://github.com/OWASP/API-Security/tree/master/editions/2023/en>, OWASP Foundation, CC BY-SA 4.0.
