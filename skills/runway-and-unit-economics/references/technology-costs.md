# What technology costs at the start

This file gives the list of items and the method. It gives no current prices: providers change them, and their plans, several times a year. Open each provider's price page on the day you count, and write the price, the page and the day next to the item. Providers are examples, not recommendations. Japonics is a software house and has an interest in how founders buy software work: the supplier questions at the end apply to Japonics too.

## Two bills

Building the product is paid once. Tools, servers and fixes are paid every month for as long as the product runs. This file is about the second bill, because it is the one inside the runway.

## The list

| Item | How it is charged | What to read on the price page | Needed at the start? |
|---|---|---|---|
| A domain | per year | the renewal price, not the first year; privacy and transfer fees | yes |
| Email and documents | per person a month | the price with a monthly and a yearly commitment | yes |
| Static site hosting | often free within limits | what counts as traffic, and whether business use is allowed on the free plan | enough for a first site |
| App hosting | a monthly plan plus usage, or usage only | what is included, the price above it, how to set a limit | once there is an app |
| Database with backups | a monthly plan plus usage | how often backups run and how long they are kept, whether free projects are paused, where the data is held | once real customer data is held |
| Email sent by the app | free up to a number of messages, then per block | daily limits on the free plan | the free plan is usually enough |
| AI assistant accounts | per person a month | usage limits, and whether inputs are used for training on that plan | when it saves work |
| Code repository | per person a month above the free plan | private repositories, required reviews | the free plan is usually enough |
| Password manager | per person a month | shared vaults, billing by year | from the second person |

If a price is in another currency, read the day's reference rate at the European Central Bank and pass it to the calculator as `usd=` (euros per one unit of that currency). The calculator's defaults are invented examples: pass a price you have read for every item.

## Three levels

Orders of magnitude, not prices:

- **Testing an idea:** a domain, one mailbox, a site on a free plan, one document of notes. The cost of a few coffees a month.
- **A first app for customers:** paid hosting, a database with backups, an AI assistant account, a password manager. Several small subscriptions; add them up.
- **A product with traffic:** a larger database, monitoring, text messages, an AI model API. From here usage decides the bill, so work it out.

Then add upkeep. A few hours a month at an ordinary hourly rate usually cost more than every tool on the second level. The calculator refuses to be comfortable with zero hours, and so should the agent: somebody updates dependencies, restores a backup and answers the customer who cannot log in.

## Charges that follow usage

A subscription is predictable. AI model APIs, text messages and data transfer grow with traffic, and sometimes with a bug.

**Costing one feature on paper:**

monthly cost = requests a month × (input units per request × input price + output units per request × output price)

Example with invented prices: an assistant answers 1,000 times a month, each answer using 2,000 input tokens and 500 output tokens. At 3 per million input tokens and 15 per million output tokens: 2 million input tokens cost 6, half a million output tokens cost 7.50, so 13.50 in total. At 50,000 answers it is 675.

Then replace the invented prices with those on the provider's list (for Claude: platform.claude.com, "Pricing"). Read there as well: the price for long prompts, the discount for batch processing of work that can wait, the price of cached prompt reads, the smallest purchase, and the rate limits. Models differ several times over in price, so test the cheapest one that does the job. The same text can count as a different number of tokens in another model: measure with the model that will be used.

Always work the sum at today's volume and at ten times it, and for the heaviest single customer.

**Four protections before the key goes into the app:**

1. A spending limit in the provider's console. Some providers switch one on by default; many need it set by hand, and some offer only alerts.
2. Alerts at 50% and 80% of the monthly budget.
3. A daily cap per customer account, which protects against bugs and abuse.
4. A look at the bill after the first week, compared with the paper sum.

## Traps

- **A free plan without backups.** Free database plans often have no automatic backups and pause a project that is not used. That is not enough for customer data.
- **A discounted first year.** Judge domains and hosting by the renewal price.
- **Import of services.** Tools from abroad usually invoice a company without VAT, and the company accounts for it at home, often even when it is VAT exempt. See `startup-taxes-europe`.
- **A personal card.** The cost is harder to book and the account belongs to a person, not the company.
- **Cloud credits.** The discount ends after a year or two and the architecture stays. Work out the cost after they expire and put that in the good scenario.
- **Prices in dollars.** A 10% move in the exchange rate is a 10% move in the bill.

## Quarterly review

Open the card statement. Next to each charge write who uses it and what happens if it is switched off. No answer: cancel. In a two-person company this takes half an hour.

## Questions for a supplier or software house, before signing

- What will running this cost a month with 100 users, and with 10,000?
- Which services are billed by usage, and what limit will you set?
- In whose name are the accounts, and who pays the invoices?
- How many hours a month do you assume for updates and fixes?
- What stops working if we end your support?
