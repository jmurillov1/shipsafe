# Design principles

For each architecture decision, ask the matching questions. Report only the principles a decision breaks or depends on.

| Principle | Ask of the design |
| --- | --- |
| Least privilege and separation of duties | Does each user, service and key have only the access it needs? Can one actor alone do damage that should need two? |
| Defense in depth | If this control fails, what else stops the attack? |
| Zero trust | What is trusted because of where it is on the network? Verify it instead. |
| Security in the open | Would the design still be safe if the attacker read the source and the documentation? |
| Minimize attack surface | Which endpoint, feature, dependency or stored data can be removed? |
| Secure defaults | What happens if nobody configures anything? |
| Fail securely | On error or timeout, is access denied and are internals hidden? |
| Complete mediation | Is every request authorized on the server, including background and internal paths? |
| Data minimization | Is each sensitive field needed, and for how long? |

The first four are the principles of the [OWASP Secure Product Design Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Product_Design_Cheat_Sheet.html) (CC BY-SA 4.0); the others are widely used design principles. The questions are this plugin's wording.
