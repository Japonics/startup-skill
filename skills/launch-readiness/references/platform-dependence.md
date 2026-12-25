# Dependence on a platform or an AI model

Load this for step 8. A startup is assembled from other companies' blocks: a cloud, a database, payments, an app store, a builder, an AI model. That is sensible. The task is to know which block could slip out and what happens then.

## It happens in the ordinary course of business

- **A payment platform closes.** Lemon Squeezy announced that it closed new sign-ups and would stop processing payments on a fixed day, with no extension ([its announcement](https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy)). Every store had to move its customers and subscriptions within months.
- **An AI model is retired.** Model suppliers publish a minimum notice period and a list of retirement dates, and after the date requests fail. Notice for preview models is much shorter than for generally available ones, and cloud platforms that resell a model set their own dates. Read the supplier's page ([OpenAI](https://developers.openai.com/api/docs/deprecations), [Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations)), write down the notice period and the date for the exact model in use, and compare it with the time a switch would take you.
- **A payment method ends.** giropay, once common in Germany, no longer takes transactions ([Stripe documentation](https://docs.stripe.com/payments/giropay)).
- **An interface is replaced.** Supabase is replacing its legacy JWT-based API keys with a new kind ([its documentation](https://supabase.com/docs/guides/api/api-keys) has the timetable).

Notice can be shorter. The cookbook quotes Peter Steinberger, creator of the OpenClaw project, saying he had about a day's notice of a change to subscription rules at his main model supplier, and concluding that a supplier's business model becomes yours. That is one side of one story. The useful part is the question: how does this supplier make money, and what would make them change the terms?

## Four questions for every dependency

List every service the product stops without. For each:

| Question | Good answer | Bad answer |
|---|---|---|
| Do we hold the data ourselves? | we download it weekly | only they have it |
| Does anyone else do the same thing? | at least two companies | nobody |
| How long would switching take? | we know, because we tried | "a week, probably" |
| Could the price double? | the margin can take it | the company stops earning |

Two bad answers for a service that revenue depends on: the exit plan is written this week. For a note-taking tool, ignore them.

## The exit plan

One page per service, starting with the one whose loss would hurt most.

```bash
python3 scripts/cookbook_tool.py run platform-dependency service="..." stops="..." share="..." data="..." other="..." time="..." bridge="..." trigger="..."
```

| Field | What to write | Example |
|---|---|---|
| `service` | the service | payment provider |
| `stops` | what stops and how soon | new purchases at once, renewals from the first of the month |
| `share` | share of revenue or customers that depends on it | about 90% of revenue |
| `data` | what we must hold ourselves and how often we download it | customers and subscriptions, weekly |
| `other` | the second option | another provider, account opened and verified |
| `time` | how long switching takes | 5 working days, tried in a drill |
| `bridge` | how we work in the meantime | invoice and bank transfer, message to customers ready |
| `trigger` | when we leave | a price rise above 30%, or terms that exclude our product |

Add a named person, the date of the last drill and a review in six months. Save it as `startup/launch/exit-plan-<service>.md`.

Typical plans:

| Dependency | What to hold yourself | Second option | Trap |
|---|---|---|---|
| Payment provider | customer and subscription list, invoices | a second provider, verified in advance | saved cards and mandates may not move. Ask before you start. An unverified spare account gives you nothing. |
| Merchant of record | the same, plus tax reports | another merchant of record or your own provider with VAT handled by you | the customer relationship sits with them |
| Database and sign-in | regular dumps, uploaded files, a tested restore elsewhere | a managed Postgres at another company | users may need to reset passwords |
| Hosting | the code in your repository, build instructions | another host, deployed once as a test | platform-specific features in the code |
| AI app builder | code synced to your repository, database export | ordinary hosting plus a developer | some builders cannot export code at all |
| No-code platform | data exports | a rebuild from the description | the application logic does not leave |
| AI model | prompts, test set, knowledge files | a second model, tested quarterly | behaviour changes even when the interface is the same |
| App store | customer emails collected with consent | a web version | store rules and review times |
| One sales channel | email addresses, with consent | a second channel | all customers arriving from one site |
| Domain registrar | registrant is the company, transfer code obtainable | another registrar | a private person as registrant |

## An AI model needs its own approach

A new model can answer the same prompt differently. Changing the model name takes a minute. Checking that the product still works takes much longer.

1. **Collect 20 real tasks** with the expected result, including hard ones and ones where the model should refuse. No personal data in the set.
2. **Keep prompts and knowledge yourself**, in files in the repository, with the date of each change.
3. **Name the model in one place in the code.** A change of supplier is then one fix instead of thirty.
4. **Once a quarter, run the tests on a second model.** Note the result, the cost and the time.
5. **Sign up for retirement notices** at an address somebody reads, and check the provider's deprecations page when planning.
6. **Avoid preview models in production.** Their notice periods are the shortest.
7. **Know the cost per customer.** If the model's price doubled, what is left of the subscription?

The cookbook quotes Max Junestrand of Legora saying that having their own tests lets his company switch models on results. A small company can do the same in a spreadsheet.

Example (made up): a tool that writes property descriptions costs €29 a month and uses €5 of model calls per customer. If the supplier doubles its price, €19 is left before other costs. At a €12 subscription the same rise leaves €2, and the product depends on a price list it cannot influence.

## When dependence is fine

Before the first customers, do not build spare systems. Two clouds and three models "just in case" cost time that belongs to customers. Three things are enough at this stage: a copy of your data, accounts in the company's name and a tool you can leave. A tool that cannot be left can still be a fair price for a quick test, as long as that is written down as a decision.

## What to watch for

- Do not promise customers more than your suppliers promise you. Compare your terms and any uptime promise with theirs.
- A discount for a three-year contract is also a closed door. Count it with the cost of leaving.
- A free plan can end or change. Free database projects may be paused when idle.
- Where is the data? A supplier that stores personal data outside the European Economic Area needs a transfer basis. `data-processing-agreement` covers it.
- The exit plan is tested once. "A week, probably" becomes a number only after a drill.
