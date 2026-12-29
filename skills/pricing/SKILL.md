---
name: pricing
description: Sets a first price and a plan to test it. Produces a pricing sheet (what is charged for, the cost floor, what the alternatives cost, the value to the customer, the price and why), the words for naming the price in a conversation, written pilot or design-partner terms, a discount policy, a lawful way to show the price in the customer's country, and a test log with the rule for raising the price. Use when a founder asks "how much should I charge", "what should my first price be", "am I too cheap", "should the pilot be free", "monthly or annual", "can I give early customers a discount", "how do I show prices with VAT", "when can I raise prices" or "a customer says it is too expensive". Not for unit economics and runway (use `runway-and-unit-economics`), not for payment providers and checkout (use `payments-europe`), not for VAT registration and filing (use `startup-taxes-europe`), not for the wording of terms of service (use `terms-of-service`).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Pricing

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

The founder leaves with one price they can say out loud tomorrow, the reasoning behind it in numbers, written terms for a pilot if they need one, a correct way to display the price where their customers are, and a rule for when to raise it. This skill does not promise that the price is right: only people paying confirms that. It does not build a three-tier price list from guesses, and it does not write discount countdowns, crossed-out prices or "free" claims that the facts do not support.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/positioning/positioning.md` (alternatives and their cost, value, best-fit group), `startup/interviews/`, `startup/sales/pipeline.csv` (reasons for "not now"), `startup/numbers/` (costs, unit economics) and any current price list or offer.

Ask only what is missing, five questions at most:

1. Who buys: businesses, consumers or both, and in which countries? Is the company registered for VAT?
2. What does the customer do today instead, and what does that cost them in a month (money, hours, mistakes)? Has a customer told you this in their own numbers?
3. What does it cost you to serve one customer for a month: tools, payment fees, contractors, and your own hours?
4. What have you charged or quoted so far, to how many people, and what happened?
5. What are your fixed monthly costs, including the pay you need?

If nobody has been quoted a price yet, say that the result is a starting price to test on the next five conversations, not a finding.

## Workflow

### 1. Settle who pays and under which rules

Write down seller country, buyer countries, and whether buyers are businesses or consumers. This decides how the price is stated (net plus VAT, or total including VAT), which display rules apply and whether a withdrawal right exists. A one-person business can count as a consumer for some purposes in some countries. Load `references/eu-price-display.md` and read the row for each buyer country.

Done when the sheet states: "B2B, B2C or both", the countries, and "prices stated net plus VAT" or "prices stated including VAT".

### 2. Choose what you charge for

Load `references/reference-points.md`, section "The value metric". Pick the unit the price is counted in: per month flat, per user, per location, per transaction, per project, or a share of a result. Choose the unit that grows when the customer's benefit grows, that the customer can predict, and that they already use to pay for similar things. Tom Blomfield's advice to Y Combinator founders is to ask the buyer how they pay for comparable software and mirror it, and to keep the structure simple.

Start with one price for one offer. A three-plan table without customer data is three guesses.

Done when the unit is one line and a customer could work out their own bill from it.

### 3. Work out the three reference points

Same reference file. Fill in, with the source of each number:

- **Cost floor**: direct cost per customer plus the founder's hours at what a replacement would cost. Count free cloud or AI credits as a real cost, because they end.
- **Alternatives**: what the customer pays today for the way they solve it, and what the nearest substitutes charge.
- **Value**: what the customer gains, in their own numbers. Write it as an equation with them where you can: hours saved times hourly cost, errors avoided times cost per error, revenue recovered.

Run the calculator with the founder's numbers:

```bash
python3 scripts/cookbook_tool.py run first-price price=90 value=450 direct=10 hours=1 rate=30 fixed=1500 vat=20
```

Say which inputs were the founder's and which were defaults. If value is unknown, enter 0 and say that the price may be too low and what to ask in the next conversation.

Done when each of the three points has a number or is marked unknown with the question that will fill it.

### 4. Choose the price

Load `references/reference-points.md`, section "Placing the price". The price sits between floor and value, and the alternative tells you where. Two rules of thumb from Y Combinator partners bracket the range: Kevin Hale suggests the customer should perceive about ten times the price in value; Tom Blomfield suggests charging a quarter to a half of the value you can show, most often about a third. They are practitioners' rules from venture-backed software. Use them as a range, not a formula.

Then check for underpricing, which both of them and Dalton Caldwell name as the most common error. Signs: nobody has ever said no because of price, the price was copied from a consumer subscription the founder pays for, or the price is far below the alternative with no reason.

State one price. State what it covers. State what is extra. Run the calculator again at that price and at one step higher, and show both.

Done when the sheet has one price with a sentence explaining it from the three reference points, and the verdict of the calculator.

### 5. Write how the price is shown

Load `references/eu-price-display.md`. Produce the exact price line for each place it appears: the conversation, the written offer, the website, the checkout. For consumers in the EU the total price including taxes and unavoidable charges must be shown before purchase (Directive 2011/83/EU Art. 6(1)(e); Directive 2005/29/EC Art. 7(4)(c)); extras need express consent and cannot be pre-ticked (Directive 2011/83/EU Art. 22). For businesses, state the net price and "plus VAT". Check each claim that will sit next to the price: "free", "from", "only this week", a crossed-out earlier price.

Before you write the lines for consumers, open the act or authority linked in the country table for each country sold to (more places in `references/official-sources.md`), read the rules on total price and on price reductions as they apply today, and note page and day in the pricing sheet. If the page does not open, mark the line "unchecked".

Done when each price line is written out and the reference's checklist is passed for the buyer countries.

### 6. Decide on a pilot, and put it in writing

Load `references/pilots-and-discounts.md`. Decide between: charging from day one, a short paid pilot, a paid contract with a money-back or opt-out period, a free pilot with a written end, or a design partnership. The Y Combinator advice (Gustaf Alströmer, Tom Blomfield) is to avoid long free trials in B2B and to prefer a paid start with a way out. Read the reference for what changes in Europe before proposing an auto-converting contract.

If there will be a pilot or a design partner, record the pricing decisions in `assets/pilot-terms.md`: the fee and whether it is credited, the price afterwards and how long it is valid, the measures that prove it, the decision date, and what silence means. It is a note for the founder, not a contract. Then hand it to `b2b-contracts`, whose pilot agreement and design partner letter add scope, data, confidentiality, rights, liability and signatures and are exported to PDF and Word.

Done when the choice is recorded with its reason and, where relevant, the terms are filled in with real dates.

### 7. Set the discount policy and the billing period

Same reference. Write three rules into the sheet: when a discount is given and what the founder gets for it, how it appears on the offer and invoice (full price, discount, end date), and who may grant it. Then decide monthly, annual or both, and the size of the annual incentive. Add payment terms for businesses.

Done when the policy fits in five lines and no discount is open-ended.

### 8. Prepare the money conversation

Load `references/money-conversation.md`. Write for this founder, in the customer's language: the questions that surface value and budget before the price is named, the two sentences that name the price, replies to the five most likely reactions, and the next-step question. Keep it short enough to read before a call.

Done when `startup/pricing/price-conversation.md` exists and the price sentence contains the amount, the unit, the VAT wording and what is covered.

### 9. Plan the test and the rule for raising the price

Load `references/price-tests.md`. Write the plan into `startup/pricing/price-test-log.md`: name the price to the next five to ten qualified buyers, record for each the reaction and the outcome, and apply a rule decided now. Suggested rule: raise the quote for new customers after every two or three wins without price resistance, until roughly one qualified buyer in four or five declines on price alone. That adapts Hale's and Blomfield's rules to small numbers, where percentages mean nothing. Add when existing customers' prices change and how they are told.

Done when the log has its columns, the rule, and a review date.

### 10. Hand over

Tell the founder, in this order: the price and its unit; the one number that is still unknown; what to say; what to record. Append the decision to `startup/decisions.md` with the date, the evidence behind each reference point and the review date. Update `startup/brief.md` with the price line.

## Tools

Run from this skill's folder. Tool id: `first-price`.

```bash
python3 scripts/cookbook_tool.py show first-price
python3 scripts/cookbook_tool.py run first-price price=90 value=450 direct=10 hours=1 rate=30 fixed=1500 vat=20
```

Inputs are per customer and per month, without VAT: `price`, `value` (what the customer gains; 0 if unknown), `direct` (tools, payment fees, contractors), `hours` and `rate` (the founder's time and what an hour would cost to replace), `fixed` (monthly fixed costs), `vat` (the rate that applies; 0 if none is charged). Outputs: cost to serve, what is left per customer, margin, customers needed to cover fixed costs, value against price, and the price with VAT. The 50% margin and two-times value marks in its verdicts are the cookbook's rough guides, not rules. Income tax is not included. The numbers in the example command are invented, the VAT rate included: read the real rate at the source (`references/eu-price-display.md`, section 5). For a project price or an annual price, convert to a monthly figure per customer first and say so. If Python is not available, read `tools/first-price.json` and apply the formulas by hand.

A price sheet or pilot note to send as a document: `python3 scripts/document.py render startup/pricing/pricing.md --review lawyer --out startup/pricing/pricing --pdf`. The draft notice stays on it until the founder names who reviewed it. Remove the cost and margin lines before anything goes to a customer.

## Output

All in `startup/pricing/`:

| File | Content |
|---|---|
| `pricing.md` | From `assets/pricing-sheet.md`: who pays and where, the unit, the three reference points with sources, the price and why, calculator results, price lines for each place, pilot decision, discount policy, billing period and payment terms, open questions, review date |
| `price-conversation.md` | Questions before the price, the price sentence, replies to reactions, next step, in the customer's language |
| `pilot-terms.md` | Only if there is a pilot or design partner: the pricing decisions, from `assets/pilot-terms.md`. The agreement itself comes from `b2b-contracts` |
| `price-test-log.md` | From `assets/price-test-log.md`: one row per buyer who heard the price, the raise rule, the review date |

## Quality bar

- Is there exactly one starting price, with its unit, and can a customer compute their bill from it?
- Does the cost floor include the founder's own hours and treat free credits as a cost?
- Is the value figure the customer's own, or marked as assumed?
- Does the reasoning mention all three reference points?
- Is every price line correct for the buyer: net plus VAT for businesses, total including VAT for consumers?
- Does each consumer price rule the page depends on name the national page and the day it was read, or say "unchecked"?
- Is every advertised reduction calculated from the lowest price of the last 30 days where that rule applies?
- Are there no crossed-out prices, countdowns, "free" or "only today" claims that the facts do not support?
- Does every discount have a reason, a full price beside it and an end date?
- Does any pilot have an end date, success measures and the price afterwards, in writing?
- Is the rule for raising the price written down before the first test?
- Are US dollar thresholds from the sources presented as someone's rule of thumb and not converted into a European rule?

## When to bring in a specialist

- **Tax adviser or accountant:** before selling to consumers in other EU countries, before a first cross-border B2B invoice, when unsure which VAT rate applies to the product, and before stating that no VAT is charged. Bring the countries, the type of customer, what is sold and expected volumes. See `startup-taxes-europe`.
- **Lawyer (consumer or commercial law in the buyer's country):** before publishing price reductions or comparisons with an earlier price for consumers, before an auto-renewing or auto-converting contract, before a contract with a share-of-result price, and before a pilot that touches the customer's personal data or production systems. Bring the price page, the offer text, the pilot terms and the list of countries.
- **Lawyer (competition law):** before agreeing prices, discounts or territories with a competitor, or setting resale prices for partners. Do not discuss prices with competitors at all.
- **Accountant:** when the cost floor is unclear, when revenue is recognised over time (annual prepayments), or when a discount is so large that the sale may be below cost.

The cookbook article behind this skill is not marked for specialist review. The legal notes in `references/eu-price-display.md` have not been reviewed by a lawyer.

## Related skills

- `positioning`: the alternatives and value come from there, and the category sets the price people expect.
- `first-customers`: the conversations in which the price is named.
- `runway-and-unit-economics`: whether each further customer pays for itself, and what the price does to runway.
- `returns-and-refunds`: money-back guarantees, withdrawal, refunds after a trial or an annual plan
- `payments-europe`: collecting the money, invoices, subscriptions, merchant of record.
- `startup-taxes-europe`: VAT in detail.
- `b2b-contracts`: the pilot agreement, the design partner letter and the order form that carry the price.
- `terms-of-service`: renewal, cancellation and price-change clauses.
- `landing-page`: the pricing section of the page.
- `metrics-and-pmf`: whether customers who paid this price stay.

## Sources

Built on the Japonics Startup Cookbook article [Your first price](https://japonics.io/startups/cookbook/first-price), where the same calculator runs in the browser. Full list with notes in `references/sources.md`.

- Kevin Hale, Y Combinator, "Startup pricing 101" (Startup School 2019): cost, price and value; value-based pricing; the ten-times and five-percent rules; price and sales effort.
- Tom Blomfield, Y Combinator, "How to price for B2B" (2024) and "The sales playbook for founders" (2025): the value equation, a share of value, cost as a floor only, signing limits, short pilots with success measures, paid starts with an opt-out.
- Dalton Caldwell, Y Combinator, "Most startups are undercharging"; Gustaf Alströmer, "How to get your first customers" (2022): why to charge.
- Directive 2011/83/EU (consumer rights), Directive 2005/29/EC (unfair commercial practices), Directive 98/6/EC Art. 6a with the Commission's guidance of 2021, and the Your Europe pages on prices, VAT rates and late payment.

Talks by investors and founders describe what worked in venture-backed, mostly American software companies. They are one view each. Japonics builds software for startups and so has an interest in founders building products: nothing here depends on its services.
