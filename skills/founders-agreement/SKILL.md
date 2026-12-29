---
name: founders-agreement
description: Leads co-founders through every decision a founders' agreement must settle (roles, equity split, vesting and cliff, rights to code, decisions, deadlock, time, pay, non-compete), runs the equity and vesting calculators, and produces a term sheet of agreed and open points and then a full draft founders' agreement in English or Polish with a complete co-founder exit clause (good, neutral and bad leaver, price, option, deadline, handover) for a lawyer to edit. Covers Poland, Germany, France, the Netherlands, Estonia, the United Kingdom and other countries. Use when founders say "how should we split equity", "we need a founders agreement", "draft our co-founder agreement", "what is vesting", "write the exit clause" or "what happens if one of us leaves". Not for finding a co-founder (use cofounder-search), a live dispute or a departure (use cofounder-conflict), an agreement with investors (use shareholders-agreement) or employee options (use employee-options).
license: MIT
metadata:
  author: Japonics
  version: "1.3.0"
  knowledge-date: "2026-12-27"
  stage: founders
---

# Founders' agreement

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founders leave with two documents. First a term sheet: what they agreed on fourteen points, in plain language, with the reason for the split, a vesting schedule in numbers and what is still open. Then, once the main points are settled, a full draft founders' agreement with its exit clause for a lawyer in the company's country to edit. The draft is not ready to sign. This skill does not write the articles of association: it lists what must go into them. No lawyer has reviewed the templates or the cookbook articles behind them, so every legal statement here is a starting point, and the output says so on its first page.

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

1. Read `startup/brief.md`, `startup/decisions.md` and everything in `startup/founders/` if they exist: trial terms, hard-question answers and a trial review from `cofounder-search` already answer part of what follows.
2. Find out who is in the conversation. If only one founder is present, say that the result will be a proposal from one side, mark every point as "position of [name]", and recommend that each founder goes through the worksheet alone before they meet.
3. Ask only what is missing, five questions at most, in one message:
   - Which country is the company in (or will be), and which legal form? Does it exist yet?
   - Who are the founders, what does each do, how many hours a week, and from when full time?
   - What has each put in so far, and what will each put in: cash, unpaid work, code, a domain, customers?
   - What already exists and on whose account or in whose name: code, domain, brand, designs, contracts?
   - Is there a split in mind already, an investor in sight, or a date by which this must be signed?
4. Stop and redirect if this is not the right skill: no joint work yet (use `cofounder-search` first, and say why), someone is leaving now or the founders are in an open dispute (use `cofounder-conflict`), or an investor's term sheet is on the table (use `cap-table-and-terms` and `shareholders-agreement`).

## Workflow

### 1. Frame the job

Tell the founders three things before any numbers:

- There are two documents with two jobs. The articles of association are filed with the company register and bind the company and anyone who joins. The founders' agreement is private and binds only those who sign. Some points must be in both to work, and which ones is the first question for the lawyer.
- The work has two stages. First a term sheet: a list of decisions, which nobody signs. Then a draft agreement, which a lawyer edits and only then the founders sign, in the form the law requires. A template from the internet usually assumes US law and US share types. In most European limited companies founders hold their shares from day one, so "vesting" only works if there is a legally valid way to take unearned shares back.
- The order matters: goals and roles first, then the split, then vesting and leaving, then everything else. Percentages argued before goals are argued twice.

Done when: the founders have confirmed the country, the legal form and that a lawyer will check and finish the draft.

### 2. Each founder answers alone

Copy `assets/founder-worksheet.md` once per founder. Each fills it in separately, without seeing the other's. If the agent is working with one founder at a time, keep the answers in separate files (`startup/founders/worksheet-<name>.md`) and do not reveal one to the other before both are done.

Then compare. The differences are the agenda. List them, largest first.

Done when: there is a short list of differences and both have seen it.

### 3. Roles, time and money first

Load `references/decisions.md`, sections 1 to 4. Settle who owns which area with the final say in it, hours now and the date for full time, what else each may work on, and pay: from when, how much, tied to what.

Y Combinator's partners put the division of areas first, because clear ownership is what makes disagreements manageable later. Write areas as responsibilities ("decides pricing and discounts"), not titles.

Done when: every area of the company has one name next to it and the time commitment has dates.

### 4. The split

Load `references/equity-split.md`. Then:

1. Run the contribution calculator with each founder's own numbers (see Tools). Run it once per founder's view if they disagree on hours or rates, and show both results side by side. It handles two people; for three or more, run it pairwise or use the method in the reference.
2. Put the calculator's result next to the two schools: Y Combinator's case for an equal or nearly equal split, and the evidence that practice is divided. Name the reasons YC considers poor grounds for an unequal split, and the ones that hold up.
3. Check the control thresholds for the country in `references/country-implementation.md` before settling on numbers like 60/40 or 70/30: the majority needed to change the articles decides who can block what.
4. Agree the split, round it, and write one sentence on why. Agree when it will be discussed again (for example when someone goes full time) and what happens to everyone's share when a team pool or a third founder arrives.

Say the uncomfortable thing where it applies: an equal split chosen to avoid the conversation is the weak kind; a split where one person contributes far more may mean the other is an early employee or adviser, not a co-founder.

Done when: `startup/founders/equity-split.md` holds the inputs, both calculator runs, the agreed numbers and the reason.

### 5. Vesting and leaving

Load `references/vesting-and-leavers.md`. Settle: period, cliff, start date and credit for time already worked, monthly or quarterly steps, what happens on a sale of the company, the closed list of good and bad leaver events, the price in each case, who may buy and by when.

Run the vesting calculator for each founder at two or three leaving dates (see Tools), and generate the full schedule with `scripts/vesting_schedule.py`. Founders agree to vesting more easily when they see the table for themselves and for the other person.

Then load `references/country-implementation.md` for the company's country and write the implementation note: which form a transfer of shares needs, whether the promise to transfer needs that form too, which mechanisms are used there, what the law says about minimum prices, and what is unsettled. Open each provision you cite and confirm the current text; read any duty or tax rate at the authority's page on the day. For a country not in the reference, write the three questions for the lawyer and nothing more.

Done when: the schedule is in `startup/founders/vesting-schedule.md`, the leaver table is closed (no "any other harmful act"), and the implementation note names the mechanism to ask the lawyer about.

### 6. The remaining decisions

Back to `references/decisions.md`, sections 7 to 14: transfer of rights and accounts, decisions that need everyone and the limit for solo spending, deadlock, confidentiality, non-compete and other work, bringing in new shareholders, selling the company (pre-emption, tag along, drag along with a minimum price), death, divorce and debts, and when the agreement is reviewed.

For each point give the question, the usual starting position, the common mistake and what differs by country. Do not let "we trust each other" close a point: write what they would want if they stopped trusting each other.

Done when: every point is marked agreed, open, or for the lawyer.

### 7. Write the term sheet

Run the cookbook builder for the one-page note (see Tools), then expand it into the full term sheet from `assets/founders-heads-of-terms.html`: put the founders' answers into `startup/founders/term-sheet.json` and export it (see Tools). The builder covers eight points; the template covers fourteen and adds the open points and the country note.

Check it twice. `document.py check` finds empty fields. `python3 scripts/check_term_sheet.py startup/founders/term-sheet.json` finds points without a status, stakes that do not add up to 100, a cliff longer than the vesting period, and open points without an owner or a date. The document has no signature block, and nobody signs it: it is input for the lawyer.

Done when: both checks pass or every remaining gap is listed under "Open points" with an owner and a date.

### 8. Draft the agreement

Go on when the points on equity, vesting and leaving are at least settled between the founders. If they are not, stop at the term sheet: a contract written over an open question hides it. If only one founder took part, say so in the reply and mark the draft as that founder's proposal.

Load `references/exit-clause-by-country.md` for the company's country. Then:

1. **Read the law on the day.** Open the acts named at the top of the country section, and any other through `references/official-sources.md`. Read the articles the exit clause, the form of signature and the non-compete rest on, and note article, page and day in `term-sheet.md` for the lawyer. If a text differs from the reference, the text decides.
2. **Start from the term sheet.** `python3 scripts/agreement_data.py start` copies the points marked agreed, leaves the rest empty and lists what has to be turned into a choice by hand. Use `founders-agreement.pl.html` for a company in Poland, under Polish law; `founders-agreement.html` for every other country.
3. **Set the situation.** `company_stage=planned` when the company does not exist yet: the agreement then has the duty to form it and to sign the option again after registration. `exists` makes the company a party. Check who may sign for it.
4. **Go through the exit clause aloud**, one case at a time: a founder falls ill, resigns after two years, is voted out, starts a competitor. For each read out the category, the price of unearned and earned shares, who buys and by when. Correct the choices until both would accept them for themselves.
5. **Choose the route** with the country reference: option or promise, power of attorney, mirror in the articles. Recommend the route the reference describes for the country and mark it for the lawyer.
6. **Fill the schedule** with `agreement_data.py schedule`, then run `agreement_data.py check --terms` and `document.py check`. Fix every contradiction. Take the points under "to look at" to the lawyer.
7. **Write out** a clean copy and, for the lawyer and the founders, a copy with notes.

**Form, by country of the company:**

| Country | Form of the agreement with an exit clause |
|---|---|
| pl | sp. z o.o.: signatures certified by a notary; PSA: writing for the whole, shares pass on entry in the register |
| de | recorded by a notary, annexes included |
| fr | writing; exclusion of a shareholder also in the articles |
| nl | writing; the shares pass by a notary's deed, the duty to offer and the power to transfer go into the articles |
| ee | writing for the promise; a notary for the transfer unless the articles waive it |
| uk | a deed |
| other | ask before drafting |

The draft carries signature lines and the stamp DRAFT. Do not remove the stamp, do not call it ready, and do not help to sign it before a lawyer is named as the reviewer. If someone says they have no money for a lawyer, still produce the draft, say plainly what can fail without review (the exit clause first), and suggest a fixed price for checking a finished draft.

Rights to code are transferred by a separate document: `ip-assignment.html` in `ip-and-open-source`, one for each founder. When an investor comes in, `shareholders-agreement` replaces this agreement in the points it names.

Done when: `startup/founders/founders-agreement.md` exists, both checks pass or the gaps are listed, the notes name what the lawyer decides, and the second signing after registration has a date if the company is planned.

### 9. Prepare the lawyer meeting

Load `references/lawyer-handover.md`. Produce the list of documents to bring, the questions in order, and what to ask about price and scope. Append the decisions to `startup/decisions.md` with the date and who decided.

Close by saying what is not done: nothing binds anyone until the lawyer's documents are signed in the required form. Until then, nobody should transfer shares, pay for them or promise them to a third person on the strength of the term sheet or the draft. Say plainly that a company lawyer in the company's country edits and checks the agreement and that a tax adviser checks the split, the buyback price and any duty before anything is signed or paid. This holds even when the founders agree on everything.

## Tools

Run from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show how-to-split-equity` | inputs of the contribution calculator and their defaults |
| `python3 scripts/cookbook_tool.py run how-to-split-equity months=24 hoursa=40 ratea=45 paya=0 casha=10000 hoursb=25 rateb=60 payb=0 cashb=0 weight=2` | each person's unpaid contribution (time at a market rate minus pay, plus cash times a weight) as a percentage |
| `python3 scripts/cookbook_tool.py run vesting stake=40 worked=14 period=48 cliff=12 exit=2000000` | what one person keeps and what is bought back at a leaving date |
| `python3 scripts/cookbook_tool.py run founders-agreement people="..." split="..." vesting="..." leaving="..." assets="..." decisions="..." deadlock="..." work="..."` | the one-page note with six questions for the lawyer |
| `python3 scripts/vesting_schedule.py --founder Ana:55 --founder Ben:45:6 --period 48 --cliff 12 --start 2027-02-01 --leave Ben:2028-04-01` | a schedule for all founders, with credit for months already worked and a leaver scenario |
| `python3 scripts/document.py start assets/founders-heads-of-terms.html startup/founders/term-sheet.json` | an empty data file with every field of the term sheet |
| `python3 scripts/document.py check assets/founders-heads-of-terms.html startup/founders/term-sheet.json` | empty fields and open decisions |
| `python3 scripts/check_term_sheet.py startup/founders/term-sheet.json` | statuses, stakes, vesting, open points |
| `python3 scripts/document.py render assets/founders-heads-of-terms.html startup/founders/term-sheet.json --out startup/founders/term-sheet --md` | the document for the lawyer |
| `python3 scripts/document.py render assets/founders-heads-of-terms.pl.html startup/founders/term-sheet.json --out startup/founders/term-sheet --md` | the same for a company in Poland, in Polish; use this template in `start` and `check` too |
| `python3 scripts/agreement_data.py start assets/founders-agreement.html startup/founders/term-sheet.json startup/founders/agreement.json` | the data file of the agreement, filled with the agreed points |
| `python3 scripts/agreement_data.py schedule startup/founders/agreement.json` | writes the table of earned shares |
| `python3 scripts/agreement_data.py check startup/founders/agreement.json --terms startup/founders/term-sheet.json` | contradictions in stakes, vesting, prices, deadlines and form, and differences from the term sheet |
| `python3 scripts/document.py check assets/founders-agreement.html startup/founders/agreement.json` | empty fields and open choices |
| `python3 scripts/document.py render assets/founders-agreement.html startup/founders/agreement.json --out startup/founders/founders-agreement --md` | the draft agreement; add `--notes` and another `--out` for the copy with explanations; use the `.pl.html` template for Poland |

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

Tool ids used: `how-to-split-equity`, `vesting`, `founders-agreement`. Pass the founders' own numbers and say which inputs were left at their defaults. The contribution calculator prices time and cash only: it does not price responsibility, contacts or who is harder to replace, and its result is a starting point for a conversation. Repeat any warning the tools print, and the need for a lawyer.

The three scripts `vesting_schedule.py`, `check_term_sheet.py` and `agreement_data.py` are this skill's own. They read and write local files only. `agreement_data.py` tests the terms against each other and against a few rules of form; it does not say whether they are fair or lawful. `vesting_schedule.py` uses the cookbook calculator's formula and counts whole months. `check_term_sheet.py` reads the data file, so it works in every language as long as the statuses start with agreed, open or for the lawyer (in Polish: uzgodnione, otwarte, dla prawnika). For a company in Poland use the Polish template, which adds `legal_form` (spzoo, psa, undecided) and the provisions of the commercial companies code. For a term sheet in another language, copy the template to `startup/founders/` and translate its text, not its keys. The filled example next to the template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

## Output

All files go in `startup/founders/`.

| File | Outline |
|---|---|
| `worksheet-<name>.md` | one founder's own answers, written alone |
| `equity-split.md` | inputs, calculator results (each founder's view), agreed split, the reason in one sentence, control thresholds for the country, review date, dilution rule |
| `vesting-schedule.md` | terms, the table per founder, two leaving scenarios, the leaver table with prices |
| `term-sheet.json`, `.md` | header note (not a contract, not reviewed), parties and company, fourteen numbered points each with status, country implementation note, open points with owner and date, questions for the lawyer, documents to bring |
| `agreement.json`, `founders-agreement.md` | the draft agreement: parties, company, roles, time, pay, shares, rights, vesting, the exit clause, confidentiality, competition, decisions, deadlock, transfers, death and family, investors, disputes, term; annexes with the schedule of earned shares, the inventory, the points for the articles and a joining declaration |
| `founders-agreement-notes.pdf` | the same with the reasons and fallback positions; internal |

In the reply: the largest open points, and that a company lawyer and a tax adviser must check before anyone signs, transfers or pays.

Append to `startup/decisions.md`: the split and its reason, the vesting terms, the choice of lawyer and the meeting date.

## Quality bar

- Does the first line of the term sheet say it is not a contract and has not been reviewed by a lawyer?
- Is there one written sentence giving the reason for the split, and do the stakes add up to 100?
- Were the calculators run with the founders' own numbers, with defaults named?
- Does vesting have a period, a cliff, a start date, a rule for time already worked and a rule for a sale of the company?
- Is the leaver list closed, with a price for each case and no "one euro for everything" stated as safe?
- Does the country note give the form a share transfer needs and say what is unsettled or unknown?
- Does every provision the result depends on carry the official page and the day it was read, or the word "unchecked" with a link?
- Is every one of the fourteen points marked agreed, open or for the lawyer?
- Are US terms (83(b), common stock, repurchase at par by the company) absent unless the company is in fact American?
- Are rights to existing code, the domain and the brand listed with their current holder?
- If only one founder took part, does every point say whose position it is?
- Does the draft agreement have a price for unearned and earned shares in all three categories, one route to get the shares, and an end date later than the last vesting month plus the buying time?
- Do the scripts report no contradiction, and is the schedule in the annex the one the terms give?
- Does the reply name the form of signature for the country and say what fails without it?
- Is a founder who may be an employee named, with the question of pay for a non-compete?
- Does the draft still carry its stamp, with nobody entered as reviewer?

## When to bring in a specialist

- **Company lawyer in the company's country, always**, before anything is signed. One who has drafted founders' agreements for startups there. Bring the term sheet, the articles (or the draft), the list of accounts and domains, contracts with designers and developers, and the trial terms. Ask for a fixed price for the whole job: founders' agreement, changes to the articles, transfer of rights.
- **Notary:** where the country requires one for share transfers or for the promise to transfer (Germany, the Netherlands, Estonia, Poland for certified signatures). Ask the lawyer who books it.
- **Tax adviser:** before agreeing a buyback price below market value, before one founder holds shares through a personal holding company, when founders live in different countries, and when shares are granted for work.
- **Family-law question:** where a founder is married and the shares may be joint property. Ask the lawyer what happens on divorce or death and whether the articles can limit who may become a shareholder.
- **Employment lawyer:** when a founder will also be an employee or managing director with a contract, for the non-compete and its compensation.

## Related skills

- `cofounder-search`: before this, if the founders have not yet worked together on something hard.
- `cofounder-conflict`: a live dispute, or a founder who is leaving now.
- `company-formation`: choosing the legal form and registering the company; some forms make vesting much easier.
- `ip-and-open-source`: the transfer of rights to code, designs and brand in detail.
- `shareholders-agreement`: the agreement with investors, which later replaces this one.
- `cap-table-and-terms`: the share table, dilution, and investors' terms.
- `employee-options`: options and equity for employees.
- `company-documents`: which other documents the company needs, and when.
- `startup-taxes-europe`: tax on shares, buybacks and founders' pay.
- `specialist-review`: finds and briefs the lawyer who checks and finishes the draft.

## Sources

Method and sources are in `references/sources.md` (cookbook sources) and `sources.extra.json` (pages opened while writing this skill). The skill is built on three articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same calculators and the note builder run in the browser. They are general information; the lawyer applies the law:

- [A founders' agreement without surprises](https://japonics.io/startups/cookbook/founders-agreement)
- [How to split equity](https://japonics.io/startups/cookbook/how-to-split-equity)
- [Vesting and leaver clauses](https://japonics.io/startups/cookbook/vesting)

Y Combinator's method is used in our own words and marked as opinion: Michael Seibel's "How to Split Equity Among Co-Founders" (2015) and his Startup School talk on co-founder equity mistakes, Paul Graham's essays, and the YC podcast with Amy Buechler and Michael Seibel on equity conversations. They describe US companies with US share mechanics. The references say what changes under European company law, citing the statutes for each country.
