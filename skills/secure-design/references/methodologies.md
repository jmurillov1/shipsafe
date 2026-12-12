# Secure development methodologies

## Choose

| Need | Use |
| --- | --- |
| Activities for a team to add to its development process | Microsoft SDL |
| A common vocabulary for practices, for suppliers or compliance | NIST SSDF |
| Measure an organization's maturity and plan improvement | OWASP SAMM |
| Security checks automated in the delivery pipeline | DevSecOps |

They can be combined. The table is this plugin's guidance. Ask about team size, process and obligations before recommending one.

## Microsoft SDL: 10 practices

1. Establish security standards, metrics, and governance
2. Require use of proven security features, languages, and frameworks
3. Perform security design review and threat modeling
4. Define and use cryptography standards
5. Secure the software supply chain
6. Secure the engineering environment
7. Perform security testing
8. Ensure operational platform security
9. Implement security monitoring and response
10. Provide security training

Source: <https://www.microsoft.com/securityengineering/sdl/practices>.

## NIST SSDF 1.1 (SP 800-218)

| ID | Practice |
| --- | --- |
| PO.1 | Define Security Requirements for Software Development |
| PO.2 | Implement Roles and Responsibilities |
| PO.3 | Implement Supporting Toolchains |
| PO.4 | Define and Use Criteria for Software Security Checks |
| PO.5 | Implement and Maintain Secure Environments for Software Development |
| PS.1 | Protect All Forms of Code from Unauthorized Access and Tampering |
| PS.2 | Provide a Mechanism for Verifying Software Release Integrity |
| PS.3 | Archive and Protect Each Software Release |
| PW.1 | Design Software to Meet Security Requirements and Mitigate Security Risks |
| PW.2 | Review the Software Design to Verify Compliance with Security Requirements and Risk Information |
| PW.4 | Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality |
| PW.5 | Create Source Code by Adhering to Secure Coding Practices |
| PW.6 | Configure the Compilation, Interpreter, and Build Processes to Improve Executable Security |
| PW.7 | Review and/or Analyze Human-Readable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements |
| PW.8 | Test Executable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements |
| PW.9 | Configure Software to Have Secure Settings by Default |
| RV.1 | Identify and Confirm Vulnerabilities on an Ongoing Basis |
| RV.2 | Assess, Prioritize, and Remediate Vulnerabilities |
| RV.3 | Analyze Vulnerabilities to Identify Their Root Causes |

PO: prepare the organization. PS: protect the software. PW: produce well-secured software. RV: respond to vulnerabilities. Source: <https://csrc.nist.gov/pubs/sp/800/218/final>.

## OWASP SAMM 2

| Business function | Security practices |
| --- | --- |
| Governance | Strategy and Metrics; Policy and Compliance; Education and Guidance |
| Design | Threat Assessment; Security Requirements; Secure Architecture |
| Implementation | Secure Build; Secure Deployment; Defect Management |
| Verification | Architecture Assessment; Requirements-driven Testing; Security Testing |
| Operations | Incident Management; Environment Management; Operational Management |

Source: <https://owaspsamm.org/model/>, OWASP, CC BY-SA 4.0.

## DevSecOps

A way to build and run a secure delivery pipeline, so that problems are detected early and continuously. Activities listed by the OWASP DevSecOps Guideline: secret scanning, software composition analysis, static analysis, infrastructure-as-code scanning, supply-chain security, interactive and dynamic testing, API security, cloud and infrastructure scanning, compliance checks, and AI/LLM security. Add them gradually, starting with those that fit the project's stack.

Source: <https://owasp.org/www-project-devsecops-guideline/>.
