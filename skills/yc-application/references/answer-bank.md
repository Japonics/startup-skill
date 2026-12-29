# The answer bank

Accelerators, fellowships, contests and grants ask for the same facts in different words. A founder who writes from scratch each time loses evenings, and the versions start to disagree. The answer bank is one dated file holding the current, true version of every fact and every standard answer. The YC application is written from it, and so is everything after.

Method from the Startup Cookbook article "An answer bank for applications" and the YC sources in `writing-the-application.md`. Programme rules change: read them on the programme's page each time.

## Contents

1. What goes in
2. Building it
3. Rules that keep it true
4. Reusing it: what each kind of programme asks
5. Language
6. AI rules by programme
7. The folder next to it
8. Keeping it current

## 1. What goes in

`assets/answer-bank.md` is the template. Its blocks:

| Block | Content | Lengths |
|---|---|---|
| What we do | The description from `writing-the-application.md` section 4 | Very short (a few words), one sentence, 50 words, 150 words |
| Problem | Who has it, how often, what it costs them, and the proof | 2 sentences, 100 words |
| Customer today | What they use now, named | 2 sentences |
| Insight | The one thing the founders know that others miss | 1 to 2 sentences |
| Why now | What changed, with a date and a source | 1 to 2 sentences |
| Progress | Every number with unit, date and source | A table, then 2 sentences |
| Team | One achievement per founder, who builds, how they met, full time since when | 1 to 2 sentences each |
| Competition | Names, and what the founders see differently | 3 sentences |
| Revenue model and price | One model, the price, who pays | 2 sentences |
| Market | Count from the bottom, with the source of the count | 2 sentences |
| Use of money | Amount, what it pays for, how long it lasts | 3 lines |
| Risk | The biggest obstacle and the plan | 2 sentences |
| Other ideas | One to three | 1 sentence each |
| Legal facts | Company form, country, register number, shareholders and percentages, vesting, money raised, grants and their conditions, who owns the code | A list |
| Change log | What changed in the bank and when | Dated lines |

## 2. Building it

1. Read `startup/brief.md` and anything in `startup/` from `positioning`, `customer-interviews`, `metrics-and-pmf`, `runway-and-unit-economics`, `cap-table-and-terms` and `pitch-deck`. Take facts from there. Do not ask again.
2. Run the cookbook builder with the founder's raw answers to get the first skeleton:

   ```bash
   python3 scripts/cookbook_tool.py run application-answer-bank what="..." problem="..." insight="..." progress="..." team="..." rivals="..." money="..." risk="..." --out bank-skeleton.txt
   ```

   Fields left empty are listed as missing. An empty field is a finding: it shows what the founder does not know yet.
3. Copy `assets/answer-bank.md` to `startup/funding/answer-bank.md` and fill it from the skeleton.
4. For each block ask the follow-up a reader would ask, and add the answer.
5. Write the three lengths of the description. The first sentence is the same in each.
6. Fill the numbers table. For every figure: value, unit, date, where it comes from.

## 3. Rules that keep it true

- **One value per fact.** If the pitch deck says 14 customers and the bank says 11, one is wrong. Fix it at the source and note it in the change log.
- **Every number has a date and a source.** "40 accounts" is out of date in a month. "40 accounts, 11 active in the week of [date], from the analytics dashboard" stays true.
- **Legal facts match the register.** Shares in an application that differ from the company register come out when documents are checked.
- **Known, assumed, unknown.** Mark market counts and forecasts as assumed and say what they rest on.
- **Nothing confidential.** No customer names without consent. No personal data. Nothing that would hurt if a form leaked.
- **Old numbers are deleted, not kept beside the new.** Otherwise someone sends the wrong one. The change log keeps the history.

## 4. Reusing it: what each kind of programme asks

Copy the block, then adapt it to the question. Pasting a market answer into a team field ends an application.

| Kind | What it weighs most | What to add to the bank's answer | What to remove |
|---|---|---|---|
| Y Combinator | Clear description, founders, progress per unit of time | Other ideas, the odd question, the one-minute video | Anything that sounds like marketing |
| Other equity accelerators (Techstars, a16z speedrun, Antler, Entrepreneurs First, Startup Wise Guys and similar) | Team and fit with the programme's theme or city | Why this programme, in one true sentence. Whether the team can relocate | YC-specific answers |
| Fellowships | The person | The founder's own story. See `us-fellowships.md` | Company detail beyond a sentence |
| Seed funds and angels | Market, progress, the round | The amount, the terms sought, use of money. A deck. See `pitch-deck` and `fundraising-strategy` | The odd question |
| Public grants (national agencies, EU programmes) | Fit with the call's criteria, the work plan, the budget, public benefit | The call's own vocabulary, milestones, costs, public-aid declarations. See `grants-and-programmes` | Informal tone. Claims without evidence |
| Contests and pitch events | A short story and a demo | A one-minute spoken version | Detail |

Two differences surprise founders who learnt on YC's form:

- **Grant assessors score against published criteria.** A YC answer is short and plain. A grant answer must visibly address each criterion in the call's terms, and length is expected. The facts are the same. The arrangement is not.
- **European programmes ask about public aid already received.** Keep a list of every grant, subsidised service and public loan with date, body and amount. Much of it counts under the de minimis rule, which caps the total per company, per Member State, over any three years ([Regulation (EU) 2023/2831](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2831), Art. 3(2): read the current ceiling there), and bodies ask for a declaration.

The cookbook notes the shape of one large EU application as an example of reuse: the short application to the EIC Accelerator combines a written form, a slide deck and a video. Read the current limits in the work programme or on the [EIC page](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en).

## 5. Language

- YC and the US fellowships: English only.
- EU programmes and many funds: English.
- National grants: the national language, almost always.
- Keep the bank in the language the founders think in, plus English. Translate each block once, have it read by someone who uses that language at work, and store both.
- British or American spelling is a matter of consistency. For YC and US programmes use American spelling and dollar figures beside euro where money is asked for. For European programmes keep euro.

## 6. AI rules by programme

Read the programme's rules before using any tool on the text. The table says what kind of rule to expect. Confirm each on the page.

| Programme | Rule | Source |
|---|---|---|
| Emergent Ventures | Tests all submissions and rejects those using AI for anything beyond proofreading | [Mercatus Center](https://www.mercatus.org/emergent-ventures) |
| a16z speedrun | Video recorded by the founders, not with a generated voice | [speedrun FAQ](https://speedrun.a16z.com/faq) |
| NLnet | Forbids generative AI in writing the proposal and in answering reviewers, translation and shortening included; the founder writes alone. Read the current policy first | [NLnet policy](https://nlnet.nl/foundation/policies/generativeAI/2.0/), [form](https://nlnet.nl/propose/) |
| Y Combinator | The pages read state no rule. Its partners' advice is that the text must be the founders' own plain words | `writing-the-application.md` |

The practice that is safe everywhere: you ask, the founder answers, you point at what is unclear, the founder rewrites. You may correct grammar where the rules allow proofreading. You never supply facts.

## 7. The folder next to it

Programmes ask for the same attachments. Keep them in `startup/funding/documents/` or note where they live:

- the deck as a PDF, and a separate short product demo;
- the one-minute founder video and its bullet points;
- a register extract, the articles of association and the current cap table;
- the founders' agreement and every assignment of rights to code and brand;
- the latest accounts or a simple sheet of income and costs;
- for public programmes: the list of public aid received, SME status declaration, and for EU programmes the organisation's participant number.

## 8. Keeping it current

Twenty minutes on the first working day of each month:

1. Update the numbers table from the sources.
2. Delete numbers that are now old.
3. Add a line to the change log.
4. Reread the one-sentence description. If the product changed, the sentence changes first.
5. After every interview or rejection, add the questions that were asked and any reason given.
