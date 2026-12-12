# Threat modeling

Work through the four questions of the [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) (CC BY 4.0):

1. **What are we working on?** Draw the components, data stores, external parties, data flows and trust boundaries. A short Mermaid data flow diagram or a list is enough. Mark the assets and actors.
2. **What can go wrong?** Apply STRIDE to each flow and component that touches a trust boundary.
3. **What are we going to do about it?** Mitigate, eliminate, transfer or accept each threat, and name the owner of an accepted risk.
4. **Did we do a good enough job?** List what was not covered and which assumptions would change the result.

## STRIDE

| Category | Question | Property at stake |
| --- | --- | --- |
| Spoofing | Can someone act as another user or system? | Authentication |
| Tampering | Can data be changed in storage or in transit? | Integrity |
| Repudiation | Can someone deny an action without proof against it? | Non-repudiation |
| Information Disclosure | Can data reach someone not allowed to see it? | Confidentiality |
| Denial of Service | Can valid users be denied the service? | Availability |
| Elevation of Privilege | Can someone gain rights they were not given? | Authorization |

Categories from <https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats>; questions are this plugin's wording.

Also describe abuse cases: how a legitimate feature could be used to cause harm, especially with automation.

## Output

| ID | Element or flow | STRIDE | Threat (who, what, outcome) | Response and control | ASVS (`v5.0.0-x.y.z`) | Likelihood | Impact | Risk |
| --- | --- | --- | --- | --- | --- | --- |

Rate the risk with [risk rating](risk-rating.md) and keep the likelihood and impact in their own columns, so the level can be checked.
