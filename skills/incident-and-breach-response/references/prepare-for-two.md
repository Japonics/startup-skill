# Being ready with two people

Load this in preparation mode. Goal: in one afternoon a plan that fits on two pages, and one exercise.

## Roles

Large companies have ten roles. You need three hats, and the first two never on one head if you can avoid it.

| Hat | Does | Does not |
|---|---|---|
| **Decides** | declares the incident, holds the clock, decides on notices and on switching off, talks to lawyer and insurer | type commands |
| **Contains** | technical work, evidence | write to customers |
| **Writes** | log, messages, answers | guess |

Two founders: A contains, B decides and writes. Every hat has a stand-in, because incidents happen on flights. **Alone:** ask one outsider now to be your second phone: a former colleague, your developer, the lawyer's assistant. Give them the plan, not the passwords. A sealed envelope or an emergency contact in the password manager covers the case that you are the one who is missing.

Holidays: for each week it is clear who has the phone. Tell customers with contract hours how to reach you out of hours, and check that the number rings.

## Decide in calm

Write these into the plan, because at two in the morning they start an argument:

1. When is it an "incident"? Suggested trigger: personal data may have been seen, changed or lost by someone who should not; a stranger has access; the product is down longer than your promise; money went to the wrong account.
2. Who may switch the product off without asking? Name both founders. Being down for an hour is cheaper than an open leak.
3. Which authority is yours, and does the account or eID for its form work?
4. The shortest contract deadline and its address. List all.
5. Which other regimes apply: `references/other-regimes.md`, with the reason.
6. What may be spent on a lawyer and a forensic specialist without a vote.
7. We do not pay ransom, or: we decide only with lawyer, insurer and police.

## What to prepare in the systems

- An inventory of what data is where. Without it nobody can say who is affected: `data-map-and-vendors`.
- Logs: sign-ins, admin actions, exports, storage access. Kept for at least three months as a rule of thumb, without content that does not belong in logs. Try one question: "who opened this record last month?"
- A tested restore: `launch-readiness` (restore drill). One copy that the production account cannot delete.
- Keys: a list of every secret, where it is used and how to rotate it. Rotate one for practice.
- A way to end all sessions, and to switch off one feature or one tenant.
- Two administrators with recovery codes offline.
- A contact for reports from outside: `security@` and a `security.txt` file. Somebody reads it.
- A second channel for the team and a way to reach customers when your mail is down. Export the customer contacts regularly into a safe place.
- The plan on paper or on the phones. A plan in the system that is down is no plan.
- Contracts: do not promise 12 hours if nobody is awake. `data-processing-agreement` and `b2b-contracts`.

## Contacts to collect today

Lawyer for data protection, with a number for the weekend (ask: "do you answer on a Saturday, and what does it cost"). Insurer hotline and policy number. Security contacts of host, database, mail, repository, payment and AI provider. Authority form. CSIRT. Police unit. Bank emergency line. Forensic firm, if the insurer approves one. A person for each large customer.

## The exercise

`assets/tabletop-scenarios.md`. Sixty minutes, twice a year and after each change of the team or the architecture. One person reads the cards, the others act: open the real form, call the real number (say that it is a test), find the real log. No live system is touched.

Rate only this: how long until somebody decided, until the clock was written down, until you knew whose data it was, until a first text to customers existed. Then change the plan the same day.

The best finding is small: the lawyer's number was wrong, the log is kept for three days, only one person can open the DNS.

## When you grow

First hires: ten minutes on the first day, one rule: "if something looks wrong, call this number, you will never be in trouble for calling". A rota at five people. An on-call payment follows employment law. A data protection officer, if the law requires one (Art. 37 GDPR) or you have one, is told of a breach at once and takes part throughout.
