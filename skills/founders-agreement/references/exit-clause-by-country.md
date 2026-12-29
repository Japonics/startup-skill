# Making the exit clause work, country by country

Load at step 8, when the agreement is drafted. It answers one question for each country: **if the leaver does not sign, do the others get the shares, and at what price?** Forms of transfer, majorities and duties are in `country-implementation.md` and are not repeated here.

**How to use it.** Each country section starts with the acts to open. Read the articles you rely on there, in the version that applies today, and write the page and the day into the note for the lawyer. Look up a decision by its number before you rely on it: a later one may have changed the answer. Decisions known only from commentary say so. **Nothing here is advice for one company.** A lawyer there chooses the route, and a tax adviser checks the price.

## Contents

1. Four routes and what each needs
2. pl, de, fr, nl, ee, uk, other
3. The price: what courts have accepted and refused
4. Competition after leaving
5. Insolvency, death, divorce
6. What to check before you rely on this

## 1. Four routes and what each needs

| Route | In the template | Works without the leaver if |
|---|---|---|
| Call option or irrevocable offer | `mechanism=option` | it is given in the form of the transfer, has an end date, and shares and price can be worked out from it |
| Promise to sell | `mechanism=promise` | it has the right form and a term, and a court may replace the signature |
| Duty to transfer, or redemption, in the articles | `in_articles` | every founder agreed to it, and it states grounds, price and procedure |
| Irrevocable power of attorney | `attorney` | it is tied to a legitimate reason, has the form of the transfer, and the person named is neutral |

Use a contract route **and** the articles. The contract holds the detail and the price. The articles bind the company, heirs and buyers. Two texts must not contradict each other: the lawyer reads them side by side.

## 2. Country by country

### pl: Poland

Open: [commercial companies code, KSH](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf), [civil code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf), [Supreme Court decisions](https://www.sn.pl/orzecznictwo/SitePages/Baza_orzeczen.aspx).

- **Offer.** An offer with a time limit binds until the limit passes (civil code Art. 66 § 2). For an sp. z o.o. it is given with notarially certified signatures, because the transfer needs that form (KSH Art. 180 § 1). The founders cannot give a working offer before the company is registered: a disposal of a share before that is void (Art. 16). Sign again after registration.
- **Preliminary agreement.** In the right form a court can replace the missing signature (civil code Art. 64 and 390 § 2). Claims lapse one year after the day the final contract was due (Art. 390 § 3). In a case about an option in the articles the Supreme Court applied the rules on preliminary agreements. For a conditional one, the year for naming a date ran from the day the condition was met, and a term counted from that day was enough (Supreme Court, I CSK 161/15). So the four years of vesting do not kill the clause by themselves, but write an end date all the same.
- **Power of attorney.** It needs the form of the transfer (Art. 99 § 1). The right to revoke can be waived, and the power can outlive the founder, only for reasons that follow from the underlying relationship (Art. 101). Name those reasons.
- **Redemption.** For the floors see `country-implementation.md`. In a PSA the floor is fair value (KSH Art. 300[45] § 2). A discount therefore works only through the offer. Redemption written in later covers existing PSA shares only with their holder's consent (§ 1 of the same article).
- **Company as buyer.** An sp. z o.o. may not acquire its own shares, except to redeem them and in a few other cases (Art. 200 § 1). A PSA has a wider list (Art. 300[47]).
- **Signature for the company.** With a board member on the other side, the supervisory board or a proxy appointed by the shareholders signs (Art. 210 § 1, for the PSA Art. 300[67]).

### de: Germany

Open: [GmbHG](https://www.gesetze-im-internet.de/gmbhg/), [BGB](https://www.gesetze-im-internet.de/bgb/), [federal court decisions](https://www.rechtsprechung-im-internet.de/).

- **Form.** Option, promise and transfer all go before a notary (GmbHG § 15(3) and (4)).
- **Validity of the right to buy.** The Federal Court of Justice (II ZR 71/24) confirmed that a right to remove a shareholder at will is in principle void under BGB § 138(1), and that this covers contractual rights with the same effect, such as call options. An overall view of the circumstances can justify it. The court upheld the option over a manager's small stake that was tied to the office. It said the assessment may take in common market practice and the development of start-ups, and repeated that a clause is unobjectionable in a GmbH where all shareholders work and one stops. The case was not about founders and the price was fair value with a cap.
- **For the draft.** Tie the right to the end of work, keep the list closed, treat all founders alike and write down why. That is why the template puts removal without fault on the good side.
- **Price is a separate question.** The court tested the clause and the price separately, and the exercise of the right can be reviewed again for good faith. PwC's note on the case adds that clauses at book value can be void where they fall grossly short of real value. The Kammergericht ruling in `country-implementation.md` accepted nominal value inside the first year. It does not cover earned shares.
- **Redemption (Einziehung)** needs its grounds in the articles before the founder got the share (§ 34(2)). The company buys its own shares only when they are fully paid and from free funds (§ 33).
- **Spouse.** If the shares are nearly all a founder owns and the couple lives under the statutory property regime, the spouse's consent can be needed (BGB § 1365).

### fr: France

Open: [Légifrance](https://www.legifrance.gouv.fr/) for the Code de commerce and the Code civil, [Judilibre](https://www.courdecassation.fr/recherche-judilibre) for decisions of the Court of Cassation.

- **Exclusion belongs in the articles.** Law firms report a decision of the Court of Cassation (no 25-18.171): a clause that excludes a shareholder is valid only if the articles contain it, even against someone who signed it in a pact. Read the decision by its number before you quote it. For an SAS the basis is Commercial Code Art. L.227-16.
- **What is left for the pact.** A personal, unilateral promise to sell, with a named beneficiary, a price that can be worked out and a period to exercise it. The commentators see a risk that a promise built like an exclusion is treated as one. Combine both: exclusion clause in the articles, promise in the agreement.
- **Vote.** A shareholder facing exclusion keeps the vote on it.
- **After an exclusion** the company sells or cancels the shares within six months (Art. L.227-18, as reported in the commentary).
- **Price.** A discount can be treated as a penalty that the judge may reduce (civil code Art. 1231-5). If a third party sets the price, Art. 1592 applies. A discount that punishes an employee risks the ban on fines in labour law.
- **Term.** KPMG reports that the Court of Cassation treated a pact with no express term as made for the remaining life of the company, so that notice could not end it. Write a date, and the question does not arise.

### nl: Netherlands

Open: [Civil Code (BW) Book 2](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=192) and [Book 3](https://wetten.overheid.nl/jci1.3:c:BWBR0005291&boek=3&artikel=74), [Rechtspraak.nl](https://uitspraken.rechtspraak.nl/) for decisions by ECLI number.

- **Put it in the articles.** They may oblige a holder to offer and transfer shares in described cases (BW 2:192(1)(c)). They may suspend votes and dividends until that is done (2:192(4)). The company may be irrevocably authorised to offer and transfer the shares if the holder does not (2:192(5)). A holder cannot be bound against their will: every founder agrees.
- **Price.** The default is the value set by independent experts. The articles may set another rule, again not against the holder's will (2:192(3)).
- **Contract and power of attorney.** An irrevocable power is possible if it serves an interest of the person authorised or of a third party, and a court can change it for serious reasons (3:74). Give a copy to the notary.
- **Reasonableness and fairness** can stop a party from using the clause. The Amsterdam District Court refused an investor who relied on an early-leaver price in the circumstances of that case (ECLI:NL:RBAMS:2023:6577). It upheld an offer that arose by contract, and fixed the category at the day of leaving: later breaches did not count, because the contract did not say so (ECLI:NL:RBAMS:2025:8066). The Arnhem-Leeuwarden Court of Appeal did not find a call option exercised at no value unacceptable on the facts shown (ECLI:NL:GHARL:2024:7327).

### ee: Estonia

Open: the Commercial Code (Äriseadustik) and the Law of Obligations Act (Võlaõigusseadus) in [Riigi Teataja](https://www.riigiteataja.ee/en/). The Estonian text counts: compare the paragraph with it when the English translation carries an older date.

- **Form.** Only the disposal of a share needs a notary, not the promise (Commercial Code § 149(4) and the explanatory memorandum of the ministry). Texts that ask for a notary for the promise describe an earlier version. A plain written option therefore binds, but the transfer still needs the leaver at the notary, a power of attorney or a judgment, unless the articles waive the notary (§ 149(6)).
- **Preliminary contract.** It takes the form that the law asks for the main contract (Law of Obligations Act § 33(2)). Ask how this fits with § 149(4), which asks for a notary for the disposal only.
- **Articles.** Extra conditions for a transfer go there (§ 149(3)). A clause that keeps heirs out must state a term and how they are paid (§ 153).
- **Company as buyer or lender.** Own shares only after a resolution, up to one third of the capital and from free assets (§ 162). It may not lend money for buying its own shares (§ 159).
- **Penalties** can be reduced if unreasonably high (Law of Obligations Act § 162).

### uk: United Kingdom (outside the EU)

Open: [Companies Act 2006](https://www.legislation.gov.uk/ukpga/2006/46/contents), [Powers of Attorney Act 1971, s. 4](https://www.legislation.gov.uk/ukpga/1971/27/section/4), [Find Case Law](https://caselaw.nationalarchives.gov.uk/).

- **Route.** Compulsory transfer in the articles, plus a power of attorney given as security, which is irrevocable while the obligation lasts (Powers of Attorney Act 1971, s. 4). Sign as a deed.
- **Price.** The rule on penalties reaches only a duty that is triggered by a breach. The test is whether the clause is out of all proportion to a legitimate interest (Supreme Court, Makdessi and ParkingEye, [2015] UKSC 67). The Employment Appeal Tribunal upheld bad-leaver terms for an employee who resigned: no breach triggered them, so there was no penalty (Nosworthy v Instinctif, UKEAT/0100/18). A Scottish court upheld a subscription-price clause, judged at the time of signing with legal advice taken (Gray v Braid Group, reported by Pinsent Masons).
- **Company as buyer.** Its own shares only under the procedure and from the sources the Companies Act 2006 allows (ss. 658, 690, 692 and 709). A mistake makes the purchase void.

### other

Ask these, in this order: Which form does an option need? Can it stay open for four years or more? Does a power of attorney survive death and revocation? Must the clause stand in the articles, and does every holder have to agree? Is there a minimum price for a forced purchase? Can a court reduce the price terms or strike the clause?

## 3. The price: what courts have accepted and refused

| Price | How safe | Why |
|---|---|---|
| Unearned shares at cost | usually the easiest to defend | everyone agreed at the start that the shares are earned by working |
| Earned shares kept, or bought at fair value | safe | nothing is taken |
| Earned shares of a bad leaver at a discount to an expert's value | arguable | a reason and a proportion can be shown |
| Earned shares of a bad leaver at cost | weak in de, fr and pl; more often upheld in uk and nl | the gap to real value grows each year |
| Everything back for one euro, for any reason | the clause most likely to fail | no link between the reason and the loss |

This table is our reading of the sources, not a rule. We found no Polish decision on the bad-leaver price of a founder. The Gdańsk Court of Appeal accepted nominal value for a right of pre-emption in a company owned by its employees and stressed the special facts (V AGa 165/18).

## 4. Competition after leaving

| Country | Employee | Founder who is not an employee |
|---|---|---|
| pl | written, for a set time, compensation of at least 25% of earlier pay; the ban ends if it is not paid ([Labour Code](https://api.sejm.gov.pl/eli/acts/DU/1974/141/text/U/D19740141Lj.pdf) Art. 101[2] and 101[3]) | no fixed minimum; tested against good morals and the nature of the relationship (civil code Art. 58 § 2 and 353[1]) |
| de | compensation of at least half the last pay ([HGB § 74(2)](https://www.gesetze-im-internet.de/hgb/__74.html)) | for a managing director not a condition as such; the ban is tested under BGB § 138. If compensation was promised, its loss after a breach can be agreed (Federal Court of Justice, II ZR 99/22) |
| fr | paid | if the shareholder was an employee when signing, the ban in the pact needs payment too (Court of Cassation, no 10-13.824) |
| nl | written, conditions in [BW 7:653](https://wetten.overheid.nl/jci1.3:c:BWBR0005290&boek=7&artikel=653); a court may limit the ban or award compensation. Read the article on the day: tighter limits on length and pay have been proposed. If it asks for them, the clause needs them | contract law and reasonableness |
| ee | written, at most one year, reasonable monthly pay (Employment Contracts Act § 24) | ask |
| uk | void unless it protects a legitimate interest and is reasonable (case law). Look for a statutory limit among the [bills](https://bills.parliament.uk/) and on [Acas](https://www.acas.org.uk/) before you fix the length | the same test: ask a solicitor how strictly it applies between shareholders |

A founder can be both. Check the contract, not the title.

## 5. Insolvency, death, divorce

- **Insolvency.** Do not list it as a bad-leaver reason. In Poland a clause that changes or ends a legal relationship because of a bankruptcy filing is void (Bankruptcy Law Art. 83). The Dutch power in the articles expressly also works in insolvency (BW 2:192(5)).
- **Death.** A clause against heirs works from the articles and only with terms of payment: KSH Art. 183 § 1, Commercial Code (ee) § 153.
- **Marriage.** Polish shares bought with joint money usually belong to both spouses, and the articles may keep the spouse out (KSH Art. 183[1]; family code Art. 31). Ask early: a spouse's consent is simple to get today and hard in a divorce.

## 6. What to check before you rely on this

- The French decisions above are known from commentary. Read them on [Judilibre](https://www.courdecassation.fr/recherche-judilibre) by number. For the one on pacts without a term, ask the lawyer for the number.
- French civil code Art. 1843-4 (price set by an expert): ask whether it overrides a formula in the pact.
- Whether an irrevocable Polish offer for a number of shares fixed only later is certain enough: the lawyer decides. The promise is the fallback.
- Estonia: compare § 33 and § 162 of the Law of Obligations Act, § 24 of the Employment Contracts Act and § 149 of the Commercial Code with the Estonian text that applies on the day of signing.
- Netherlands and United Kingdom: whether the rules on non-compete clauses have changed (see section 4). If they have, a clause for an employee that was drafted on the older rule is rewritten before anyone signs.
