# What you may send, and what stays confidential

Read this before anything leaves the company. Before you tell the founder that something is protected, open the article in the row and note page and day.

## Contents

1. Before you send
2. Secrecy is not the same in every profession
3. AI tools
4. What the pack contains
5. What stays out

## 1. Before you send

1. **First message without secrets:** who you are, the other side's name for the conflict check, the topic, the deadline. No documents.
2. **Your own duty of secrecy.** An NDA with a customer or investor usually allows disclosure to advisers who are bound to secrecy. Read the clause. If it does not, ask the other side.
3. **Personal data.** Send roles, not names, unless names matter. An employee's health data, a list of customers or passports of founders go only if the question needs them.
4. **Channel.** Use the office's portal or an encrypted archive with the password by another way. Never a public link. No secrets, keys or passwords in the pack at all.
5. **Data protection role.** A lawyer usually acts as a controller of their own, not as your processor. Ask the office, do not send a processing agreement by reflex.

## 2. Secrecy is not the same in every profession

There are two different things. **Duty of secrecy:** the person may not tell. **Privilege, or the right to refuse testimony:** the authority or the other side may not demand it. A person can have the first without the second.

| Country | Lawyer | Tax adviser | Accountant, others |
|---|---|---|---|
| **pl** | *adwokat*: everything learned while giving legal help, without limit in time ([Prawo o adwokaturze](https://api.sejm.gov.pl/eli/acts/DU/1982/124/text/U/D19820124Lj.pdf) Art. 6). *radca prawny*: the same ([ustawa o radcach prawnych](https://api.sejm.gov.pl/eli/acts/DU/1982/145/text/U/D19820145Lj.pdf) Art. 3(3) to (5)). Exceptions: money laundering rules and tax scheme reporting | secrecy and a limit on being heard as a witness ([ustawa o doradztwie podatkowym](https://api.sejm.gov.pl/eli/acts/DU/1996/475/text/U/D19960475Lj.pdf) Art. 37), same two exceptions | an accountant without such a title: only what your contract says |
| **de** | [BRAO § 43a(2)](https://www.gesetze-im-internet.de/brao/__43a.html); breach is a crime ([StGB § 203](https://www.gesetze-im-internet.de/stgb/__203.html)); right to refuse testimony ([StPO § 53(1) no. 3](https://www.gesetze-im-internet.de/stpo/__53.html)) | [StBerG § 57(1)](https://www.gesetze-im-internet.de/stberg/__57.html); StGB § 203 and StPO § 53 name tax advisers and auditors too | a bookkeeper or consultant is not on these lists |
| **fr** | professional secrecy of the *avocat* is strict. Ask the lawyer for the rule and its limits; the national bar is at https://www.cnb.avocat.fr/ | through the lawyer | *expert-comptable*: own rules, ask |
| **nl** | [Advocatenwet Art. 11a](https://wetten.overheid.nl/jci1.3:c:BWBR0002093&artikel=11a): secrecy, also for staff, continues after the end | courts treat tax advisers differently from advocates. Do not assume full legal privilege: search https://uitspraken.rechtspraak.nl/ for "verschoningsrecht belastingadviseur" or ask, before you write down anything delicate | same question |
| **ee** | bar members: secrecy under the Bar Association Act: read it at [Riigi Teataja](https://www.riigiteataja.ee/en/) | ask which rule binds them, and get it in writing | contract |
| **uk** | legal advice privilege covers communication with lawyers for legal advice | **not** covered when an accountant gives tax advice, even if the advice is legal in nature: *R (Prudential) v Special Commissioner of Income Tax* [[2013] UKSC 1](https://caselaw.nationalarchives.gov.uk/uksc/2013/1) | same |
| **other** | ask: "Who can force you to disclose what I tell you?" | | |

**What follows.** Something delicate (a possible offence, a dispute, insolvency, an incident) goes to a **lawyer first**, by word of mouth, before you write an analysis. Let the lawyer engage the tax adviser or expert where that helps protection in your country.

In-house lawyers: protection can be narrower than for an external lawyer, in particular in competition investigations of the European Commission. Ask before you rely on it.

A notary, a data protection officer, a broker, an incubator's lawyer and another founder are not your lawyers. Do not give them your side of a dispute.

## 3. AI tools

- **What you type into an AI service is a disclosure to a third party.** No settled European rule makes a chat with an AI tool privileged. Treat it as not privileged. Do not analyse your own guilt, a dispute strategy or an incident's causes in a chat before a lawyer has told you how.
- In the United Kingdom, the Upper Tribunal observed ([[2026] UKUT 81 (IAC)](https://caselaw.nationalarchives.gov.uk/ukut/iac/2026/81), paragraph 21) that putting client documents into an open AI tool places them in the public domain, breaches confidentiality and waives privilege. It distinguished closed tools. This was a remark about lawyers in immigration cases, not a rule for every company, but it shows how judges think.
- **Reading the lawyer's advice with an AI tool** can have the same effect. Ask first. If you do it, use a business account without training and with a processing agreement.
- **Ask the reviewer** which tools the office uses, whether entries are kept, and who checks the result. A professional has an answer.
- **Say that AI drafted your text.** Hidden AI use costs trust and lets invented references through.

This skill runs inside an AI agent. Before you paste a lawyer's letter into this conversation, decide whether you want that. `review_pack.py` works on file names, gaps and hashes on your own computer and sends nothing. The agent that runs it sees its output.

## 4. What the pack contains

```text
startup/legal/reviews/2027-01-04-contract-lawyer/
  00-review-brief.pdf        two pages
  01-facts-sheet.pdf
  02-decisions.pdf
  03-questions.pdf           if they do not fit into the brief
  10-<document>.pdf          most important first; add an editable file if they ask
  20-attachments/            only what a question refers to
  index.md                   versions and SHA-256, copied from the scan
```

## 5. What stays out

- drafts you have given up, chat logs, the whole email history
- anything under another NDA that does not allow it
- customer lists, payroll, passports, health data, unless asked for
- passwords, keys, production data
- the other side's confidential documents that reached you by mistake: tell the lawyer that they exist, do not attach them
