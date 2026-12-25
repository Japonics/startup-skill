# Due diligence, the data room and investor updates

Load this in workflow steps 8 and 9.

## 1. How much diligence to expect

Ralston's seed guide says diligence at the first round should be light, and that an investor who demands detailed financial models from a company a few months old may be one to avoid. That fits a US seed round on standard documents. In Europe expect more paper even for small sums, for three reasons: the instrument is national and often notarised, public co-investors and relief schemes have their own checklists, and a fund that leads does the checking for the angels who follow.

| Investor | Typical depth (a judgement; ask them for their list) |
|---|---|
| Angel, small cheque | A conversation, the cap table, the articles, proof the company owns its code and brand |
| Angel network or syndicate | The same plus a short questionnaire; one member leads |
| Small fund | A checklist: legal, finance, tax, team, product, customers |
| Fund with public money | The same plus state-aid and eligibility statements |

Ask for the checklist the day you receive a written commitment. Answer in one batch, not in drips.

## 2. The data room

A data room is a shared folder with read access for named people. Build it before the round opens; a founder who can share it within an hour looks organised, and gaps found now are cheaper than gaps found by the investor's lawyer.

Use `assets/data-room-checklist.md`. Order and naming:

```text
00 Read me first (index, date, what is missing and when it will be added)
01 Company (register extract, articles, shareholder list or share register, minutes)
02 Cap table (current and fully diluted, every promise, convertible instruments)
03 Founders and team (founders' agreement, vesting, employment and contractor contracts, IP assignments)
04 Intellectual property (who wrote the code, assignments, trade marks, domains, open-source list)
05 Product (short description, architecture in one page, security basics)
06 Customers and revenue (top contracts, pipeline, revenue by month from the bank or billing system)
07 Finance and tax (latest accounts, management accounts, bank balance, debts, tax and social insurance status)
08 Legal and compliance (privacy policy, terms, data processing agreements, licences, disputes)
09 Grants, loans and guarantees (agreements, restrictions on change of owners)
10 The round (deck, plan, use of funds, proposed terms)
```

Rules:

- **Stage what you show.** Before a term sheet: deck, plan, cap table summary, anonymised numbers. After a written commitment and a confidentiality agreement: contracts and names.
- **Personal data.** Payroll, employee contracts, customer lists and support tickets contain personal data. Share the minimum that answers the question, remove or mask names where the question is about numbers, give read-only access to named people, and close access when the round ends. The reason: the company is the controller and stays responsible for what leaves the folder. `privacy-policy` and `data-processing-agreement` hold the detail.
- **No secrets in the room.** No passwords, API keys or production data.
- **One version.** Date every file. The cap table in the room must match the register and the signed documents.
- **Say what is missing.** A line in the index ("IP assignment from the first contractor: being signed, expected 15 January") is better than a gap someone else finds.

Things investors' lawyers find most often, so check them first:

| Gap | Fix before the round | Skill |
|---|---|---|
| Code written by someone who never assigned the rights | Written assignment now | `ip-and-open-source` |
| No vesting between founders; a departed founder with a large stake | Agreement, or a buy-back on terms | `founders-agreement`, `cofounder-conflict` |
| Spoken promises of shares | Write them into the cap table or settle them | `cap-table-and-terms` |
| A grant or loan that restricts new owners | Ask the body for consent early | `grants-and-programmes` |
| Domain, cloud or app-store account in a private name | Move to the company | `domain-and-email` |
| No privacy policy or processor contracts | Write them | `privacy-policy`, `data-processing-agreement` |
| Contractors who look like employees | Adviser check | `first-hire` |

## 3. Investor updates

Send a short update on a fixed day every month to investors, and every month or two to people who said "not yet" and agreed to hear more. The reasons: it keeps help flowing, it makes the next round a continuation instead of a cold start, and writing it forces the founder to look at the numbers.

Y Combinator's material on boards (Anu Hariharan, "How to create and manage a board") makes the same point for later stages: keep status reporting short, lead with highlights, lowlights and the key indicators, and spend the time on the one or two hard questions. An update is that discipline in writing. Its structure below is ours.

| Part | Content | Length |
|---|---|---|
| One line | The month in a sentence, good or bad | 1 sentence |
| Numbers | The same three to five every month, with last month beside them: revenue received, paying customers, cash in bank, monthly costs, months of runway | A small table |
| What went well | Facts, not adjectives | 2 or 3 bullets |
| What went badly | Facts, and what you are doing about it | 2 or 3 bullets |
| Asks | One to three, each answerable in a single reply: an introduction to a named kind of person, a question, a candidate | 1 to 3 bullets |
| Next month | The one result you are working towards | 1 sentence |

Rules:

- Bad news goes in, first and in plain words. Investors forgive bad months and do not forgive surprises.
- Same metrics every month. Changing the metric when it turns down is noticed.
- Money received, not contracts hoped for.
- No customer personal data, no confidential contract terms unless the recipients are bound to confidentiality.
- Thank by name whoever acted on last month's ask and say what came of it.
- Send it even when nothing happened. Especially then.

Template: `assets/investor-update-template.md`. Save each one as `startup/funding/updates/YYYY-MM.md`.

Information rights in an investment agreement may fix what you must send and when (monthly accounts, an annual budget). Those are obligations, not courtesy: note them in `startup/decisions.md` when the round closes.
