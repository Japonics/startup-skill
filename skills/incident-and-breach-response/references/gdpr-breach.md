# GDPR: what counts, when the clock starts, who is told

Load this in steps 4 to 6 of the live mode. General information, not legal advice. Sources: [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679), EDPB Guidelines 9/2022 (version 2.0) and 01/2021 (version 2.0).

## Is it a personal data breach

Art. 4(12): a breach of security that leads to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data. Three kinds, often mixed:

| Kind | In a startup it looks like |
|---|---|
| Confidentiality | open bucket, wrong tenant, stolen mailbox, email to the wrong person |
| Integrity | records changed by an attacker or a bad migration, bank details swapped |
| Availability | deleted database without a copy, ransomware, a lost only key, an outage people feel |

Every security incident is not a breach. An attack that reached no personal data goes to the incident log, not to the authority. Planned maintenance is not a breach.

## When are you "aware"

When you have a **reasonable degree of certainty** that a security incident has compromised personal data (Guidelines 9/2022, para 31). Consequences:

- A suspicion allows a short investigation. During it you are not yet aware, but it has to start at once and be brief (paras 34 to 36). Doing nothing for a week does not postpone the clock: the authority can say you should have known.
- Clear evidence from outside, such as a file with your customers' data, makes you aware when you receive it.
- A lost unencrypted stick: aware when you notice the loss, even though nobody knows who has it.
- Ransom note: aware once you checked that the systems are really hit.
- From a processor: in principle aware when it tells you (para 44).
- "The company" is aware when a person whose job it is learns of it. Support staff and freelancers must know whom to call, or the time is lost and the authority asks why.

Write both times into the log: first signal, and awareness, with the reason. If the two are far apart, explain what you did in between. In doubt use the earlier one for planning.

## Counting the 72 hours

Run `scripts/breach_clock.py`. The rules behind it:

- Art. 33(1): without undue delay and, where feasible, not later than 72 hours after becoming aware. Later: with the reasons for the delay.
- Regulation 1182/71 governs periods in EU acts, and the EDPB refers to it. Weekends and holidays are included (Art. 3(3)). The shift to the next working day is for periods "expressed otherwise than in hours" (Art. 3(4)), so it does not help here.
- Art. 3(1) leaves out the hour in which the event happened. That is worth minutes: ignore it.
- Art. 3(5) says that a period of two days or more includes at least two working days. Some use it to argue for more time after a Friday. The guidelines we read do not say so. Never plan on it. If a notice is already late, tell the lawyer about it.
- National authorities may publish their own view of counting. Look at the form's help text.

A missing fact is no reason to wait. Approximate numbers are allowed, and information may come in phases (Art. 33(4), paras 52 to 58). There is no penalty for a report that turns out to be no breach (para 60).

## Who decides what

| Your role | Duty | To whom |
|---|---|---|
| Controller: your users, waitlist, staff, website, billing contacts | Art. 33(1) and 34 | authority and people |
| Processor: content your business customers put into the product | Art. 33(2): tell the controller without undue delay. No risk assessment first (para 44), one notice for each customer (para 47) | your customers |
| Both, the normal case for B2B software | both columns, for different data | |
| Joint controllers | what the arrangement under Art. 26 says. If it says nothing, agree today who notifies | |

A processor may notify the authority on behalf of the controller only with the controller's authorisation. The controller stays responsible (para 48). Never write to your customer's users on your own initiative: your customer decides that, and they may not know your name.

The contract usually has hours. Read all of them: data processing agreement, security annex, order form, the vendor portal of a large customer. Some start at suspicion. The shortest one sets your plan.

## The three outcomes

| Outcome | Test | Law |
|---|---|---|
| Record only | a risk to people is **unlikely**, and you can show why | Art. 33(1), 33(5) |
| Notify the authority | everything else | Art. 33(1) |
| Also tell the people | a **high** risk is likely | Art. 34(1) |

The burden lies on the exception. "We found no sign of abuse" is not the same as "a risk is unlikely". In doubt the EDPB says: notify (para 119).

Risk is about harm to people, not to the company: identity theft, fraud, money, discrimination, loss of confidentiality, stalking, a missed treatment. Weigh how bad and how likely. The criteria (paras 105 to 118): kind of breach; nature, sensitivity and amount of data; how easily people are identified; how severe the consequences; children and other vulnerable people; what kind of organisation you are; how many people. One person can be enough for a high risk. With special categories of data, criminal data and the like, harm is to be considered likely (para 102).

What lowers it, only with evidence: encryption with a safe key and a copy of the data; logs that show no access; one trusted recipient who confirms deletion; data that was lawfully public already.

`scripts/risk_triage.py` applies these. It treats a missing answer as bad news.

## The EDPB's own examples

From Guidelines 01/2021, in our words. Compare facts, not titles: each result depends on the details.

| # | Situation | Authority | People |
|---|---|---|---|
| 1 | Ransomware, good backup, logs show nothing left the network | no | no |
| 2 | Ransomware, no electronic backup, few people, no sensitive data, delays | yes | no |
| 3 | Ransomware in a hospital, backup exists, treatments cancelled | yes | yes |
| 4 | Ransomware, backups hit too, identity and card data possibly copied | yes | yes |
| 5 | Job applications stolen through injected code | yes | yes |
| 6 | Passwords stolen with user names, no contact data. Strong hash, salts not leaked | no | no, but advisable |
| 7 | Credential stuffing at a bank | yes | yes, all users |
| 8 | A leaver took customer contacts | yes | no |
| 9 | Two dozen customers' data to one trusted agent who deleted it | no | no |
| 10 | Stolen encrypted tablets, copy exists | no | no |
| 11 | Stolen unencrypted laptop, many people | yes | yes |
| 12 | Stolen paper file with health data | yes | yes |
| 13 | Two parcels swapped with their bills | no | no, though they will be contacted |
| 14 | Confidential job-seeker data emailed to a large mailing list | yes | yes |
| 15 | List of 15 course participants to former participants, deleted at once | no | no |
| 16 | One insurance letter in the wrong envelope | yes | no |
| 17 | Caller talked support into changing a customer's email | yes | yes |
| 18 | Mailbox rules forwarded payroll mail for months | yes | yes, all of them |

Numbers 9 and 16 look alike and end differently: a professional bound to secrecy who confirms deletion, against a stranger.

## What the notice to the authority contains

Art. 33(3), at least: the nature of the breach with categories and approximate numbers of people and of records; a contact point; the likely consequences; the measures taken or proposed, including those that soften the harm. Authorities ask for more in their forms: time of start, discovery and awareness, reasons for delay, processor involved, other countries, whether people were told. Prepare with `assets/authority-notification.html` and copy into the form. No names of affected people, no passwords, no exploit details beyond what is asked.

Name your processor if it was the source (example after para 54).

## Telling the people

Art. 34(2): plain language; what happened; contact point; likely consequences; what you did and what they can do. Directly, one message about nothing else, not a blog post alone (paras 88 to 90), not through the channel that was compromised (para 92), in the language you normally use with them. As soon as possible: in urgent cases even before the authority is told (para 59).

Exceptions, Art. 34(3): the data was unreadable for others; your later measures removed the high risk; or it would take disproportionate effort, and then a public notice of equal effect replaces the letter. The authority can order the notice (Art. 34(4)). Leaving people untold because it is embarrassing is not on the list.

If the police ask you to wait, get the request in writing and log it (Recital 88, para 95).

## The register

Art. 33(5): every breach, notified or not: facts, effects, remedial action. The EDPB adds causes and the reasons for each decision, above all for not notifying (paras 123 to 125). Use `assets/breach-register.csv`. Keep personal data out of it.

## Did the Digital Omnibus change this

The Commission's proposal COM(2025) 837 would among other things raise the threshold for notifying the authority, lengthen the deadline and create a single entry point. People quote it as if it were law. Check before you answer:

1. Open [Art. 33 GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679) in the current consolidated version. The number of hours in paragraph 1 is the answer.
2. **It says 72 hours:** the proposal is not law. The rule is 72 hours, notification unless a risk is unlikely, to your data protection authority. The stage of the proposal is in the [procedure file 2025/0360(COD)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)).
3. **It says something else:** read from when the change applies and use the text that applied when you became aware. Tell the founder that the times and tables of this skill, and `breach_clock.py`, are then out of date.

Do not mix it up with the omnibus on artificial intelligence, which is a separate act.

## Fines and claims

Breaking Art. 33 or 34 falls under Art. 83(4)(a) GDPR. People can claim damages (Art. 82). Germany: a notification under Art. 33 or 34 may be used against the notifier in administrative fine and criminal proceedings only with its consent (BDSG §§ 42(4), 43(4)). Elsewhere ask the lawyer how the wording may be used. It is a reason for care with words, never for silence.
