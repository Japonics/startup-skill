# Minimum security programme for a team of 1 to 10

In order of effect: the first steps stop the most common ways a small company is hurt, and answer the most questions. The order is our judgement, based on the national guides in `sources.md`. Times are rules of thumb.

Not here: checks of the code and the live product. That is `launch-readiness`. Run it first if real data is in the product already.

## Contents

1. The order
2. What each step makes true in a questionnaire
3. Who does it when there is one of you
4. A rhythm that survives a busy month
5. What to leave out for now
6. Free help by country

## 1. The order

### Day 1: accounts

1. A list of all accounts the company depends on, with owner and two administrators: email, domain, hosting, repository, database, payments, bank, stores, AI services.
2. A second factor on each, enforced by the administrator's setting where it exists. Passkey or hardware key first, app second, text message only if nothing else works. Email and domain come first, because whoever has them can reset the rest.
3. A password manager for everybody. A different password per service. No shared logins.
4. Recovery codes stored offline.

### Day 2: devices

5. Disk encryption, screen lock, automatic updates, built-in malware protection on every computer that opens company accounts. Write down the list with the date.
6. Remove administrator rights from daily accounts where possible.

### Week 1: what cannot be undone

7. Automatic backup of the database and files, in an account the production system cannot delete. **Restore it once.** Note duration and result.
8. Keys out of the code, stored in the hosting settings or a secrets service. Replace what was ever committed.
9. Limit production access to those who need it this month.

### Week 2: people and the bad day

10. One page for incidents: who decides, first hour, who is told, the log. `incident-and-breach-response` writes it.
11. Checklist for joining and leaving. Confidentiality in every contract.
12. Half an hour with the team: a false invoice, a false login page, what to report and to whom. Nobody is blamed for reporting.

### Month 1: suppliers and code

13. Register of suppliers with data, country, contract and training setting (`data-map-and-vendors`).
14. Automatic alerts for vulnerable dependencies. Agree on a period for critical ones, and keep it.
15. A second reader for changes to sign-in, permissions and payments. Working alone: automated checks, and a review by an outside developer before launch.
16. A contact for security reports: an address and a `security.txt` file at `/.well-known/security.txt`. RFC 9116 requires the fields Contact and Expires.

### Month 2: write down what is true

17. Five short policies, from `assets/security-policies.md`. After the practice, not before.
18. A list of the ten largest risks, with a decision for each.
19. Overview document and trust page.

### Later, when a customer or the data calls for it

20. An independent test by experts, cyber insurance, central device management, single sign-on, certification.

## 2. What each step makes true in a questionnaire

| Steps | Entries in the answer bank |
|---|---|
| 1 to 4 | `access-mfa`, `access-password`, `access-least`, `ops-keyperson` |
| 5, 6 | `ops-devices` |
| 7 | `ops-backup`, `ops-continuity` |
| 8, 9 | `dev-secrets`, `access-least`, `access-review` |
| 10 to 12 | `inc-process`, `inc-notice`, `access-leaver`, `people-nda`, `people-training` |
| 13 to 16 | `sup-list`, `sup-check`, `dev-dependencies`, `dev-secure`, `dev-disclosure`, `ai-training` |
| 17 to 19 | `gov-policy`, `gov-owner`, `gov-risk` |

## 3. Who does it when there is one of you

A single founder can do steps 1 to 14. Say openly that there is no separation of duties: "One person develops and operates the service. Compensation: automated checks, a log the hosting provider keeps, yearly review by an outside developer." Name a person outside who can reach the accounts in an emergency, with sealed recovery codes, and write down what they may do.

Do not invent a security department. "Security officer: the CTO, who is also one of two developers" is a good answer.

## 4. A rhythm that survives a busy month

| When | What | Time |
|---|---|---|
| Each change of person | Joining or leaving checklist, same day | 30 minutes |
| Monthly | Alerts for dependencies, failed backups, unknown accounts | 30 minutes |
| Quarterly | Access list, device list, one restore, sample of evidence | Half a day |
| Yearly | Policies, suppliers, risks, incident exercise, training, answers in the bank | One to two days |

Put it into the calendar with a name. Each check leaves one dated line in the evidence register. Without the line it did not happen, as far as a customer is concerned.

## 5. What to leave out for now

- A set of 30 bought policies. Nobody reads them, and each unread rule is a rule you break. An auditor or a customer after an incident will compare them with reality.
- Forced password changes every month. Change a password when there is a reason.
- A monitoring platform nobody looks at.
- A compliance tool before you know which certificate a customer pays for.
- Certification as a first step. It proves a system of management you do not yet have.

## 6. Free help by country

- **EU**: ENISA's guide for small companies.
- **Germany**: the BSI's *CyberRisikoCheck*, a standard interview for companies under 50 people under DIN SPEC 27076, done by an IT service provider. The method is free, the provider's time may not be. Ask about funding.
- **France**: the national agency's guide to digital hygiene.
- **Netherlands**: the NCSC's basic principles, and internet.nl for testing a domain.
- **Poland**: CERT Polska and its free scanner moje.cert.pl.
- **Estonia**: RIA, the state authority, with the E-ITS standard.
- **United Kingdom**: the NCSC guide for small organisations, and the five controls of Cyber Essentials, which make a good checklist even without the certificate.
- **Belgium**, useful for everybody: the CyberFundamentals level *Small* for micro-organisations.
- **Any other country**: the national CERT or CSIRT, and the ENISA guide.
