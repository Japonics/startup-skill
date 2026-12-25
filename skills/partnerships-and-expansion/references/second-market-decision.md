# The second market: whether, where, and how to test

Written in December 2026. Load this for Track B, steps 1, 2 and 4. The cookbook article behind it has not yet been reviewed by a lawyer.

## 1. Europe is not one market

The single market removes customs and harmonises much law. It does not give a startup one customer. Each country has its own language, its own established local competitor that nobody abroad has heard of, its own way of paying, its own VAT rate, its own consumer authority and its own habits of buying. A German founder entering Austria changes little; the same founder entering France changes almost everything a customer sees. So "expanding to Europe" is not a plan. One named country is.

This is where US advice needs translating. A US startup grows from one state to fifty without changing language, currency, payment method or contract law. The Y Combinator blog post "Going Global with Your Startup" (Kwindla Hultman Kramer, 19 January 2018) describes a US company finding half its users abroad, and its lessons are about what turns expensive: local lawyers and accountants once there are full-time staff, local revenue or a lease; a trusted insider to run any new office; more travel than expected. For a European company those costs arrive at the first border.

Max Junestrand of Legora (Startup School 2026) gives the opposite pressure, as one founder's experience: Sweden was too small to hold the company he wanted to build, so he had to leave early, and he kept all onboarding in Stockholm to keep one culture. A small home market is a real reason to go abroad sooner. It is not a reason to skip the test.

## 2. Good and bad reasons

| A good reason | A bad reason |
|---|---|
| Customers from that country already pay or ask | It is not working at home, so perhaps it will work there |
| The first market is too small for the model, and the numbers show it | An investor likes the word "global" |
| A current customer is opening there and wants to take you along | A competitor announced it is entering Germany |
| A rule or a buyer requires presence there | The founders would like to live there |

Simon Squibb describes a second market as a way to spread risk. That is sound for a company that already has something to repeat. For a young company a new country adds risk first.

## 3. The gate

Run the scorecard for one named country:

```bash
python3 scripts/cookbook_tool.py run second-market answers=y,y,p,n,n,y,p,n
```

The eight statements, answered for today:

1. In the first country new customers arrive every month from the same source.
2. Most customers from three months ago still pay.
3. Someone from the chosen country has already paid or asked for the price.
4. You have had at least five conversations with customers from that country.
5. You know what those customers use today and what they pay for it.
6. Someone on the team speaks the customer's language comfortably, complaints included.
7. You can pay for the trial without weakening the first market.
8. You know which VAT to charge and which industry rules apply there.

Read it in this order:

- **Statements 1 and 2 are the gate.** If either is "no", the answer is "not yet", unless statement 3 is a clear "yes" (people there already pay). Say it first. Then say what must be true before the question is asked again, and hand over to `metrics-and-pmf` or `marketing-channel`.
- **Statements 3 to 5 are evidence about the country.** A "no" here is the work of the first two weeks of a test, not a reason to stop.
- **Statements 6 to 8 are capacity.** A "no" on 6 means finding a native speaker before week 3. A "no" on 7 means the test waits. A "no" on 8 is answered with `what-changes-per-country.md` and a specialist.

## 4. Choosing the country from evidence

Compare three candidates at most, with `assets/country-comparison.md`. Count; do not rate by impression.

| Evidence | How to count it | Where it comes from |
|---|---|---|
| Inbound demand | Enquiries and paying customers from that country in the last six months | CRM, "how we met", sign-up country, support inbox |
| Who they are | Whether those people match the home customer or are a different kind | The same |
| Language on the team | Named person who can sell and handle a complaint | Ask |
| What they use today | The local alternative, its price, what it lacks | Five conversations; the competitor's public price list |
| What they pay with | The methods customers named; whether your provider supports them | Five conversations; the payment provider's documentation |
| Rules for the product | Sector rules, consumer law if B2C, the need for a local entity or representative | `what-changes-per-country.md`, `regulated-product-check` |
| Cost to serve | Support hours and language, travel, translation | Estimate, marked as assumed |
| Size | Number of potential customers of this kind in the country | A public register or statistics office; `market-and-competitors` |

Rules of thumb, as our judgement:

- Demand that already arrived beats size on paper. Seven enquiries from a small country are worth more than a large country nobody wrote from.
- A shared language or a language someone on the team speaks natively shortens everything.
- A country where the sector is regulated differently is a different product, not a translation.
- A country outside the EU (the United Kingdom, Switzerland, Norway) adds VAT, data transfer and consumer law questions that an EU country does not. That is a cost, not a veto.

## 5. Four ways in

| Route | Advantage | Cost or risk | Move to it when |
|---|---|---|---|
| Selling from the home country | Cheapest; you can withdraw overnight | No local trust; support across languages | Start here |
| A partner or distributor | Has customers and knows the customs | You give up part of the price and the customer contact; exclusivity requests | Customers there buy through such companies, or trust requires a local name |
| A current customer who brings you in | Revenue from the first day | Dependence on one company | It is offered; keep selling to others |
| Your own entity or employee | Full control | Tax, accounting and employment law in a second country; possible permanent establishment | A customer, a regulation or volume forces it |

Start at the top. Move down when a customer, a rule or scale forces you to. For a distributor, grant exclusivity only for a short time and with a sales minimum, and have a lawyer in that country read the contract: commercial agents and distributors have protections that differ by country and that we have not covered here.

## 6. The six-week test

Copy `assets/market-test-plan.md`.

| Week | Work | Done when |
|---|---|---|
| 1 | Choose the country; write the threshold and the stop rule | The decision is in `startup/decisions.md` |
| 1 to 2 | Five conversations with customers there: through introductions, an event, or people who wrote to you | You know what they use, what they pay and what is missing |
| 3 | One page in the customer's language, with a price in their currency and a local example. A native speaker from the trade reads it | They would not change a sentence |
| 4 to 5 | Sell in person, with the same conversation as at home. Note where it goes differently | Each difference is written down |
| 6 | Decide against the threshold | Go on, change the offer, or stop |

Threshold from the cookbook: five paying customers is a signal to go on. Zero is an answer too. Between one and four, look at who paid and why before spending more.

Rules for the test:

- **Conversation before translation.** A translated site without five conversations is guessing in nicer language.
- **Price afresh.** Customers compare you with the local alternative, not with your home price at the exchange rate. Use `pricing`.
- **One country.** With two at once you will not know what worked.
- **Contact rules of the customer's country.** Email to private people needs prior consent across the EU; for companies each country decides (Germany requires consent, France allows job-related messages with an opt-out); the United Kingdom is separate. Sending across a border can fall under the law of both states. See `first-customers` and ask a lawyer if outreach is the plan.
- **No entity, no hire, no office during the test.**

Worked example (made up). An app for clinics from Vienna gets three enquiries from Czechia. Conversations show that clinics there use a local calendar at half the price but lack reminders. The founders offer reminders alone, as an add-on. After six weeks they have four paying customers and know they do not have to translate the whole product.

## 7. Reading the result

Compare with the signals in `metrics-and-pmf`, for the new country on its own. Customers who came through one introducer are evidence about that introducer. Customers who churn in the second month are not customers yet.

| Result | Reading | Next |
|---|---|---|
| Five or more pay, from more than one source | The offer travels | `go-live-checklist.md`; keep selling from home until something forces more |
| One to four pay | Partly. Who are they, and what did the others say? | Change one thing (offer, price, route) and run four more weeks, with a new written threshold |
| Nobody pays, but conversations show a different need | Not the same product | Decide whether that need is worth serving; this is a new validation (`idea-validation`) |
| Nobody pays and nobody engages | Not this country, or not now | Stop; record why; do not start a second country at once |

## 8. Common mistakes

- **Fleeing a weak first market.** The same problem arrives in another language.
- **Translation instead of conversation.**
- **The same price at the exchange rate.**
- **Two countries at once.**
- **A local company before a local customer.** An entity costs money every month and takes months to close.
- **Exclusivity for the first distributor who asks.**
- **The name.** Check that it is free as a trade mark and what it means in the local language (`ip-and-open-source`).
- **Support in one language, sales in another.** If you sell in German, the complaint will arrive in German.
