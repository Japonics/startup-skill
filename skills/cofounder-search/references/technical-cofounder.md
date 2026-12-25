# The technical co-founder question for a non-technical founder

Load at step 2 when the missing skill is building the product, and at step 6 for the scorecard. Written in December 2026.

## Contents

1. Does this company need one
2. What Y Combinator says, and what it rests on
3. What a non-technical founder has to bring
4. Judging someone without reading code
5. Before the first line of code
6. Offers to refuse or reshape
7. A worked example (made up)

## 1. Does this company need one

| Situation | A better way to start | A technical co-founder later? |
|---|---|---|
| Nobody has paid or committed yet | a service done by hand, no code | decide after the first paying customers |
| The product is forms, records and a simple process | no-code or an AI app builder | only if it outgrows the tool |
| The scope is known and closed, and there is a budget | a contractor or software house with rights transferred in writing | maybe never |
| Technology is what customers pay for, and it will change every week for years | a technical co-founder | yes, now |
| The founder wants venture funding for a technology company | a technical co-founder, or a first engineer with a real stake | investors will ask who builds it |

Japonics is a software house and so has an interest in the third row. Treat that row with the same suspicion as any seller's advice. The full choice between building routes is in `mvp-scope`.

Two questions settle most cases:

1. In a year, will the product still be changing every week because of what customers say? If yes, renting the skill gets expensive and slow.
2. If the builder disappeared tomorrow, would the company stop? If yes, that person needs a reason to stay for years. That is what a stake with vesting is for.

## 2. What Y Combinator says, and what it rests on

- Dalton Caldwell, a YC partner, wrote on 30 November 2023 that across the thousands of companies YC has funded, those without a technical co-founder do worse, and that no-code tools, part-time consultants and development shops are the usual counter-arguments he does not accept. The post gives no figures and no definition of "worse"; the reasoning is in a video. It is the view of an investor in venture-funded technology companies, drawn from companies that investor selected.
- YC's FAQ says the founding team should be able to build the product themselves, which for most businesses means a technical co-founder, and that a non-technical idea alone is not enough to be funded.
- Paul Graham (2005): at least one founder should be technical, because business people who hire programmers later cannot tell good from bad.

What to tell the founder: for a technology company that will raise venture money, this is the market's expectation, and it applies in Europe as well. For a shop, a service business or a tool with a narrow fixed scope, it is one opinion, and the table above matters more.

## 3. What a non-technical founder has to bring

An idea is not an offer. In YC's 2021 matching data, 80% of non-engineers were looking for an engineer while 74% of engineers were looking for someone in sales and marketing. Good engineers hear many pitches. The ones worth having ask what the founder has done.

Evidence that counts, strongest first:

1. Money: a payment, a signed order, a paid pilot.
2. Commitments: letters of intent, a waiting list with real names, people who gave time.
3. Conversations: ten or more, with notes, showing a repeated problem and what it costs.
4. Access: the founder works in the industry and can reach buyers a developer cannot.
5. Money or time to cover the first months.

Not evidence: a slide deck, a logo, a domain, a non-disclosure agreement to sign before talking. Asking for a non-disclosure agreement before the first conversation tells an experienced engineer that the founder thinks the idea is the valuable part.

If the founder has none of the first three, say so and send them to `customer-interviews` first. Two weeks of conversations change every later step.

## 4. Judging someone without reading code

Do not pretend to review code. Review the way of working during the trial.

Signals that can be seen:

| Good sign | Bad sign |
|---|---|
| proposes a smaller version than asked for | wants to build the full platform first |
| asks about the customer before the technology | starts with which framework to use |
| explains choices in plain words, including cost | "you would not understand" |
| shows something working every week | long silence, then a big reveal |
| reports delays before the deadline | the founder finds out on the day |
| gives the founder access to everything | holds the accounts personally |
| talks to a customer without being pushed | "that is your job" |
| can disagree and then accept a decision | sulks or steamrolls |

The cookbook scorecard turns these into nine statements scored yes, partly or no (see Tools in SKILL.md). Fill it in after the trial, not from the first meeting.

**The outside check.** Pay an independent, experienced developer for two hours at the end of the trial. Three questions:

1. Could someone else take this over without the author?
2. What is unsafe (secrets in the code, no backups, personal data handled carelessly)?
3. What is overbuilt for a product with no customers yet?

Find the reviewer through someone the founder trusts, not through the candidate. Tell the candidate in advance: a good one will welcome it.

**AI coding tools.** A candidate who builds fast with AI assistants is not a worse candidate. The questions stay the same: do they understand what was built, can someone else maintain it, and is it safe.

## 5. Before the first line of code

The full clause list is in `trial-project.md`. For a technical trial four points come first:

1. **Ownership in writing.** The author of a program is the person who wrote it (Directive 2009/24/EC, Art. 2(1)); the employer rule does not cover a co-founder (Art. 2(3)). A message saying "sure, it is yours" is not a transfer.
2. **Accounts.** Repository, domain, hosting and any paid service in the name of the agreed owner, with two administrators from day one.
3. **Pay for the trial.** A sum, expenses only, or nothing: written down.
4. **Afterwards.** The decision date and what happens to the code if either walks away.

Ask about what the candidate brings with them: code from earlier projects, an employer's tools, open-source components with licences that restrict commercial use.

## 6. Offers to refuse or reshape

| Offer | Problem | Reshape as |
|---|---|---|
| "I will build it for equity, after hours" | without vesting, one evening a week earns the same as full time | a trial first; then a stake that vests with time worked, with a date for full time |
| "Make me CTO" | a title before the work; a great developer may not want to manage | agree the work for six months; titles later |
| "I keep the code until we sign" | the product is hostage | ownership settled before the first commit |
| "Give me 50% and I will start next quarter" | shares for a promise | no shares before the trial review |
| A software house offers to build for shares | the builder's incentive ends at delivery; a company on the cap table that does not stay | pay for a fixed scope, or a smaller scope |
| A rewrite of everything in month one | no customer has asked for it | one customer-facing improvement first |

## 7. A worked example (made up)

Jonas in Hamburg sells maintenance contracts for lifts and wants software that predicts faults. He has six letters of intent from building managers. Lena, a former colleague's friend, is a machine-learning engineer with a full-time job.

- Need: the prediction is what customers would pay for and will change with every new data source. A technical co-founder is a fair aim.
- Offer: six letters of intent, access to fault data from two customers, and nine months of savings.
- Trial: six weeks, ten hours a week each. Goal: a weekly fault-risk report for two buildings, produced partly by hand. Terms signed on paper: Jonas owns the result, Lena transfers her rights in writing, neither pays the other, costs up to €300 each, decision on a fixed date. Lena confirms her employment contract allows side work outside her employer's field.
- Review: scorecard 78%, weak on "I hear about every delay before the deadline" and on the outside check, which was not yet done. Outcome: extend by a month, book the two-hour review, agree a rule on reporting delays.
