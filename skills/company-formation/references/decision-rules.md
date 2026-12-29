# Decision rules

How to get from a founder's situation to a legal form. The rules are editorial judgement built on the cookbook and the sources in `sources.md`, not law. Where a rule rests on a statute, the country reference cites it.

## Contents

- The four questions a legal form answers
- When to form
- Choosing between the forms
- Investors, shares and vesting
- What a company does and does not protect
- Worked example (made up)
- Common mistakes

## The four questions a legal form answers

1. **Who pays the debts.** In your own name: you, with everything you own. In a limited company: as a rule the company, with exceptions for directors (below).
2. **How ownership is divided.** Only a company has shares to split, vest, sell or pledge.
3. **What it costs to keep.** Full accounts, annual filings, sometimes a minimum salary or minimum contributions for the owner.
4. **Whether an investor can join.** Nobody can invest in a sole trader.

Names and amounts differ by country. The choice is the same everywhere: trade in your own name, or form a company.

## When to form

Form a company when one of these is true. Until then, forming one is a monthly cost with no benefit.

| Trigger | Why it forces the question | Evidence to ask for |
|---|---|---|
| A co-founder | Without shares there is nothing to split and nothing to vest. Work done "for the future company" by two people with no entity and no agreement is the classic source of disputes about who owns the code. | names, what each brings |
| A first larger contract | The customer wants a counterparty that will exist next year, and the founder wants liability capped. | the draft contract, its value, liability clause |
| An investor, accelerator or grant | Money goes into an entity. The terms may name the form or the country. | the term in writing |
| Real liability | A mistake could cost a customer much more than the founder owns. | what the worst plausible error costs |
| A hire | An employee needs an employer. | the planned start date |
| Leaving a job with a non-compete or IP clause | Not a reason to form, but a reason to read the employment contract first. | the contract |

Not triggers: wanting a company name on a slide; an advert for cheap registration; applying to an accelerator (Y Combinator's FAQ says incorporation is not needed to apply and that it helps accepted founders incorporate); "to look serious" to people who are not yet customers.

**If none applies.** Test in your own name where your country allows it. Write down the trigger that will change the answer and review it at the next validation milestone.

**If the founder has a job.** Employment often provides health cover and pension years while the company earns nothing. Check the contract for a non-compete and an invention clause before anything is registered, and ask `startup-taxes-europe` how a company alongside a job is insured.

## Choosing between the forms

Work down the list and stop at the first rule that decides.

1. **A written requirement from an investor, accelerator or grant body decides.** Record who, what and by when. Everything else adapts to it.
2. **Two or more owners: a limited company.** Then choose the variant by rule 4.
3. **One owner:**
   - testing with small sales and low risk: own name (the smallest scheme the country offers);
   - paying customers and low risk: sole trader, with a note on what would trigger a company;
   - a mistake could cost a customer a lot: a one-person limited company, after checking what the sole owner pays in social insurance in that country;
   - looking for co-founders or an investor within a year: a limited company now is defensible, because moving contracts, accounts and IP from a person to a company later costs more the longer it waits.
4. **Will shares change hands often** (vesting, several angels, employee options, further rounds)?
   - Yes: prefer the form in which a change of shareholder is cheap and the articles are flexible. In France that is usually the SAS. In Poland the PSA was designed for it. In Germany and the Netherlands there is one mainstream form (GmbH or UG, BV) and the work goes into well-drafted articles and a shareholders' agreement, with the notary's cost per transfer priced in.
   - Probably not: the ordinary limited company (sp. z o.o., GmbH, SARL or SAS, BV, OÜ, Ltd).
5. **Light variant or full one** (UG or GmbH in Germany). The light variant trades capital for constraints: cash only, a compulsory reserve, a name that shows the capital. Choose it when the full GmbH capital would otherwise delay the start, and plan when to convert.
6. **Online template or individual articles.** The template is right for one owner, or for co-founders who already have a signed founders' agreement and accept that the articles will be amended before a round. Individual articles are right when vesting, leaver terms, share classes or approval rights must sit in the articles to be enforceable. Ask the lawyer which terms can live in a separate agreement in this country.

**Tie-breakers.** When two forms are close, prefer the one more common among startups in that country: more lawyers, accountants and investors know it, and standard documents exist. Tax rate is the last tie-breaker, not the first, because rates change each budget and the form stays.

**Capital to pay in.** Statutory minimum, plus set-up costs, plus three months of fixed costs (accountant, address, tools) if the company has no revenue yet. Record whether founders' extra money goes in as capital, a capital reserve or a loan: the difference matters when a founder leaves and when an investor arrives, and it is a question for the accountant.

## Investors, shares and vesting

Four checks. The mechanics of the split itself belong to `founders-agreement`.

1. **Entry of a new shareholder.** What form does a transfer or a new issue take, who must attend, what does it cost? Germany requires notarial form for every share transfer (GmbHG s. 15(3) and (4)). A Polish sp. z o.o. needs notarially certified signatures; a PSA needs documentary form and an entry in the outside register. A Dutch BV needs a notarial deed ([BW 2:196](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=196)). Elsewhere ask the lawyer for the form. Everywhere ask for the cost of one transfer in euro.
2. **Vesting and leavers.** European company law generally has no ready-made "unvested shares return automatically" mechanism. The usual construction is the reverse of the US one: founders hold all their shares from day one and promise in the articles or a shareholders' agreement to sell part of them back if they leave early. Whether that promise is enforceable, in what form it must be made and what minimum price the law imposes differ by country. In Poland a forced redemption has a statutory minimum price, and in a PSA it is fair value. So "bad leaver gets nothing" may not be available. Say this to founders who copied a US vesting clause.
3. **Work as payment for shares.** Usually not possible towards share capital (Polish sp. z o.o.; German UG accepts cash only). The Polish PSA allows contributions of work, though not from the online template. A French SAS can recognise contributions of skill. Where it is not possible, the founder who brings work buys shares at nominal value and vests.
4. **Tax schemes that end when a fund joins.** Some small-company schemes require all shareholders to be individuals (the Polish "Estonian CIT") or a minimum share held by individuals (the French reduced rate). An investor that is a company or fund ends them. Flag it and hand to `startup-taxes-europe`.

**Employee options.** Each country has its own regime with conditions, and several are tied to the form (in Poland to shares of an SA or PSA). If options are planned within two years, choosing the form without checking this is a mistake that costs a conversion later. Hand over to `first-hire`.

**US investors.** A US fund or accelerator may ask for a US parent. Do not build that in advance: see `us-parent-and-flip.md`.

## What a company does and does not protect

- A **shareholder** usually risks only what they put in.
- A **director** has less cover. In many countries a director is personally liable for filing for insolvency too late, for unpaid tax or contributions in some circumstances, and for contracts signed before the company was registered. EU law requires every Member State to make directors, when insolvency is likely, have due regard to creditors' interests and to the need to act to avoid it (Directive (EU) 2019/1023, Art. 19). National law sets the deadlines and the personal liability. Polish board members are liable secondarily when enforcement against the company fails (KSH art. 299, art. 300¹³² for a PSA). A German UG must call its shareholders together as soon as illiquidity threatens (GmbHG s. 5a(4)).
- A **bank or landlord** will often ask for a personal guarantee, which removes the protection for that debt.
- In a startup the shareholder and the director are usually the same person. The protection is real against ordinary commercial risk and weak against running out of cash without acting. Hand cash forecasting to `runway-and-unit-economics`.

## Worked example (made up)

Lena and Tomas live in Vilnius and build an app for dental practices. Lena has €5,000; Tomas will work on it full time for a year without pay. They expect a first paying clinic in four months and want to apply to an accelerator in the autumn.

- Triggers: a co-founder (yes), an investor in sight (possible). A company is justified now.
- Rule 2: two owners, so a limited company. Rule 4: shares will change hands (vesting, possibly an accelerator), so the flexible route.
- Lithuania is not one of the six countries, so the "other" method applies: five facts from the national register, two questions to an accountant. Each is marked unknown until found.
- Work cannot usually pay for share capital. Tomas pays a small sum for his shares, and his year of work is secured by vesting in a founders' agreement, signed before the articles.
- Lena's money: part as capital, part as a loan to the company, recorded separately. Which split is better is a question for the accountant.
- The accelerator: nothing to form in advance. If it later requires a US parent, that is a separate decision with two advisers.

Decision: a limited company in Lithuania, individual articles reviewed by a lawyer, after the founders' agreement is signed. Unknown: cost of a share transfer, sole-director contributions, bookkeeping price.

## Common mistakes

- **Registering to feel started.** The company then needs bookkeeping in months with no activity.
- **A template with co-founders and no agreement.** It registers in days and leaves no answer when one founder leaves.
- **Choosing by the corporate tax rate.** See tie-breakers.
- **A company abroad because it is cheaper.** Tax follows where the business is run: `foreign-company-and-tax-residence.md`.
- **Moving from own name to a company late.** Every contract, account, domain and licence has to be transferred, and customers have to agree.
- **One euro of capital and an empty account.** The first invoice from the accountant cannot be paid, and the director is already at risk.
- **Waiting for EU Inc.** Nobody can plan on a form that no register offers: read the stage in `eu-inc-status.md`.
- **Adding a 1% shareholder to change the social-insurance status.** It is often challenged, and that person gets real rights in the company.
