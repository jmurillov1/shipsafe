# Risk rating

Adapted from the [OWASP Risk Rating Methodology](https://community.owasp.org/OWASP_Risk_Rating_Methodology) by Jeff Williams and others, CC BY-SA 4.0. This file is shared under the same licence.

Risk combines likelihood and impact. Score each factor from 0 to 9 and average the factors of each side. Use the listed values; say when a score is a guess.

## Likelihood factors

| Factor | Values |
| --- | --- |
| Skill level | 1 none, 3 some, 5 advanced user, 6 network and programming, 9 penetration testing |
| Motive | 1 low or no reward, 4 possible reward, 9 high reward |
| Opportunity | 0 full access or expensive resources needed, 4 special access, 7 some access, 9 none needed |
| Size of group | 2 developers or system administrators, 4 intranet users, 5 partners, 6 authenticated users, 9 anonymous Internet users |
| Ease of discovery | 1 practically impossible, 3 difficult, 7 easy, 9 automated tools |
| Ease of exploit | 1 theoretical, 3 difficult, 5 easy, 9 automated tools |
| Awareness | 1 unknown, 4 hidden, 6 obvious, 9 public knowledge |
| Intrusion detection | 1 active detection, 3 logged and reviewed, 8 logged without review, 9 not logged |

## Impact factors

| Factor | Values |
| --- | --- |
| Confidentiality | 2 minimal non-sensitive, 6 minimal critical or extensive non-sensitive, 7 extensive critical, 9 all data |
| Integrity | 1 minimal slightly corrupt, 3 minimal seriously, 5 extensive slightly, 7 extensive seriously, 9 all totally |
| Availability | 1 minimal secondary, 5 minimal primary or extensive secondary, 7 extensive primary, 9 all |
| Accountability | 1 fully traceable, 7 possibly traceable, 9 anonymous |
| Financial damage | 1 less than the fix, 3 minor, 7 significant, 9 bankruptcy |
| Reputation damage | 1 minimal, 4 loss of major accounts, 5 loss of goodwill, 9 brand damage |
| Non-compliance | 2 minor, 5 clear, 7 high profile |
| Privacy violation | 3 one person, 5 hundreds, 7 thousands, 9 millions |

The first four are technical impact, the last four business impact. Prefer business impact when you know it.

## Result

Levels: 0 to under 3 is low, 3 to under 6 is medium, 6 to 9 is high.

| Impact \ Likelihood | Low | Medium | High |
| --- | --- | --- | --- |
| High | Medium | High | Critical |
| Medium | Low | Medium | High |
| Low | Note | Low | Medium |

The methodology is debated. If the project already uses another one, such as NIST SP 800-30, use that.
