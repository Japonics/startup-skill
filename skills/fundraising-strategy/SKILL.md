---
name: fundraising-strategy
description: Decides with a founder whether to raise outside money at all, and if so how much, from whom and when, then prepares the round - a funding decision with its reasons, three plans for different amounts, an evidence-based investor list ranked for outreach, honest first messages, a data room checklist and a monthly investor update. Covers customers' money, loans, grants, angels, funds and crowdfunding in Europe, angel tax reliefs and cloud credits. Use when a founder says "do I need an investor", "should we bootstrap or raise", "how much should we raise", "how do I find angels or VCs in Europe", "write a cold email to an investor", "investors keep saying it is too early", "what goes in a data room", "write our investor update", "how do I ask someone to be my mentor" or "can we get cloud credits". Not for modelling dilution or reading a term sheet (use cap-table-and-terms), the deck (pitch-deck), grant applications (grants-and-programmes), or accelerator choice (accelerator-selection).
license: MIT
metadata:
  author: Japonics
  version: "1.1.1"
  knowledge-date: "2026-12-25"
  stage: funding
---

# Fundraising strategy

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer and an accountant or tax adviser. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer and an accountant or tax adviser in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem oraz księgowością lub doradcą podatkowym ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with a written decision on whether to raise and from which source, and, if a round makes sense, a plan they can start on Monday: three plans for different amounts, a researched investor list in waves, the first messages, a data room checklist and an update habit. This skill does not promise that a round will close, does not invent investors or market figures, and does not replace the lawyer who must read whatever gets signed.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md` and anything under `startup/funding/`, `startup/numbers/` and `startup/validation/` if they exist. The runway, the number of paying customers and the legal form are often already written down. Do not ask again.
2. You need these facts. Ask only for the ones that are missing, five questions at most:
   - Country and legal form of the company, and where the customers are.
   - Cash in the bank, monthly costs including what the founders live on, revenue received last month and in each of the three months before.
   - Has anyone paid, how many, since when.
   - What the money would buy and what would be true afterwards.
   - Whether the founders want to sell the company one day and accept an owner with a say.
3. If the founder asks for one piece only (a cold email, an update, cloud credits, a request to a mentor), go straight to that step. Check the facts that step depends on and skip the rest.
4. If the company cannot pay debts that are due, stop and open `exit-or-shutdown`: filing deadlines for directors run in weeks and come before any round.

## Workflow

### 1. Find out what the money is for

Ask for the sentence "With this money we will ..., and by the end of it we will have ...". Load `references/raise-or-not.md` section 1. Then run the decision tool with the founder's own answers:

```bash
python3 scripts/cookbook_tool.py show do-you-need-funding
python3 scripts/cookbook_tool.py run do-you-need-funding answers=1,2
```

Done when you can name the shortage (sales, capacity, living costs or research) and the evidence for it. If it is sales, say that an investor will not fix it, and hand over to `first-customers` after writing the decision.

### 2. Test survival without a round

Run the break-even test with real numbers and read the result against `references/raise-or-not.md` section 3:

```bash
python3 scripts/default_alive.py --cash 60000 --costs 16000 --revenue 6000 --growth 1500 --table
```

Use `--growth-pct` if revenue grows by a percentage. State which inputs came from the founder and which you assumed. Done when the decision file says "default alive" or "default dead", the month, and the plan B with its start date. Why this comes before any investor talk: a founder who knows they survive negotiates calmly, and one who does not needs the plan B more than the pitch.

### 3. Compare the sources

Load `references/raise-or-not.md` section 4 and `references/money-in-europe.md` sections 2 to 4 for the founder's country. Put the same project through the calculator:

```bash
python3 scripts/cookbook_tool.py run money-map amount=100000 cover=70 advance=0 rate=8 months=24 equity=15 exit=3000000
```

The values are an example. Take the support rate, the advance and the interest rate from the official page or a bank's offer.

Apply the fund test (three questions in `raise-or-not.md`). Done when each plausible source has a line: amount, what is given in return, when the cash arrives, why it fits or not. Open the act or page behind each source you name (linked in the reference, more in `references/official-sources.md`), note page and day, and read every rate, limit, end date and amount there. If a page does not open, leave the number out, give the link and mark the line unchecked.

### 4. Write the decision

Fill `assets/funding-decision-template.md` and save it as `startup/funding/funding-decision.md`. Lead with the answer: raise now, do not raise now, or raise later when a named proof exists. If the answer is not to raise, say it first, give the cheaper route and the date to look again, append to `startup/decisions.md`, and stop here unless the founder asks to go on. Do not continue into a round the evidence does not support because the founder hoped for one.

### 5. Size the round in three plans

Load `references/running-the-process.md` sections 1 to 3. Build plan A (no round), plan B (small) and plan C (large) in `assets/round-plan-template.md`, with costs from the founder's country, not US rules of thumb. For the share each plan sells, hand the numbers to `cap-table-and-terms`; do not estimate dilution in your head. Note the instrument and the paperwork for the company's country from `references/money-in-europe.md` section 6. Save as `startup/funding/round-plan.md`. Done when every line has a cost, a month and a result an outsider can check.

### 6. Build the investor list

Load `references/investor-list-and-outreach.md` section 1 and `references/money-in-europe.md` section 5 and 8. With web access, research names and record for each the page that shows cheque size, stage and a recent investment. Without it, give the founder the template and the places to look. Never add a name you cannot source. Save as `startup/funding/investor-list.csv`, then:

```bash
python3 scripts/investor_list.py startup/funding/investor-list.csv --ask 400000 --out startup/funding/investor-ranking.md
```

Done when at least 20 rows pass, each with evidence, and the founder has put their own chance estimate on every row. If fewer pass, say the list is not ready and what to research.

### 7. Write the first messages and the calendar

Load `references/investor-list-and-outreach.md` sections 2 to 5. Build each message with the tool and then tailor the "fit" sentence per investor:

```bash
python3 scripts/cookbook_tool.py run european-funds-and-angels person="..." company="..." does="..." proof="..." fit="..." ask="..."
```

Write the messages for wave 1 and one forwardable request for an introduction into `startup/funding/outreach.md`. Every claim in a message must be something the founder can show a document for. Add the calendar from `assets/round-plan-template.md` with stop conditions agreed in advance. Done when wave 1 can be sent today.

### 8. Prepare for the checks

Load `references/data-room-and-updates.md` sections 1 and 2. Fill `assets/data-room-checklist.md` from what exists in `startup/` and what the founder confirms; save as `startup/funding/data-room-checklist.md`. List the gaps an investor's lawyer will find, each with the skill that closes it. Done when every line is ready, dated as missing, or not applicable.

### 9. Run it and read the signals

During the round, on each return visit: update the list statuses, apply the rules in `references/running-the-process.md` sections 4 to 8 (what counts as progress, what counts as a no, when to stop), and write the monthly update from `assets/investor-update-template.md` into `startup/funding/updates/YYYY-MM.md`. When a written offer arrives, hand over to `cap-table-and-terms` and a lawyer before the founder answers. When a stop condition is met, say so.

### 10. Help and credits, when asked

For a request to a mentor or adviser, or for cloud credits, load `references/help-and-credits.md`:

```bash
python3 scripts/cookbook_tool.py run asking-for-help name="..." why="..." context="..." tried="..." question="..." me="..."
python3 scripts/cookbook_tool.py run cloud-credits answers=1,1,1,1
```

Open the programme's page before quoting any amount, validity or condition, and say when you read it. The reference holds none.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand; for the two scripts, do the arithmetic in a table and show it.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run do-you-need-funding answers=...` | Decision tree: which shortage this is |
| `python3 scripts/cookbook_tool.py run money-map amount=... cover=... advance=... rate=... months=... equity=... exit=...` | Grant, loan and investor compared on one project |
| `python3 scripts/cookbook_tool.py run european-funds-and-angels person=... company=... does=... proof=... fit=... ask=...` | First message to an investor |
| `python3 scripts/cookbook_tool.py run asking-for-help name=... why=... context=... tried=... question=... me=...` | One-question request to a mentor or adviser |
| `python3 scripts/cookbook_tool.py run cloud-credits answers=...` | Which credit programme to try first |
| `python3 scripts/default_alive.py --cash ... --costs ... --revenue ... --growth ...` | Break-even before the cash runs out, month by month |
| `python3 scripts/investor_list.py <csv> --ask ...` | Block weak rows, rank the rest, split into waves |

Always pass the founder's numbers and say which inputs were defaults. Cookbook tool ids used by this skill: `do-you-need-funding`, `money-map`, `european-funds-and-angels`, `asking-for-help`, `cloud-credits`. `python3 scripts/programmes.py --kind fund --region eu,<country>` lists funds from the cookbook catalogue: what each gives and takes in kind, how to reach it, what to check and the official page. It holds no amounts or dates.

## Output

All under `startup/funding/`:

- `funding-decision.md`: the answer first, the sentence test, the shortage, default alive or dead with inputs, sources compared, what would change the decision.
- `round-plan.md`: three plans, use of funds, instrument and paperwork for the country, calendar, stop conditions.
- `investor-list.csv` and `investor-ranking.md`: sourced rows, blocked rows with reasons, waves.
- `outreach.md`: wave 1 messages, a forwardable introduction request, follow-up dates.
- `data-room-checklist.md`: status per document and the gaps with the skill that closes each.
- `updates/YYYY-MM.md`: the monthly update.
- A dated entry in `startup/decisions.md` for every decision the founder takes.

## Quality bar

- Does the decision start with a plain answer, including "do not raise now" when that is what the evidence says?
- Is every number in the decision the founder's own, or marked as assumed?
- Is default alive or dead stated with the month and the inputs?
- Does every investor row have a link you or the founder opened, and no row a name you could not source?
- Does each message contain only claims the founder can document, and no invented interest from others?
- Are US figures (round sizes, monthly cost per engineer, dilution ranges) presented as reference points and not as European norms?
- Did you open the pages the plan depends on, and does every rule, rate, limit and amount carry the official link and the day you read it, with none taken from memory?
- Did you name the notary, register or relief steps for the company's country?
- Is there a plan A the founder could live with?
- Did you send the founder to a lawyer before anything is signed?

## When to bring in a specialist

- **Lawyer, before signing anything** (letter of intent, term sheet, convertible instrument, adviser contract with shares): bring the articles, the cap table, the round plan and the proposed terms. Ask about the form (notary, register), who must consent, and what an investor from another country changes.
- **Lawyer, before any public call for investors** (a post, a campaign, a platform): rules on public offers of shares differ by country. In Poland, shares of a sp. z o.o. may not be offered or promoted to an unspecified audience at all, and doing so is a crime (KSH Art. 182¹, 257¹, 595¹, 595²). A post such as "we are raising, message me" can fall under it: write to named people instead. Details by country are in `pitch-deck`.
- **Tax adviser:** investor reliefs (SEIS, EIS, INVEST and national schemes), tax on money received under a convertible instrument, grants combined with equity. Bring the instrument and the planned dates.
- **Accountant:** if the default-alive inputs are guesses. Bring bank statements for six months.
- **Insolvency lawyer, this week:** if the company cannot pay debts that are due. See `exit-or-shutdown`.

## Related skills

- `runway-and-unit-economics`: the numbers this skill starts from.
- `cap-table-and-terms`: dilution, convertible instruments by country, the term sheet.
- `pitch-deck`: the deck, the one-liner, the founder video, the hard questions.
- `grants-and-programmes`, `accelerator-selection`, `yc-application`: public money and programmes.
- `first-customers`: when the shortage is sales.
- `founders-agreement`, `ip-and-open-source`: gaps to close before diligence.
- `exit-or-shutdown`: when the money runs out first.
- `founder-wellbeing`: a round that fails is hard; so is one that drags.

## Sources

The full list is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing). The skill is built on these Japonics Startup Cookbook articles, where the same tools run in the browser:

- [Do you need funding at all](https://japonics.io/startups/cookbook/do-you-need-funding)
- [The money map](https://japonics.io/startups/cookbook/money-map)
- [Europe: early-stage funds and business angels](https://japonics.io/startups/cookbook/european-funds-and-angels)
- [Mentor, adviser, investor: how to ask for help](https://japonics.io/startups/cookbook/asking-for-help)
- [Cloud credits without an investor](https://japonics.io/startups/cookbook/cloud-credits)

Method: Paul Graham's essays "How to Raise Money", "How to Convince Investors" and "Default Alive or Default Dead?", and Y Combinator's "A Guide to Seed Fundraising" (Geoff Ralston) and Michael Seibel's posts on emailing investors, retold in our words and translated to Europe. They are one school of thought, written by investors about US companies. European rules come from Regulation (EU) 2020/1503, ESMA, GOV.UK and BAFA. Peer support: [Founders Dojo](https://japonics.io/startups/founders-dojo), run by Japonics.
