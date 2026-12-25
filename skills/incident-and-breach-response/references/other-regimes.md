# Other reporting duties: NIS2, Cyber Resilience Act, DORA, telecom, UK

Load this in step 7. One incident can start several clocks with different recipients. A notice to the data protection authority does not satisfy the others. Most early startups have only the GDPR and their contracts, but check, because these start with 24 hours.

## Two-minute test

| Question | If yes |
|---|---|
| Do you run cloud, data centre, DNS, domain, CDN, managed IT or security services, a marketplace, a search engine or a social network, or another activity in the annexes of NIS2, **and** have 50 or more people or exceed the financial limits of a small company? | NIS2 |
| Do you provide DNS, a top-level domain, trust services such as e-signatures, or public electronic communications? | NIS2 regardless of size |
| Do you sell or offer software people install, a mobile app, a browser extension, firmware or a device in the EU? | Cyber Resilience Act, Art. 14 |
| Are you a bank, payment institution, crypto-asset service, insurer or another financial entity? Or do you supply one? | DORA |
| Do you provide internet access, telephony or messaging to the public? | telecom rules, special clock |

Unsure: write "assumed no", the reason, and ask the lawyer today, not after the 24 hours.

## NIS2, Directive (EU) 2022/2555

**Who:** entities in the sectors of Annexes I and II that are medium-sized or larger (Art. 2(1)), and some regardless of size (Art. 2(2)). `launch-readiness` (references/incident-and-law.md) has the scope in more detail. For cloud, managed services, marketplaces and the other digital providers, the country of the main establishment is competent (Art. 26).

**What is reported:** a significant incident: severe disruption or financial loss for you, or considerable damage to others, caused or possible (Art. 23(3)). For the digital providers, Commission Implementing Regulation (EU) 2024/2690 sets measurable criteria in Arts. 3 to 14, such as minutes of downtime, share of users and suspected malicious access. Read the article for your type of service. National sector rules may add thresholds.

**When (Art. 23(4)), from becoming aware of the significant incident:**

| Step | Limit | Content |
|---|---|---|
| Early warning | 24 hours | malicious suspected or not, cross-border or not |
| Incident notification | 72 hours, trust service providers 24 | update, first assessment of severity and impact, indicators of compromise |
| Intermediate report | when asked | status |
| Final report | one month after the notification | description, cause, measures, cross-border effect. If still running: progress report, final one a month after the end |

Also tell the users of the service where appropriate (Art. 23(1) and (2)). A report does not by itself increase liability (Art. 23(1)).

**National law on 25 December 2026.** The directive works only through it. Check it again.

| Country | State | Where |
|---|---|---|
| pl | Act of 23 January 2026 (Dz.U. 2026 poz. 252), in force since April 2026, changed the act on the national cybersecurity system. Art. 11: early warning 24 h, notification 72 h, **counted from detection ("od momentu wykrycia")**, final report in a month, to the sector CSIRT through the S46 system. Companies that met the criteria when the act started have 12 months to begin with most duties (Art. 33(1) of the amending act; the ministry gives 3 April 2027). Others: ask | https://api.sejm.gov.pl/eli/acts/DU/2026/252/text.pdf |
| de | in force: BSIG § 32, same steps, to a joint reporting office of BSI and BBK. Categories in § 28 | https://www.gesetze-im-internet.de/bsig_2025/__32.html |
| fr | parliament adopted the law on 15 December 2026. We could not confirm its publication, start or decrees. Look on Légifrance and at the ANSSI | https://www.legifrance.gouv.fr |
| nl | Cyberbeveiligingswet in force since 15 August 2026. One report through the NCSC portal reaches CSIRT and supervisor. Thresholds are in the ministerial regulations of each sector | https://www.rijksoverheid.nl |
| ee | Küberturvalisuse seadus as amended from 1 January 2026, § 8: first notice 24 h, notification 72 h, final report in a month, to RIA | https://www.riigiteataja.ee |
| uk | not EU law. See below | |
| other | https://digital-strategy.ec.europa.eu/en/policies/nis-transposition | |

**You are outside NIS2 but your customer is inside:** it needs facts from you in hours. The contract decides how fast. Send what you know.

## Cyber Resilience Act, Regulation (EU) 2024/2847

The reporting duty in **Art. 14 has applied since 11 September 2026** (Art. 71(2)), also for products sold earlier (Art. 69(3)), years before most other duties. It is for the manufacturer: whoever markets the product under its own name. A purely hosted service is usually outside, but the server part a product cannot work without can belong to the product. Scope and the rest of the duties: `cyber-resilience-act`.

Two different triggers:

| Trigger | 24 h | 72 h | Final report |
|---|---|---|---|
| **Actively exploited vulnerability** in the product: reliable evidence that somebody malicious used it (Art. 3, 14(1), (2)) | early warning, countries where the product is available | notification: product, nature, corrective measures | 14 days after a fix or mitigation is available |
| **Severe incident** with an impact on the product's security (Art. 14(3) to (5)): it can hit the protection of important data or functions, or can bring malicious code into the product or to users. A stolen signing key or a poisoned update channel is the classic | early warning, malicious suspected or not | notification with first assessment | one month after the notification |

- Where: the Single Reporting Platform of ENISA, once for all countries, to the CSIRT of your main establishment: https://portal.cra-srp.enisa.europa.eu. Guides and FAQ: https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp. Users act there as "assigned representatives" who register first: do that before you need it.
- Tell the affected users, and all users where appropriate, with what they can do (Art. 14(8)).
- A hole found by a well-meaning researcher and not used by anyone malicious is not a mandatory report (recital on actively exploited vulnerabilities). Fix it anyway.
- Micro and small enterprises are not fined for missing the 24-hour step (Art. 64(10)(a)). The duty and the later steps remain.

## DORA, Regulation (EU) 2022/2554: you supply a financial company

You do not report to the financial supervisor. Your customer does, and quickly: the first notice within four hours after it classifies the incident as major and no later than 24 hours after becoming aware, then an intermediate report within 72 hours (Delegated Regulation (EU) 2025/301, Art. 5). So:

- your contract obliges you to help when an incident concerns your service (Art. 30(2)(f)), and for critical or important functions to report developments that matter (Art. 30(3)(b));
- expect hours, not days, a named contact at night, and a form of their own;
- send facts in this order: which service, since when, which of their data, still running, workaround, next update.

Are you the financial entity yourself? Then this skill is not enough: compliance lawyer now, `regulated-product-check` later.

## Telecom and ePrivacy

Providers of publicly available electronic communications services report **every** personal data breach to the competent national authority within 24 hours of detection where feasible, and the rest within three days (Regulation (EU) No 611/2013, Art. 2). There is no risk threshold. Whether a messaging or calling function makes you such a provider is a question for a lawyer. In the UK the limit was changed to 72 hours (PECR reg. 5A and the UK version of Regulation 611/2013, as amended by section 111 of the Data (Use and Access) Act 2025, in force since 20 August 2025).

## United Kingdom

- **UK GDPR Art. 33 and 34:** same structure, 72 hours, to the Information Commission.
- **NIS Regulations 2018, reg. 12:** relevant digital service providers (online marketplace, search engine, cloud) report an incident with a substantial impact within 72 hours of first becoming aware, to the Information Commission. Small companies: check the definition.
- **Cyber Security and Resilience (Network and Information Systems) Bill:** meant to widen this, with a first report within 24 hours and a full one within 72. We could not confirm Royal Assent on 25 December 2026. Check https://bills.parliament.uk/bills/4035.
- Selling installable software from the UK into the EU: the Cyber Resilience Act applies to you.

## Serious incidents of an AI system

Providers of high-risk AI systems have a separate duty to report serious incidents (AI Act, Art. 73). Its start and the classification were subject to amendments: check with `ai-act-check` before you say yes or no.

## One incident, one table

Fill this in and put the earliest deadline first. `scripts/breach_clock.py` gives the times.

| Regime | Applies: known, assumed no, open | Recipient | First deadline | Sent (time, number) | Next |
|---|---|---|---|---|---|
| Contracts with customers | | | | | |
| GDPR, UK GDPR | | | | | |
| NIS2 national law | | | | | |
| Cyber Resilience Act | | | | | |
| Insurance policy | | | | | |
| Police | | | | | |

The facts in all of them must match. Differences are the first thing an investigator sees. Keep one fact sheet and copy from it.
