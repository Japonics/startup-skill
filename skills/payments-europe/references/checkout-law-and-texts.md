# What the law asks at checkout, and the texts that follow

Load this for step 7. It covers sales to consumers in the EU, with notes for businesses and for the United Kingdom. General information, not legal advice: the texts are drafts for a lawyer or the `terms-of-service` skill to settle.

The rules come from the Consumer Rights Directive, [Directive 2011/83/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0083). A directive is applied through each country's own law, which can add to it. Before you write the texts, open the directive's consolidated text and the national act for each country sold to (places in `references/official-sources.md`), read the article as it applies today, and note page and day in `checkout-texts.md`. Cite the national act in the final documents.

## Consumers or businesses

Everything in the consumer sections applies when the buyer is a private person. A sale to a business is governed by the contract. If the product is sold to both, either build the consumer rules in for everyone or ask at checkout and treat the two differently. "We only sell to businesses" has to be true in practice: a company name field that anyone can fill with anything does not make it so. Ask the lawyer how to make that separation hold in the company's country.

## Before the customer pays

**Information (Art. 6(1)).** Before the consumer is bound, give in a clear way, among other things: the main characteristics of the product (a), who the trader is and how to reach them (b to d), the total price including taxes, and for a subscription the total cost per billing period (e), payment and delivery arrangements (g), the conditions, time limit and procedure for withdrawal with the model form, or the fact that there is no withdrawal right (h, k), the duration of the contract and how it ends or renews (o), any minimum duration (p), and for digital content its functionality and compatibility (r, s).

**Directly before the order (Art. 8(2)).** Where the order obliges the consumer to pay, four items must be shown clearly and prominently right before the order is placed: the main characteristics, the total price, the duration and renewal terms, and the minimum duration. In practice: a summary box immediately above the button.

**The button (Art. 8(2)).** It must be labelled with the words "order with obligation to pay" or an equally unambiguous formulation. If it is not, the consumer is not bound by the order. A label such as "Continue", "Confirm" or "Start" does not say that payment follows. Use wording that names the payment, in the market's language, and take the exact phrase from the national law or the lawyer.

**Hosted payment pages.** When the provider hosts the page, check what its button says in each language and what the page shows above it. You remain the trader.

## After the order

**Confirmation (Art. 8(7)).** Send a confirmation of the contract on a durable medium, such as email, within a reasonable time and at the latest before the service begins or the goods are delivered. It contains the pre-contract information, unless already given on a durable medium, and where relevant the confirmation of the consumer's consent and acknowledgement about digital content (see below).

**Invoice.** A provider's payment receipt is not an invoice. Whether and when an invoice must be issued to a consumer or a business follows national tax law. Agree with the accountant who issues what. With a merchant of record, the intermediary issues the customer's document.

## The 14-day withdrawal right

- A consumer may withdraw from a distance contract within 14 days without giving a reason (Art. 9(1)). For services and for digital content not on a physical medium the period starts on the day the contract is concluded (Art. 9(2)).
- After a withdrawal, refund all payments without undue delay and within 14 days of being informed, by the same means of payment unless the consumer agreed otherwise, at no cost to them (Art. 13(1)).
- If the withdrawal information was not given, the period is extended by up to 12 months (Art. 10). The policy, the amounts, faulty products and the countries are in the `returns-and-refunds` skill. This file covers what the checkout has to show.

**Services, including most software subscriptions.** If the consumer wants the service to start during the 14 days, they must ask for that expressly. If they then withdraw, they pay a proportionate amount for what was provided up to that point (Art. 14(3)). They pay nothing if the trader did not give the withdrawal information or the consumer did not expressly request an early start (Art. 14(4)(a)). The right ends once the service is fully performed, if performance began with the consumer's prior express consent and their acknowledgement that the right is lost on full performance (Art. 16(1)(a)).

**Digital content not on a physical medium** (a download, an e-book, a recorded course). There is no withdrawal right once performance has begun, if, where the consumer pays, all three conditions are met: the consumer gave prior express consent to begin during the withdrawal period, acknowledged that they thereby lose the right, and the trader gave the confirmation required by Art. 8(7) (Art. 16(1)(m)). Miss one and the consumer can withdraw and owes nothing (Art. 14(4)(b)).

Whether a product is a "digital service" or "digital content" decides which rule applies. Ask the lawyer which one a hosted application, a download and a mixed product are under the national law.

What this means for the checkout:

| Product | At checkout | Effect |
|---|---|---|
| Download or recorded course, immediate access | an unticked box with consent to immediate delivery and acknowledgement of losing the right, repeated in the confirmation email | no withdrawal after delivery starts |
| Software subscription starting at once | an unticked box with the express request to start now and acknowledgement that a proportionate amount is owed on withdrawal | withdrawal stays possible for 14 days, with a pro-rata payment |
| Anything, with no box | nothing | withdrawal for 14 days, full refund |

A pre-ticked box is not express consent. A simpler option at the start is a plain 14-day refund for everyone: it is easy to explain and it prevents disputes.

## The online withdrawal function

Art. 11a of the Consumer Rights Directive: for distance contracts concluded through an online interface, the trader must provide a withdrawal function. A directive works through national law, and countries can be late. The skill `returns-and-refunds` says how to check each country and has a ready page for developers. What the directive asks for:

- labelled "withdraw from contract here" or an equally unambiguous formulation, available throughout the withdrawal period, prominent and easy to find;
- letting the consumer send an online withdrawal statement with their name, the contract concerned and the electronic means for the confirmation;
- with a confirmation step labelled "confirm withdrawal" or equivalent;
- followed by an acknowledgement of receipt on a durable medium, with the content, date and time of the statement.

Check the national act in each country sold to, and build the function regardless: selling to a country where it applies triggers it. It is not the same as the cancel button below.

A merchant of record or a provider's customer portal may or may not supply this. Ask, and test it.

## Cancelling a subscription

Withdrawal (the first 14 days) and cancellation (ending a running subscription) are different things. Both need a clear route.

- **Germany, [§ 312k BGB](https://www.gesetze-im-internet.de/bgb/__312k.html).** Where a website lets consumers conclude a contract for a continuing paid service, it must carry a clearly labelled cancellation button ("Verträge hier kündigen" or equivalent) leading directly to a confirmation page where the consumer identifies the contract and submits with a button labelled "jetzt kündigen" or equivalent. Both must be permanently available and easy to reach. The trader confirms at once in text form with the date the contract ends. Without the button and page, the consumer may terminate at any time without notice (§ 312k(6)). Financial services are excluded. The content of the confirmation page is exhaustive, so no offer to pause or stay belongs there ([BGH, I ZR 200/25](https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2026/2026128.html)). Contracts for a fixed time paid once can be covered too (BGH, I ZR 161/24).
- **Other countries** have their own rules: France has a three-step online cancellation and a reminder before renewal, the Netherlands limits silent renewal. The country layer of `returns-and-refunds` has the articles.
- **United Kingdom.** UK consumer law applies, not the directive. Subscriptions have a chapter of their own: open the [Digital Markets, Competition and Consumers Act 2024, Part 4 Chapter 2](https://www.legislation.gov.uk/ukpga/2024/13/part/4/chapter/2), look whether it has started and for which contracts, before selling there.

Build one cancellation route that meets the strictest country sold to: reachable without signing in to five screens, two steps, an immediate confirmation by email.

## Refunds beyond the law

- Decide and publish a refund policy that is at least what the law gives.
- With a merchant of record, its refund policy also applies. It may refund without you, or when you do not answer within its time limit. Read the limit and do not promise customers something the intermediary's terms contradict.
- Refunds go back by the original method. The provider usually keeps its original fee.
- A quick refund on request is cheaper than a card dispute.

## Merchant of record: what to tell customers

The customer buys from the intermediary, sees its name on the statement and gets its emails. Say so before payment and in the confirmation: who the seller is, what will appear on the statement, and that you provide the product and the support. The intermediary's terms govern the purchase. Yours govern the use of the product. Have the lawyer check that the two fit together, especially on withdrawal and refunds.

## Other points to check

- **Price display.** Prices to consumers include VAT ([Directive 2011/83/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0083) Art. 6(1)(e)). If the VAT rate depends on the customer's country, show the final price before the button.
- **Surcharges.** Do not add a fee for paying with a consumer card, a SEPA transfer or SEPA Direct Debit. A payee may not charge for instruments whose interchange fee is capped by EU law, nor for payments covered by Regulation 260/2012, and countries may forbid all surcharges ([Directive (EU) 2015/2366](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L2366) Art. 62(4) and (5)). Look on that page whether the directive has been replaced, and read the national act before charging for any other method.
- **Customers in other EU countries.** [Regulation (EU) 2018/302](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32018R0302): no blocking or forced redirect to another country's site (Art. 3), no different terms for electronically supplied services because of nationality or residence (Art. 4(1)(b), with limits for copyright content in 4(4) and (5)), and no refusal of a payment because of where the card or account comes from, within a method you accept (Art. 5). You may offer different prices on different country sites if everyone can buy there (Art. 4(2)). To sell to some countries only, ask the lawyer.
- **Bank accounts from other countries.** Whoever takes euro transfers or direct debits may not insist on an IBAN from one country ([Regulation (EU) No 260/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012R0260) Art. 9(2)).
- **Personal data.** The provider or the merchant of record receives customers' data. Name it in the privacy policy (`privacy-policy`).
- **Regulated products** and anything sold to minors: stop and check with `regulated-product-check`.

## The texts

Drafts are in `assets/checkout-texts.md`. For each market:

1. Translate into the market's language. Do not ship English texts to consumers in a country with another official language without legal advice.
2. Replace the directive references with the national provisions.
3. Fill in the trader's details exactly as registered.
4. Have them read by a lawyer once. Then keep them in step with the terms: `legal-docs-audit` checks that.

## Worked example (made up)

A company in Lisbon sells a recorded video course for €49 to consumers across the EU through a provider's hosted page. Above the button: "Video course 'First 100 customers', 6 hours, access for 12 months. Total €49 including VAT. One payment, no renewal." Below it, an unticked box: "I ask for immediate access and understand that I lose my right of withdrawal once access begins." The button reads "Order and pay". The confirmation email repeats the summary, the consent and the trader's details, and links to the withdrawal function for anyone who did not tick the box. They also promise a refund within 14 days to anyone who asks, because it is cheaper than arguing.
