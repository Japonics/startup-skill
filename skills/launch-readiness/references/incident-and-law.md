# Incidents and what the law asks of a small company

Load this for steps 7 and 9. General information, not legal advice. The cookbook article behind the country notes has not been reviewed by a lawyer yet.

Dates of application are left out on purpose, because amending acts move them. Open the act in the current consolidated version, read the article on application, and say in the report when you read it: [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679), [NIS2](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2555), [Cyber Resilience Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847).

## GDPR: the part every company with users has

**Security of processing, Art. 32.** Controller and processor must apply measures appropriate to the risk. The article names, among others: pseudonymisation and encryption (32(1)(a)), ongoing confidentiality, integrity, availability and resilience of systems (b), the ability to restore availability and access to personal data in a timely manner after an incident (c), and a process for regularly testing and evaluating the measures (d). The risks to weigh include accidental or unlawful destruction, loss, alteration, and unauthorised disclosure or access (32(2)).

What that means in this skill's terms: access control that works, encryption in transit, backups that have been restored, and a repeated check. A startup that can show a dated readiness report, a restore drill log and an accounts register has evidence for Art. 32. One that cannot has nothing to show.

**Breach notification, Art. 33.**

- Notify the supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware, unless the breach is unlikely to result in a risk to people's rights and freedoms. A later notice must give reasons for the delay (33(1)).
- A processor tells the controller without undue delay (33(2)). If the startup processes data for business customers, its contract will usually set a shorter clock.
- The notice contains at least: the nature of the breach with approximate numbers of people and records, a contact point, the likely consequences, the measures taken or proposed (33(3)). Information may follow in phases (33(4)).
- Every breach is documented, reported or not: facts, effects, remedial action (33(5)). Keep a simple register.
- Where the risk to people is high, they must be told as well (Art. 34). Ask a lawyer when in doubt.

The EDPB's Guidelines 9/2022 on personal data breach notification (take the newest version) explain when a company counts as "aware" and give examples. Read them before the first incident, not during it.

A breach is not only a leak. Loss of data with no backup and data made unavailable also count.

## NIS2 (Directive (EU) 2022/2555)

Most early startups are outside it. Check three things.

1. **Sector.** The directive covers entities of the types listed in its annexes. Those closest to software companies: in Annex I, digital infrastructure (DNS service providers, top-level domain registries, cloud computing service providers, data centre service providers, content delivery networks, trust service providers) and business-to-business ICT service management (managed service providers); in Annex II, digital providers (online marketplaces, online search engines, social networking platforms). "Software company" is not a category by itself.
2. **Size.** It applies to entities in those sectors that are medium-sized or larger under [Recommendation 2003/361/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003H0361) (Art. 2(1)): by the number of people alone, or when both turnover and balance sheet are above the limit for a small company. Read the limits in its Annex, Art. 2.
3. **Regardless of size** (Art. 2(2)): among others, providers of public electronic communications networks or services, trust service providers, top-level domain registries and DNS service providers, and entities that are the sole provider of an essential service in a member state.

If it applies: risk-management measures listed in Art. 21(2), including incident handling, backup and disaster recovery, supply chain security, secure development, cyber hygiene and training, cryptography, access control, and multi-factor authentication where appropriate. Significant incidents are reported in stages (Art. 23(4)): an early warning within 24 hours, a notification within 72 hours, a final report within one month.

Status: a directive works through national law. National acts start on different days, have their own transitions and add registration duties. Find the act on the [Commission's page on transposition](https://digital-strategy.ec.europa.eu/en/policies/nis-transposition) and read its last articles. Whether and how it applies in one country is a question for a lawyer there.

Why a small company should still care: larger customers that are in scope must manage their supply chain (Art. 21(2)(d)), so they send security questionnaires to their suppliers. The readiness report answers most of those questions.

## Cyber Resilience Act (Regulation (EU) 2024/2847)

It covers "products with digital elements" placed on the EU market: connectable hardware and software, including apps and computer programs. The manufacturer is whoever develops the product or has it developed and markets it under its own name, paid or free.

- **A hosted service** as such is not the target. Remote data processing counts only where the software is designed by or for the manufacturer and the product needs it for a function (recital 11). Cloud services outside that definition fall under NIS2, not this regulation (recital 12).
- **Downloadable software, a mobile or desktop app, a browser extension, firmware or a device** sold or offered in the course of a commercial activity is in scope whatever the company's size.
- **Open-source software that its maker does not monetise** is not treated as made available on the market (recital 18). Monetising it changes that. Optional paid support alone is not enough according to the Commission's guidance ([C/2026/6013](https://eur-lex.europa.eu/eli/C/2026/6013/oj), points 55 to 57), while recital 15 sounds stricter: details in `cyber-resilience-act`, and a point for the lawyer.

The regulation applies in stages. The reporting duties of Art. 14 start first, the main obligations later: read both days in Art. 71(2) of the current text and put them into the plan. Products placed on the market before the main date are caught only after a substantial modification, but the reporting duty covers them too (Art. 69).

Main duties: cybersecurity requirements across design, development and maintenance, vulnerability handling for a support period of at least five years unless the product is expected to be used for less (Art. 13(8)), and CE marking. Reporting (Art. 14): an actively exploited vulnerability or a severe incident needs an early warning within 24 hours and a notification within 72 hours, then a final report within 14 days of a fix being available for a vulnerability, or within one month for an incident.

Penalties: Art. 64 sets a maximum as a fixed sum or a share of worldwide turnover, and member states set the rest. Microenterprises and small enterprises are not fined for missing the 24-hour early-warning deadlines (Art. 64(10)), which is the only size relief in the penalty article.

The Commission publishes guidance for manufacturers on its Cyber Resilience Act page. If the product is something a customer installs, ask a lawyer before launch, since the reporting duty comes first.

## Which of these applies: a quick test

| Product | GDPR Art. 32 and 33 | NIS2 | Cyber Resilience Act |
|---|---|---|---|
| Hosted web app for consumers or businesses, small company | yes, if it holds personal data | usually no | usually no, ask if it ships any client software |
| Mobile app from the app stores | yes | usually no | likely yes, ask a lawyer |
| Desktop software, plugin, browser extension, firmware, device | yes, if it handles personal data | usually no | yes |
| Managed IT service, cloud or data centre service, DNS, marketplace, social platform | yes | depends on size and type, ask a lawyer | depends on what is shipped |
| Open-source library with no monetisation | only if you process personal data | no | not treated as placed on the market |

"Usually" means: write it in the report as assumed and name the question for a lawyer.

## United Kingdom

The UK is outside the EU. Personal data breaches are reported to the Information Commission (still widely called the ICO) under the UK version of the GDPR, with the same 72-hour window. NIS2 and the Cyber Resilience Act are EU law: they matter to a UK company that sells into the EU, and the UK has its own rules. Check separately.

## Where to report and who helps

From the Japonics Startup Cookbook. Confirm the address on the authority's own site before putting it on the incident page.

| Country | Personal data breach | Incidents and help |
|---|---|---|
| pl | UODO | CERT Polska takes incident reports. moje.cert.pl is its free service that looks for vulnerabilities on your domain. |
| de | the data protection authority of your federal state | BSI has a first-aid page for companies and a reporting form. |
| fr | CNIL, through its online form | 17Cyber, run by the police, the gendarmerie and Cybermalveillance.gouv.fr, guides companies step by step. |
| nl | Autoriteit Persoonsgegevens | Nationaal Cyber Security Centrum publishes advice and self-assessment tools. |
| ee | Andmekaitse Inspektsioon | CERT-EE at the state authority RIA. |
| uk | Information Commission (ICO) | Report Fraud for cyber crime (in Scotland, the police). NCSC has a guide for small organisations. |
| other | the authority on the European Data Protection Board's list of members | the national CERT or CSIRT. Look both up and put them on the incident page. |

When users in several EU countries are affected, ask a lawyer before an incident which authority the company reports to.

## The first hour

Put this on `assets/incident-page-template.md` with names and numbers.

1. One person runs it. A second person is the backup.
2. Cut off the compromised account. Replace keys and passwords, starting with email.
3. Write down the time you found out. The 72 hours run from there.
4. Take screenshots and keep logs. Delete nothing.
5. Establish: which data, whose, how many people, since when, is it still leaking.
6. Notify: co-founders, a data protection lawyer, the provider concerned, then the authority and the people affected as the law requires.
7. Tell customers what you know, what you do not know yet and when you will write again.
8. Afterwards: add it to the breach register, fix the cause, repeat the relevant check.

## Worked example (made up)

In a company of four in Gdańsk, someone enters their email password on a fake invoice page. The attacker cannot sign in, because the second factor is a security key. The team changes the password, checks forwarding rules and writes the event into the register with the time and the reasoning: no personal data was reached, so a risk to people is unlikely and no notification is sent. Twenty minutes. Without the second factor it would have been a mailbox full of customer data and a 72-hour clock.
