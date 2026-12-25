# Choosing a freelancer or a software house

How to brief suppliers, compare offers, spot trouble and start small. Load this in step 7 when the work goes outside the company.

Written in December 2026. The cookbook article this is built on has not been reviewed by a lawyer yet.

**Disclosure.** Japonics, the publisher of this skill, is a software house. Use everything here on us exactly as on anyone else. If a founder asks whether to hire Japonics, answer with the same scorecard and the same "when not to order" rules, and say that the author of the skill has an interest.

## When not to order at all

Stop here if any of these is true, and say why.

- **The problem is not confirmed.** Conversations and a manual service come first. Code is the most expensive way to test an idea.
- **The whole budget would go into the first version.** Changes start after launch. With no money for them the founder owns a product they cannot improve.
- **The technology is the core of the advantage.** That knowledge should stay in the company, with a co-founder or an employee.
- **Nobody on the founder's side has time for decisions.** The supplier will guess, and corrections are billed.

## The selection in six steps

1. **Describe the problem on one page.** Use `assets/request-for-proposals-template.md`: who the user is, what they do today, the one path, what is not in this version, the budget, the date, how offers will be compared. Describe the problem and the path, not the technology. A supplier who is told "build it in X" cannot tell you X is wrong.
2. **Send it to three suppliers on the same day.** The same page. Otherwise the offers cannot be compared.
3. **State the budget.** Without it, three suppliers price three different projects. A founder who fears being charged the full budget should state a range and ask what the lower end buys.
4. **Talk to the person who will write the code.** The salesperson leaves the project when the contract is signed.
5. **Call two of their customers without the salesperson.** Script below.
6. **Order a small paid stage first.** Two to four weeks, one path, a result the founder keeps even if the parties separate.

## Seven questions to send in writing

Send these with the request or after the first offer. Ask for written answers.

| Question | A good answer | A warning |
|---|---|---|
| On whose accounts will the repository, the cloud and the domain be? | Yours, from day one. We are invited as members. | "We host everything for you, it is easier." |
| When do the rights to the code pass to our company, under which country's law, and which uses do they cover? | A clause number, a moment (delivery, acceptance or payment), the governing law, the uses listed, including the right to modify. | "You pay, so it is yours." |
| Who exactly will work on this and for how many hours a week? | Names, roles, hours, and what happens if someone leaves. | "Our team." |
| Which ready-made libraries and AI tools will you use, and under what licences? | A list, a rule for open-source licences, a statement on what goes into AI tools and whether customer data ever does. | "The usual ones." |
| What counts as acceptance, what counts as a bug, and until when do you fix bugs at no extra cost? | A procedure with days, a definition, a period. | "We always sort it out." |
| What does a month of maintenance cost and what does it include? | A price, a list (updates, backups, monitoring, response time) and what is extra. | "We will see after launch." |
| What do we receive, and in how many days, if we end the work halfway? | Code, documentation, access, data, within a stated number of days, with any open invoices settled. | "That will not happen." |

A good supplier answers within a few days and adds something the founder had not thought of. If the answer is "it is all in the contract", ask for the clause number.

## Fixed price, hourly, or stages with a cap

| Model | Good when | Risk |
|---|---|---|
| Fixed price | the scope is small and known | every change becomes a negotiation, and the price contains a margin for risk |
| Time and materials | the scope will change | the bill grows without limit unless a limit is set |
| Stages with a cap | a first version is being built | it needs a decision from the founder every two or three weeks |

For a first version the third usually works best: short stages, each with a cap, a demonstration at the end and the right to stop.

## The first paid stage

Write it so that it is useful even if it is the last.

- Two to four weeks.
- One path, a small number of test users.
- Ends with something working on the company's accounts, shown live.
- The founder keeps the code, the designs and the notes, with the rights transferred for that stage.
- A fixed cap.
- A written list of what was learned and a new estimate for the rest.

## Scoring an offer

Run the scorecard once per supplier, from the documents:

```bash
python3 scripts/cookbook_tool.py run choosing-a-software-house answers=y,y,p,n,y,y,n,p,n,y
```

The ten points, in order: asked about the customer and the problem before pricing; suggested what to leave out; repository and cloud on the company's accounts from day one; contract says when and how far the rights pass; the people are known by name; something working at least every two weeks; maintenance cost stated; acceptance, bugs and scope changes described; parting ways and handover described; a customer reached without the salesperson.

Then write the comparison in `offers-comparison.md`:

| | Supplier A | Supplier B | Supplier C |
|---|---|---|---|
| Scorecard result | | | |
| Price and model | | | |
| What the offer leaves out | | | |
| What it adds that nobody asked for | | | |
| First stage proposed | | | |
| Who writes the code | | | |
| Weakest contract point | | | |

Compare what the founder will hold after a month, not the hourly rate.

## Reference call script

Ask the supplier for two customers whose projects ended at least six months ago. On the call:

1. What did they build for you, and is it still in use?
2. What went wrong, and how did they behave then?
3. How close were the final cost and date to the first estimate?
4. Who did the work, and did the people change during the project?
5. On whose accounts were the repository and the cloud? Did you ever have trouble getting access?
6. If you stopped working with them, how did the handover go?
7. Would you hire them again for a first version with a small budget?

Write down the answers on the same day. A reference who only praises has not been asked question 2.

## Red flags

In the offer:

- A price given before any question about the customer or the problem.
- A very low price. Something was left out: tests, maintenance, handover of accounts, design. Ask what.
- A very high price that includes things nobody asked for, such as a mobile app.
- "We will do anything you want." A good supplier sometimes says no and suggests cutting.
- No named people.
- A long discovery phase billed before anything works, for a product whose path fits on one page.

In the contract:

- Rights pass "after full payment" with no rule for a dispute about the last invoice.
- No clause on the transfer of rights at all, or "all rights" with no list of uses where the governing law requires one.
- Hosting, repository or domain on the supplier's accounts.
- No definition of acceptance, bugs or change requests.
- No exit clause, or an exit fee.
- A ban on hiring anyone else to work on the code.
- The supplier's own framework or paid components without which the code does not run.
- No word on subcontractors.

In the work:

- Nothing to click after two weeks.
- The founder cannot see the repository.
- Answers arrive from a salesperson, never from the developer.
- Every question about scope is answered with a new invoice.

## What the contract should cover

A list to take to a lawyer, not a template. Details on rights are in `references/ownership-and-contracts.md`.

- Parties, the project, the repository by name.
- Scope by reference to the one-page description, and how changes are agreed and priced.
- Stages, caps, demonstrations, acceptance procedure with days.
- Definition of a bug and the period of free fixes.
- Transfer of rights or exclusive licence: what, when, for which uses, including the right to modify and to have others modify.
- Pre-existing code and third-party components: what they are, on what licence.
- Open-source and AI tools: rules, and no customer data in tools without agreement.
- Accounts: everything on the company's, from day one.
- Confidentiality.
- Personal data: a data processing agreement if the supplier can reach customers' data (GDPR Art. 28), a list of sub-processors, and the basis for any transfer outside the European Economic Area. See `data-processing-agreement`.
- Subcontractors: who, and on the same terms.
- Maintenance: price, content, response times.
- Ending the contract: notice, what is handed over, in how many days, final invoice.
- Governing law, court, language, currency.

## A supplier in another country

- Agree the governing law and court, the currency and the hours of contact.
- The form required for a valid transfer of rights follows the governing law. Where two countries are involved, meet the stricter form.
- An invoice that crosses a border changes who accounts for VAT. Ask the accountant before the first invoice arrives. `startup-taxes-europe` has the detail.
- Outside the European Economic Area and the United Kingdom: ask for the basis of the personal data transfer before any real data is shared, and prefer test data.

## Worked example (made up)

Three offers for the same page: €12,000, €20,000 and €30,000. The cheapest leaves out tests, maintenance and the handover of accounts. The most expensive includes a mobile app nobody asked for. The middle supplier suggests a stage for €4,500: one path, three users, finished in three weeks. The founder takes it. In three weeks much more will be known, and most of the budget is still in the account. Scorecard results: 40%, 80% and 60%. The weakest point of the chosen offer is maintenance cost, so the founder asks for a price before signing.
