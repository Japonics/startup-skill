---
name: cofounder-conflict
description: Takes a founder calmly through a conflict with a co-founder and, if it comes to that, a founder's departure. Puts facts in a dated timeline, names the kind of dispute, prepares one hard conversation, records the rule agreed, plans mediation and the way out of a deadlock, and for a departure produces separation terms, a draft founder exit agreement in English or Polish for a lawyer to edit, a handover register, filing deadlines by country and messages. Use when a founder says "my co-founder and I keep fighting", "we cannot agree and the company is stuck", "my co-founder stopped pulling their weight", "my co-founder is leaving, what now", "draft the exit agreement", "I want to leave my startup" or "we are 50/50 and deadlocked". Not for writing the founders' agreement before a dispute (use founders-agreement), choosing a co-founder (use cofounder-search), closing or selling the company (use exit-or-shutdown). Never a substitute for a lawyer once shares, money or access are contested.
license: MIT
metadata:
  author: Japonics
  version: "1.3.0"
  knowledge-date: "2026-12-27"
  stage: founders
---

# Co-founder conflict and departure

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

The founder leaves with a dated timeline of what happened, a written plan for one conversation, the rule that came out of it, and, if someone is leaving, separation terms, a draft exit agreement for a lawyer, a handover register and a list of filings with dates. This skill hears one side. It does not judge the person who is not in the room, does not write threats or legal letters, and does not tell anyone to lock a co-founder out. The cookbook articles behind it have not yet been reviewed by a lawyer.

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

1. **Safety first.** If the founder mentions violence, threats, stalking, money disappearing from the company, forged signatures, or being locked out of the bank or the accounts: stop the workflow. Say that paper exercises do not help here, that their safety comes first, and that they should see a lawyer the same day (and the police where there is a threat or a crime). If the founder speaks of harming themselves or of not being able to go on, tell them to contact a doctor or the local emergency number now, and stay with that before anything else.
2. Read `startup/brief.md`, `startup/decisions.md` and `startup/founders/` if they exist. A term sheet or founders' agreement there may already hold the rule for this dispute, the deadlock ladder and the leaver terms. If the founder has the signed agreement and the articles, ask them to open them: the answer to "who decides" is often written down.
3. Work out which situation this is:
   - **A. Tension:** recurring arguments, resentment, a co-founder who seems to have checked out. Steps 1 to 5.
   - **B. Deadlock:** a decision is blocked and the company is waiting. Steps 1 to 6.
   - **C. Departure:** someone has said they are leaving, or the founders have decided to part. Step 1, then 7 and 8.
   - **D. The founder is the one leaving.** Step 1, then 7 and 8 from the leaver's side.
4. Ask only what is missing, five questions at most, in one message:
   - What was the last event? One event, with the date.
   - Which country is the company in, what legal form, and how are the shares split?
   - Is anything written down: articles, founders' agreement, vesting, who decides what?
   - What roles does each of you hold: board member or director, shareholder, the person doing the work?
   - What do you want to be true in three months: working together under clearer rules, or apart?
5. Tell the founder once, early: "I am hearing one side. I will help you describe what can be seen and prepare what you will say. I cannot tell you what your co-founder thinks or intends."
6. The files this skill writes describe a named person in a dispute. Keep them in a private place, not in a shared repository or drive, and use first names or initials. Say this when the first file is written.

## Workflow

### 1. Separate facts from stories

Copy `assets/timeline.md` and fill it in with the founder. Each row: the date, what happened in words a camera could confirm, the effect on the company, and in a separate column the founder's reading of it. "He gave a 30% discount on Monday without telling me" is a fact. "He does whatever he wants" is a story.

Load `references/diagnose.md`. It explains why this split matters and how to ask for it without sounding like doubt.

Done when: the timeline has at least three dated facts, each story has been moved to its own column, and the founder has marked which facts the co-founder would agree with.

### 2. Name the kind of dispute

Using `references/diagnose.md`, classify the dispute with the founder:

- **About the task** (what to build, whom to sell to): normal, to be had in the open.
- **About the person** ("you never listen"): harmful, to be stopped.
- **About the rules** (who may decide, who signed what): harmful, and the easiest to fix, because a missing agreement often looks like bad character.

Check three more things from the reference: the four behaviours that predict a break (attacking character, contempt, defensiveness, withdrawal), in the founder's own conduct as well; exhaustion or trouble at home presenting as conflict; and whether the two want different things from the company, which no conversation technique repairs.

Say the uncomfortable thing if the timeline shows it: the founder's own part, or that the dispute is really about a goal the two do not share.

Done when: the founder can say in one sentence what the dispute is about and what kind it is.

### 3. Prepare one conversation

Load `references/conversation.md`. Then run the cookbook builder with the founder's words (see Tools): one event, its effect, the founder's own part, one question, one proposed rule. The builder produces the invitation and the plan.

Improve the draft with the reference: the event as an observation, the effect without blame, a question that is a real question, a proposal that is a rule both could follow. One topic only. Other grievances go on a list for later.

Rehearse: ask the founder what the co-founder is likely to say, and prepare a calm reply to the hardest version. Do not script the other person's answers as if they were known.

Done when: `startup/founders/conflict/conversation-plan.md` exists, the invitation is ready to send, and a time within a week is proposed.

### 4. After the conversation: write the rule

Ask what happened. Then write `startup/founders/conflict/agreed-rule.md`: who decides, from when, and the date they will check whether it works. The founder sends it to the co-founder the same day and asks for a one-line confirmation.

If the rule changes something in the founders' agreement or the articles (roles, spending limits, who signs), say that it needs to go there too, and hand over to `founders-agreement`.

Append the decision to `startup/decisions.md`.

Done when: the rule is written and sent, or the founder reports that no rule was reached, in which case go to step 6.

### 5. Prevent the next one

From `references/conversation.md`, set up two habits and put dates on them:

- A regular check-in on the relationship itself, short and frequent, with the four topics from Y Combinator's Kevin Hale: goals, roles, performance, and how feedback is given.
- The quarterly six-question exercise from the cookbook: each answers alone, they swap, they talk only about the differences.

Suggest outside support where it fits. Michael Seibel has said that his coaches were mostly other founders a little ahead of or behind him. A peer group does that job: [Founders Dojo](https://japonics.io/startups/founders-dojo), which Japonics runs (so this skill has an interest in naming it), a local founder circle, or a coach. Circles without competitors make it possible to speak openly.

Done when: both dates are in the calendar and written in the rule file.

### 6. When talking is not enough

Load `references/escalation-and-mediation.md`. Build `startup/founders/conflict/escalation-plan.md` as a ladder with dates:

1. A pause on this one matter, with the company running on existing rules.
2. Someone from outside whom both accept: a mediator or an adviser, not a mutual friend.
3. The rule from the contract: the owner of the area decides, or a casting vote where the law and the articles allow it.
4. Parting: one side buys the other out at a valuation method agreed in advance or now.

The reference explains how mediation works in the EU (Directive 2008/52/EC), how to find a mediator, why a court is a weak fallback at 50/50, and what each country's law offers.

Before step 3 or 4 of the ladder the founder sees a lawyer. Prepare what to bring.

Done when: the ladder has a date for each step and the founder knows which step is next.

### 7. If someone leaves

Load `references/departure.md` and `references/country-filings.md`.

1. Separate the three roles: board member, shareholder, person doing the work. Each ends separately, and forgetting one leaves a signature, a vote or a password behind. Ask which roles end and when.
2. Run the exit checklist (see Tools) and mark what is done. The order matters: a second administrator on every account comes before anyone loses access.
3. Work out the shares. If there is vesting, compute what was earned (the `founders-agreement` skill has the calculator). If nothing was written, say so plainly: the leaver owns their shares, and everything from here is a negotiation.
4. Fill in `assets/separation-heads.html`, or `separation-heads.pl.html` for a company in Poland (see Tools), with what the two sides have agreed and what is open. It is a list, not a contract, it has no signature block, and it transfers no shares.
5. Copy `assets/handover-register.md`: every task, customer, account and secret, with the new owner and the date.
6. Run `scripts/exit_deadlines.py` for the country to get the filing dates, open the provision or page printed next to each, confirm the period in the text that applies today, and write the page and the day into `filings.md`. Do the same for the articles behind the form of the share transfer and the ban on competition; other official pages are in `references/official-sources.md`. If a page does not open, write "unchecked" with the link.
7. Draft the messages from `references/departure.md`: to the team (joint, the same day), to customers (short, who looks after them now), and the public line if one is needed. Write "on good terms" only if it is true.
8. When the main points are agreed, draft the exit agreement from `assets/founder-exit-agreement.html` (company in Poland: `founder-exit-agreement.pl.html`, under Polish law). It covers the roles that end, the sale of shares and payment, kept shares, money, guarantees, rights to the work, handover, confidentiality and competition, what is said, the settlement of claims, tax and what happens if someone does not do their part; the resignation letter and the messages are annexes. Take the facts from `separation-terms.json`. Run `scripts/check_exit.py`: shares sold and kept must add up, and the leaver may not sign for the company. Leave open points empty: do not settle them in the draft.

Do not draft the exit agreement when a point about shares, price or claims is contested, or when safety is an issue (see "Before you start"). A lawyer takes over there. The settlement of claims cannot be undone: tell both sides to have it read by their own lawyer.

**Form of the exit agreement:** pl notarised signatures for an sp. z o.o.; de notary, for the promise too; nl deed before a Dutch notary for the shares; ee notary for the disposal unless the articles waive it; fr writing plus the company's records and the tax office; uk a deed and a stock transfer form; other: ask first. Details are in `references/country-filings.md`.

If the founder is the leaver, use the leaver's section of the reference: written confirmation of resignation, the register entry, personal guarantees and loans, and taking no copies of customer data or code.

Done when: the separation terms, the handover register, the filings list and, if the terms are agreed, the draft exit agreement exist, each open item has an owner and a date, and a lawyer's appointment is booked. Tell the founder plainly: a company lawyer checks the separation terms, exit agreement, resignation and filings, and a tax adviser the buyback price and any payment, before anyone signs, files or pays.

### 8. Close

Append the outcome to `startup/decisions.md`. Update `startup/brief.md` (team, roles). Hand over to `cap-table-and-terms` for the share table and to `founders-agreement` if the remaining founders need new terms. Ask the founder how they are, and point to `founder-wellbeing` if the answer is "not well".

## Tools

Run from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show co-founder-conflict` | the six fields of the conversation builder |
| `python3 scripts/cookbook_tool.py run co-founder-conflict name="..." event="..." effect="..." part="..." question="..." proposal="..."` | the invitation and the plan for the conversation |
| `python3 scripts/cookbook_tool.py show when-a-founder-leaves` | the thirteen items of the exit checklist in order |
| `python3 scripts/cookbook_tool.py run when-a-founder-leaves done=1,3` | the checklist with finished items ticked |
| `python3 scripts/exit_deadlines.py --country uk --board 2027-01-15 --shares 2027-02-01` | filing dates after a board change and a share transfer, with the provision for each |

The heads of terms for a departure:

```bash
python3 scripts/document.py start assets/separation-heads.html startup/founders/conflict/separation-terms.json     # empty data file with every field
python3 scripts/document.py check assets/separation-heads.html startup/founders/conflict/separation-terms.json     # what is missing
python3 scripts/document.py render assets/separation-heads.html startup/founders/conflict/separation-terms.json --out startup/founders/conflict/separation-terms --md
```

For a company in Poland use `assets/separation-heads.pl.html` in the three commands. The keys are the same, so one data file fits both.

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

The exit agreement, with the same three commands and its own check:

```bash
python3 scripts/document.py start assets/founder-exit-agreement.html startup/founders/conflict/exit-agreement.json
python3 scripts/document.py check assets/founder-exit-agreement.html startup/founders/conflict/exit-agreement.json
python3 scripts/check_exit.py startup/founders/conflict/exit-agreement.json     # shares, buyers, signatures, payment and release
python3 scripts/document.py render assets/founder-exit-agreement.html startup/founders/conflict/exit-agreement.json --out startup/founders/conflict/exit-agreement --md
```

The filled example next to each template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

Tool ids used: `co-founder-conflict`, `when-a-founder-leaves`. Use the founder's own words in the builder and a first name only. `exit_deadlines.py` is this skill's own script: it holds the deadlines from `references/country-filings.md`, does date arithmetic (for the Polish beneficial-owner register without Saturdays and public holidays) and prints the provision to confirm. It holds no duty rates or fees. It reads and sends nothing.

## Output

All files go in `startup/founders/conflict/`. They are private.

| File | Outline |
|---|---|
| `timeline.md` | dated facts, effects, the founder's reading, what the co-founder would agree with, documents that show it |
| `conversation-plan.md` | the invitation, the event, the effect, my part, the question, the proposal, likely replies, what we write down at the end |
| `agreed-rule.md` | who decides, from when, the check date, check-in and quarterly dates |
| `escalation-plan.md` | the four steps with dates, the outside person, what goes to the lawyer |
| `separation-terms.json`, `.md` | roles ending and dates, shares earned and bought back, price and payment, rights and accounts, votes of shares kept, guarantees, confidentiality, what is said publicly, open points |
| `exit-agreement.json`, `.md` | the draft contract for the lawyer, stamped DRAFT, with resignation letter, handover and agreed messages as annexes |
| `handover-register.md` | tasks, customers, accounts and secrets with new owner and date |
| `filings.md` | the filing dates from the script, each checked against the register's page |
| `messages.md` | the notes to team and customers |

In the reply for a departure or a deadlock: the next step, and which lawyer and tax adviser must check what first. `separation-terms`, `exit-agreement` and `filings.md` keep their draft marking until the founder names who reviewed them and when.

## Quality bar

- Does the timeline keep facts and readings in separate columns, with dates?
- Is the dispute named as task, person or rules, and is the founder's own part written down?
- Does the conversation plan cover one event only, with a real question and a rule as the proposal?
- Is there nothing in any draft that judges the absent person's character or motives?
- Does the rule say who decides, from when, and when it is checked?
- For a departure: are the three roles treated separately, and does access change hands before it is removed?
- Does the exit agreement count shares correctly, pay before claims are given up, and name someone other than the leaver to sign for the company?
- Are guarantees, the rights to the work and the form of signature settled in it, or listed as open?
- Is every deadline given with its country and provision, and with the official page and the day it was read, or the word "unchecked" with a link?
- Does every statement about what a court would do carry "ask a lawyer"?
- Were the files marked private and kept free of customers' personal data?
- If the facts say the founders want different companies, was that said first?

## When to bring in a specialist

- **Lawyer, the same day:** threats, missing money, forged or unauthorised signatures, a co-founder blocking the bank, the accounts or decisions, or a letter from the other side's lawyer.
- **Lawyer, before acting:** before cutting anyone's access, removing a director, using a buyback right (the window can be short), signing the exit agreement, or when the leaver holds rights to the code. Bring the articles, the founders' agreement, a register extract, the timeline, the list of accounts and the messages about leaving.
- **Mediator:** when two conversations have not produced a rule and both still want the company to survive. See the reference for how to choose one.
- **Tax adviser:** before agreeing the price and form of a share buyback or a leaving payment.
- **Notary:** where a share transfer needs one (see `references/country-filings.md`).
- **Doctor or therapist:** when sleep, health or mood have been affected for weeks. A dispute between founders is a heavy load, and treating it is not weakness.
- **The founder's own lawyer:** when the founder is the leaver or the minority. The company's lawyer acts for the company.

## Related skills

- `founders-agreement`: writing down roles, vesting, leaver terms and the deadlock rule, before or after a dispute, as a term sheet and a draft contract.
- `cofounder-search`: choosing and testing a co-founder.
- `cap-table-and-terms`: the share table after a buyback.
- `shareholders-agreement`: when investors are parties; their consent may be needed for a departure.
- `employment-documents`: ending the employment contract of a founder who is an employee.
- `ip-and-open-source`: transfer of rights to code from a leaver.
- `domain-and-email`: moving accounts and domains to the company.
- `exit-or-shutdown`: when the outcome is selling or closing the company.
- `founder-wellbeing`: the founder's own health through this.

## Sources

Method and sources are in `references/sources.md` (cookbook sources) and `sources.extra.json` (pages opened while writing this skill). The skill is built on two articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the conversation builder and the exit checklist run in the browser. They are general information; a lawyer applies the law to the case:

- [Co-founder conflict](https://japonics.io/startups/cookbook/co-founder-conflict)
- [A founder leaves](https://japonics.io/startups/cookbook/when-a-founder-leaves)

Method comes from Y Combinator's Startup School talk "How to Work Together" by Kevin Hale (2019), the YC podcast with Amy Buechler and Michael Seibel on hard conversations (2019), Seibel's advice on dividing responsibilities (2016) and Paul Graham's essay on founder disputes (2006), all in our own words and marked as opinion, and from the meta-analysis of team conflict by de Wit, Greer and Jehn (2012). The law on registers, share transfers and mediation is cited from the statutes and official portals of each country and the EU. Peer support for founders across Europe: [Founders Dojo](https://japonics.io/startups/founders-dojo).
