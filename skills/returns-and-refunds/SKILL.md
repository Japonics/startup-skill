---
name: returns-and-refunds
description: "Writes the withdrawal, return, refund and complaints policy of a European tech product and what makes it work: checkout statements, the online withdrawal function, the withdrawal form, emails, a refund procedure with log, a decision tree, and a calculator for deadlines and amounts. Covers SaaS subscriptions and trials, downloads, AI credits and usage plans, one-off services, goods and devices, pre-orders, app stores, marketplaces and B2B, with rules for Poland, Germany, France, the Netherlands, Estonia and the UK. Use when a founder says \"write our refund policy\", \"polityka zwrotów\", \"Widerrufsbelehrung\", \"droit de rétractation\", \"can I say no refunds\", \"a customer wants money back after 10 days\", \"are AI credits refundable\", \"do I need a withdrawal button\", \"how do I answer this complaint\". Not for the full contract (use `terms-of-service`), payment provider set-up (use `payments-europe`), consents and forms in general (use `consent-and-forms`) or whether advertising claims hold (use `honest-marketing`)."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Returns and refunds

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

The founder leaves with a policy that fits what they sell and to whom, the texts for checkout, product and emails, and a procedure that a tired person can follow on a Friday evening. Or with one answer: what to do about the refund request on the table.

This skill does not write "no refunds" for consumers where the law gives a right, does not hide the way out, and does not decide a dispute in place of a lawyer.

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

## Why this skill works the way it does

A refund policy fails in three places. It treats all products alike, although a download, a subscription and a device follow different rules. It is right on paper, but checkout never collected the statement that the text relies on, so the company pays everything back. Or nobody reads the inbox in time. So the order is: what is sold and to whom, then the records at checkout, then the text, then the procedure.

Two claims must never be mixed. A **change of mind** has a deadline and some exceptions. A **fault** has neither the 14 days nor those exceptions. Most wrong refusals come from answering the second with the rules of the first.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md`, and under `startup/legal/` the terms, the privacy policy and earlier policies. Read payment set-up and pricing files if they exist. Do not ask for what is there.
2. **First question: do you sell anything, and can consumers buy it?** Nothing sold, or only companies can buy: load `references/what-you-sell.md` section 1, say which parts are not needed, and do only the rest. A landing page with a waitlist needs no refund policy.
3. Look at what you can reach: pricing page, checkout, order confirmation email, cancellation page, store listing. Note what the customer sees and what is stored.
4. Decide the mode: **policy** (full workflow) or **one case** (a request is waiting: see "Workflow: one case"). If a request is waiting, do that first. Its clock is running.
5. Ask only what you cannot find out, at most five questions in one message: (1) company country and customer countries; (2) who can buy: consumers, sole traders, companies; (3) what is sold, how it is charged, trial or not, store or own checkout; (4) what the customer sees and ticks before paying, and what is recorded; (5) how refunds work today and what the founder is willing to give beyond the law.

## Workflow: policy

1. **Sort the products.** Load `references/what-you-sell.md`. Make a table with one row per product and customer type: seller, withdrawal right, start of the clock, what must be collected, fault rules. Done when each thing on the price page has a row and nothing is "other".

2. **Decide about unclear buyers.** Can a private person or a sole trader buy the "business" plan? Then block it at sign-up or give consumer treatment. Write the choice to `startup/decisions.md`. Done when there is one policy per audience.

3. **Add the countries.** Load `references/country-layer.md` for the company's country and each customer country. List the national extras: function and labels, cancellation button, renewal reminder, complaint deadline, dispute body. Before you write the result, open every article it depends on, at the link in the country layer or through `references/official-sources.md`, check that it applies to contracts made today, and note page and day. Done when each is in the draft or on the build list.

4. **Compare with the checkout.** Load `references/withdrawal-and-refunds.md`. For each row ask: is the express request, consent, acknowledgement and confirmation really collected, stored with version and time, and findable later? What is missing decides what the policy may say today. Done when you can say for each product "today you would have to refund: all, pro rata, nothing" and why.

5. **Settle faults and complaints.** Load `references/defects-and-complaints.md`. Agree on the repair time, the outage rule, failed AI runs, the answer deadline and who decides. Done when every number has an owner.

6. **Choose the goodwill.** The law is the floor. Ask what the founder gives beyond it: first renewal after a trial, forgotten cancellation, unused months. Recommend one simple rule and give the reason, usually that arguing about a small amount costs more than returning it. Load `references/reference-cases.md` for the closest case and check the draft against its "missing or risky" part. Done when legal right and goodwill are two separate sentences.

7. **Write the policy.** Start from the matching template: `assets/policy-saas-b2c.md`, `assets/policy-saas-b2b.md`, `assets/policy-digital-goods.md` or `assets/policy-physical-goods.md`. Combine when two kinds are sold. Write in the customer's language, natively, with statutory notices taken from the national act. Keep the status line on top. Done when no sentence depends on something the product does not do.

8. **Write the texts in the product.** Fill `assets/checkout-and-email-texts.md` and `assets/model-withdrawal-form.md`. Give the developer `assets/withdrawal-function.html`, a page pattern for the online withdrawal function with the receipt email in English, Polish and German: take the block for each language, fill the brackets and check the label in the country's section. Give them also a build list with priorities: statements and their record, withdrawal function, confirmation email, cancellation path, reminders. Done when each promise in the policy has a screen or an email behind it.

9. **Write the procedure.** Fill `assets/refund-procedure-and-log.md` and adapt `assets/refund-decision-tree.md`. Name a person and a stand-in. Calculate two of the founder's own examples with the script and put them into the procedure. Done when someone new could handle the next request without asking.

10. **Check it against the other documents.** Terms, price page, emails, store listing and help articles must give the same periods. List each contradiction with its place. If the terms are wrong, say so and point to `terms-of-service`.

11. **Hand over.** In this order: may the policy go live as it is (before the review: no); what has to be built first; what the founder must refund today if someone asks; gaps; points for the lawyer and the accountant. Say in the reply, not only in the file, that a lawyer in the right country reviews it before publication. Append decisions to `startup/decisions.md`.

## Workflow: one case

1. Collect: country, consumer or company, product, seller on the receipt, date of contract or delivery, date and words of the request, what was shown and ticked, use so far. No names or card data.
2. Go through `assets/refund-decision-tree.md` from the top.
3. Run the script for deadline, date and amount. Show the lines, not only the result.
4. Give the answer in one sentence, then the reason, then the date by which to act. Mark what is assumed.
5. Draft the reply to the customer from `assets/checkout-and-email-texts.md`.
6. If the refusal rests on a record that does not exist, say so: the founder should pay.
7. Say what this case shows about the policy and offer to fix it. Large sums, threats, injuries, letters from lawyers or authorities: stop and send the founder to a lawyer.

## Tools

Run from this skill's directory.

```bash
# Last day to withdraw. You supply the public holidays of the customer's country
python3 scripts/refund_calc.py deadline --kind service --start 2027-03-01 --informed yes
python3 scripts/refund_calc.py deadline --kind goods --start 2027-03-01 --informed no --holidays 2028-03-15
python3 scripts/refund_calc.py deadline --kind service --start 2027-03-01 --informed 2027-06-01 --sent 2027-06-10

# Last day to pay the refund
python3 scripts/refund_calc.py refund-date --kind service --notice 2027-03-10
python3 scripts/refund_calc.py refund-date --kind goods --notice 2027-03-10 --goods-back 2027-03-30

# How much
python3 scripts/refund_calc.py amount --kind service --price 120 --period-days 365 --used-days 9 --informed yes --requested yes
python3 scripts/refund_calc.py amount --kind service --price 500 --completed yes --informed yes --requested yes --acknowledged yes
python3 scripts/refund_calc.py amount --kind digital --price 29 --consent yes --acknowledged yes --confirmed no
python3 scripts/refund_calc.py amount --kind goods --price 80 --delivery 15 --standard-delivery 5 --informed yes

# The cookbook's calculator for a digital service, the same one as on the website
python3 scripts/cookbook_tool.py run selling-to-consumers price=120 period=365 used=9 informed=1 asked=1
```

`--rule uk` switches off the EU weekend rule and uses the UK refund date for goods. `--json` gives machine-readable output. A record that is missing counts as "no": that is the default. So a service that is fully performed is refunded in full until you add `--informed yes`. Amounts may be written `120.50` or `120,50`; `1,500` is refused because it can mean two numbers. The numbers and dates above are examples. The script explains each line with its article. It does not know national additions, holidays, or whether an exception applies.

If Python is not available, follow `references/withdrawal-and-refunds.md` sections 1, 4 and 5 by hand.

## Output

Under `startup/legal/returns/`:

| File | Content |
|---|---|
| `product-table.md` | step 1 table, with today's position ("all, pro rata, nothing") and evidence |
| `refund-policy-consumers.<lang>.md`, `refund-policy-business.<lang>.md` | the policies that apply, status line first |
| `checkout-and-emails.<lang>.md` | statements, function labels, emails |
| `withdrawal-function.<lang>.html` | the page pattern for the developer, with labels and receipt email, from `assets/withdrawal-function.html` |
| `withdrawal-form.<lang>.md` | national model form with the company's details |
| `procedure.md`, `decision-tree.md` | internal, with names and limits |
| `build-list.md` | what the developer builds, in order, with the reason |
| `lawyer-and-accountant.md` | questions, each with the draft clause it concerns |

For one case: `startup/legal/returns/case-<number>.md` with facts, calculation, decision and reply, without personal data.

## Quality bar

- Does the first line of every publishable file say that it is a draft without a lawyer's review?
- Does the policy say who the seller is, and send store buyers to the store?
- Are change of mind and fault two separate sections?
- Does every sentence on losing the withdrawal right match a statement that checkout collects and a confirmation that is sent?
- Is there no "no refunds", "credits only" or "at our discretion" where consumers have a right?
- Are legal rights and goodwill told apart, and is no legal right sold as an extra?
- For Poland: was the act searched for the withdrawal function on the day, does the answer say what was found, and is a draft never cited as law?
- Is the withdrawal function in the build list with two steps and a receipt, and is it apart from the cancellation button?
- Are the national labels, complaint deadline and dispute body there for each country?
- Does each legal rule the result depends on carry the page and the day it was opened, or the word "unchecked"?
- Is there no link to the former EU ODR platform?
- Do amounts and dates come from the script, with the founder's numbers?
- Do terms, price page and policy give the same periods?
- Is every point the law leaves open (AI credits, units as a measure) marked as an assumption and on the lawyer's list?

## When to bring in a specialist

**Lawyer, before the policy or the function goes live, every time.** In the country of the company, and of the main customer country if that is another one. Bring the product table, the drafts, screenshots of checkout, confirmation email, withdrawal and cancellation on a phone, and the list of questions. Ask: which sentences are void, what is missing, are the labels right.

**Lawyer at once:** a letter from a lawyer, a consumer association or an authority; a warning letter with a deadline; an injury or damage by a product or an agent; many customers affected by the same fault; notices missing for all customers of the last year; a marketplace that holds buyers' money.

**Accountant, before the first refund:** which document corrects the sale, in which period, how cross-border VAT is corrected, how prepaid annual plans are booked. Bring one real invoice, one refund from the provider's panel and the merchant of record's statement, if there is one.

Say this in the reply to the founder, together with what to bring.

Founders who already run a paid product can tell you how often refunds really happen and what customers write. A [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle is one place to ask. It does not replace the review.

## Related skills

- `terms-of-service`: the contract this policy belongs to, with consumer law on information, order button and unfair terms
- `payments-europe`: checkout, provider, merchant of record, disputes in the provider's panel
- `consent-and-forms`: how to ask for and record statements and consents
- `honest-marketing`: claims, guarantees and reductions that later turn into refund requests
- `launch-compliance-check`: everything the site and product need before launch
- `legal-docs-audit`: whether policy, terms and live site agree
- `privacy-policy`: the log, the account closure and data requests
- `pricing`: guarantees, trials and annual plans before they are sold
- `runway-and-unit-economics`: refunds and prepaid money in the cash plan
- `regulated-product-check`: holding customers' money and other licensed activities
- `customer-support`: the inbox, reply templates and deadlines behind this policy.
- `app-store-launch`: selling through the stores of Apple and Google.
- `onboarding-and-retention`: cancellation, exit interviews and win-back.

## Sources

Built on the Startup Cookbook article [Selling to consumers](https://japonics.io/startups/cookbook/selling-to-consumers). It is not yet reviewed by a lawyer.

The law was read at the source: Directives 2011/83/EU (with Art. 11a on the withdrawal function), (EU) 2019/770, (EU) 2019/771, (EU) 2024/1799, 2013/11/EU and 2005/29/EC, Regulation 1182/71, Court of Justice cases C-565/22, C-641/19, C-400/22 and C-97/22, and the national acts named in the country layer. Every page is listed in `references/sources.md`; where to read the law on the day is in `references/official-sources.md`. The reference cases are anonymous.
