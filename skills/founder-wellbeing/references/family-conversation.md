# The conversation with family

Load this for Path F. The section on debts and property comes from a cookbook article that has not yet been reviewed by a lawyer. It is general information to prepare questions, not advice for anyone's marriage or debts.

## Contents

- Why before, and why again
- Preparing the conversation
- The agreement card, point by point
- A job and a company at once
- Debts and joint property, by country
- Money from family
- During the venture
- Things to watch for

## Why before, and why again

A company changes life for everyone at home, and usually only one person was asked. The people at home will be the founder's main support anyway: in the Startup Snapshot survey of more than 400 founders, 76% said they turn to a spouse or family, 49% to co-founders and 10% to investors. (An industry survey; the page does not say how respondents were recruited, and people affected by a subject are more likely to answer.) It is easier to support something one agreed to beforehand.

This also applies without a partner. The conversation is with anyone who will feel the lack of the founder's money or time: parents, a grown-up child, a flatmate.

If the company already exists and the conversation never happened, it is not too late. Start with "I should have asked you before. I am asking now."

## Preparing the conversation

1. **Set a time.** Two hours, no phones. Not in the middle of an argument about money.
2. **Start with the other person's fears.** "What are you most afraid of?" Write it down and do not answer straight away.
3. **Show the worst case first.** The amount, the debts, the number of months without pay. Only then the plan.
4. **Fill in the card together.** Point by point, out loud. Where it sticks, write "to be agreed" and a date.
5. **End with a date.** Talk again in a quarter, also when everything is going well.

An opening the founder can adapt:

```text
I want to start a company and I need your view before I decide. The worst case looks like this: we lose (amount) and for (number) months I bring home no pay. I will not touch (what). I stop if (what) has not happened by (date).

What are you most afraid of? What would have to be on this list for you to be able to live with it?
```

What the agent does here: helps the founder work out the worst case in real numbers, drafts the card, and prepares the questions for a lawyer. What it does not do: tell the founder what their partner should accept, take a side, or predict how the conversation will go.

To work out the worst case, the founder needs two figures: what the company can lose, and how many months the household can run without the founder's pay. The second is savings that are really available, divided by monthly living costs minus the income that is certain. Use `runway-and-unit-economics` for the calculation. The common advice to "save six or twelve months" is a rule of thumb; the cookbook's authors found no evidence behind a particular number.

## The agreement card, point by point

```bash
python3 scripts/cookbook_tool.py run talking-to-family money="..." untouched="..." sign="..." hours="..." care="..." stop="..." review="..."
```

| Field | What to decide | A good entry | A weak entry |
|---|---|---|---|
| `money` | The most the household can lose | "EUR 8,000 from the savings account" | "what we can afford" |
| `untouched` | What is not touched whatever happens | "a six-month cushion, the children's money" | "the essentials" |
| `sign` | What is not signed without talking first | "guarantees, promissory notes, a loan against the flat" | "big things" |
| `hours` | Time that belongs to home only | "every day 17:30 to 20:00 and all of Sunday" | "more time together" |
| `care` | Who takes over home and care, and when | "Jonas mornings, me evenings, Saturdays in turn" | "we share" |
| `stop` | When the founder stops | "on 30 June without five paying customers, or when the money is spent" | "if it does not work" |
| `review` | When they return to the page | "the first Sunday of each quarter" | "now and then" |

The card ends with two sentences that matter as much as the fields: either person may ask to talk sooner without giving a reason, and changing any point needs everyone's agreement.

The stop condition is the hardest line and the most useful. It needs a date and something countable. Write it while calm, because at the deadline the founder will want to move it. Moving it is allowed, by agreement, at the review.

The card is a private understanding between people who live together. It is not a contract and has no effect on creditors or on property law.

## A job and a company at once

Quitting on day one is not the only way. In a US study of more than 6,300 people, companies started alongside a job failed about a third less often than those whose founders quit first (Raffiee and Feng, 2014, as cited in the cookbook). Part of the difference may be that more cautious people choose that route. It is one study from another labour market.

Before starting alongside a job, the founder checks their employment contract for a non-compete clause, a duty to report other work, and who owns what they create. Those rules differ by country and contract: see `ip-and-open-source` and, for the form of the business, `company-formation`.

## Debts and joint property, by country

The question a partner most needs answered: if the business fails with debts, can a creditor reach what we share, or what is mine?

Two things decide it. The first is the form of the business: a sole trader's business debts are usually the person's own debts, while a limited company separates business debts from the home, with exceptions. The main exceptions are a guarantee the founder signed privately and directors' liability, for example when insolvency is reported too late. The second is the marital property regime, which differs across Europe.

The table gives the outline. Before the founder signs or decides anything, open the act or page in the last column, read the rule that applies on that day, and note the page and the day. The [European e-Justice Portal](https://e-justice.europa.eu/topics/family-matters-inheritance/property-marriage-civil-partnerships/matrimonial-property-regimes_en) describes the regime of every EU country. Not reviewed by a lawyer.

| Country | Default without a marriage contract | What a creditor can reach, in outline | Read it here |
|---|---|---|---|
| pl | Joint property | For a debt taken on with the spouse's consent, joint property too. Without consent: the debtor's own property and income, and for business debts the assets of the business. Separate property is agreed before a notary and works against a creditor only if the creditor knew of it | [Family and Guardianship Code](https://api.sejm.gov.pl/eli/acts/DU/1964/59/text/U/D19640059Lj.pdf), Art. 41 and 47 |
| de | Community of accrued gains (Zugewinngemeinschaft): each spouse keeps their own assets | As a rule each spouse is liable only for their own debts, with their own assets, except for the family's everyday needs. Whoever signs a loan or guarantee is liable themselves. A spouse needs the other's consent to dispose of all or nearly all of their assets. Other regimes need a notarial contract | [e-Justice Portal, Germany](https://e-justice.europa.eu/topics/family-matters-inheritance/property-marriage-civil-partnerships/matrimonial-property-regimes/de_en) |
| fr | What is gained during the marriage is common | Creditors can reach common property. For a guarantee or loan signed without the other spouse's agreement, only the signer's own property and income | [e-Justice Portal, France](https://e-justice.europa.eu/topics/family-matters-inheritance/property-marriage-civil-partnerships/matrimonial-property-regimes/fr_en) |
| nl | Limited community of property. Older marriages can be under the full community: ask for the date of the wedding | A creditor of a sole trader (eenmanszaak) can take the founder's own things **and** the common ones, also when the business is older than the marriage. What changes is how much. Debt that belongs to the community, as a rule from a business started during the marriage: all of the common goods. Private debt, as a rule from a business owned before: only half of the proceeds of a common item, and the other spouse may buy that item by paying half its value. What the partner owned before the marriage or inherited stays out of reach, unless the partner signed too. A marriage contract before a notary can change this | Burgerlijk Wetboek [1:94](https://wetten.overheid.nl/jci1.3:c:BWBR0002656&boek=1&artikel=94), [1:96](https://wetten.overheid.nl/jci1.3:c:BWBR0002656&boek=1&artikel=96) |
| ee | Joint property | For ordinary debts: the debtor's own property and half the value of the joint property. If that is not enough, a creditor can ask for the joint property to be divided | Family Law Act, § 24 and 33, in [Riigi Teataja](https://www.riigiteataja.ee/en/) |
| uk | No community of property | Marriage does not make one spouse responsible for the other's debts. Under a joint credit agreement each may be liable for the whole amount | [StepChange](https://www.stepchange.org/) |
| other | Ask | Which regime applies without a contract; what a creditor can reach; whether a guarantee needs the spouse's consent; from when a marriage contract works against creditors. Start at the European e-Justice Portal's pages on matrimonial property regimes | e-Justice Portal |

Three cautions to give with the table:

- The law that applies to a marriage decides, and for couples who married or moved abroad that may be another country's law.
- Unmarried couples usually have separate property, and a joint loan or a jointly owned home ties them together all the same.
- A signature changes everything. In every row, the person who signs a guarantee, a promissory note or a loan is liable for it.

**See a lawyer or notary** before signing a guarantee, a promissory note or a loan secured on the home, and before choosing or changing a property regime. Bring the draft contract, a list of shared property and loans, and the marriage contract if there is one. The question to ask: what do we lose in the worst case?

The card's line "we do not sign without talking first" exists for this.

## Money from family

Simon Squibb, an entrepreneur and investor, advises telling relatives openly that they may lose everything (a talk cited in the cookbook; one person's view). The cookbook adds:

- A written contract: is it a loan or a share, the date, what happens if the company fails.
- Ask an accountant whether a loan or gift must be reported and taxed. The rules differ in every country, and some have reporting deadlines.
- Do not take an amount whose loss would change that person's life.
- A relative who becomes a shareholder appears in the cap table: see `cap-table-and-terms`.

## During the venture

The conversation is not one event. At each quarterly review:

1. Read the card aloud. What happened to each line?
2. Money: how much of the agreed amount is gone, and how many months are left at home?
3. Time: were the hours for home kept? If not, which week broke them and why?
4. The stop condition: closer or further? Does either person want to change it?
5. One thing each person needs for the next quarter.

Between reviews: if things are worse than planned, say so in the same week. A hidden debt hurts more than a debt.

## Things to watch for

- **A "let's see" agreement.** That is no agreement. Write the amount and the date.
- **Protecting them with silence.**
- **Illness at the beginning.** For people who work for themselves, sick pay may not start on day one or may not exist. See `references/noticing-your-state.md` and include the answer in the cushion.
- **The partner as the only listener.** They carry the same worry. A second person to talk to, such as another founder, takes weight off the household.
- **Using the card as a weapon.** It is for looking at together. If the conversations turn into fights about the card, a couples counsellor or mediator is the right person, not a better template.
