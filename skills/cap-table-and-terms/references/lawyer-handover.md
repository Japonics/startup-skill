# Handing over to the lawyer and the tax adviser

Load this in workflow step 7. This skill's result is a model and a list of questions. A lawyer who has handled rounds on the founders' side decides what to sign. The cookbook articles on convertibles and term sheets are still waiting for a lawyer's review, and so is everything in this skill that rests on them.

## When, exactly

| Moment | Who | Why now |
|---|---|---|
| Before signing a letter of intent or term sheet | Lawyer | Binding points (exclusivity, costs, confidentiality) bite from signature, and the rest is hard to reopen |
| Before taking money on any convertible | Lawyer and tax adviser | Form (notary), consent of existing owners, and how the money is taxed and booked |
| Before promising shares or options to an adviser or employee | Lawyer and tax adviser | Form of the grant and tax at grant, vesting and sale |
| When the investor is in another country | A lawyer on each side | Governing law, where disputes go, withholding and relief conditions |
| When investor tax relief is expected (SEIS, EIS, INVEST or a national scheme) | Tax adviser | The instrument and the dates decide whether relief survives |
| When the table and the register disagree | Lawyer | Ownership must be corrected before a round |
| When a loan falls due and no round is in sight | Lawyer, urgently | A repayment demand can trigger insolvency duties: see `exit-or-shutdown` |

## What to bring

1. The company's articles and any shareholders' or founders' agreement.
2. An extract from the official register and the share register or shareholder list.
3. The cap table file and the model output from `scripts/cap_table.py`, with its input file.
4. Every convertible, option and adviser agreement already signed, and every unwritten promise, listed.
5. The term sheet or draft instrument, and the public template it was compared with.
6. The term sheet review (`startup/funding/term-sheet-review.md`) with differences marked.
7. The three things the founders care about most, in order.
8. Grant, loan and accelerator agreements that mention shares or change of control.

Use `assets/lawyer-brief-template.md`.

## Questions for the lawyer

Form and validity
- Does this instrument need a notary in our legal form, and at which moment: signing, conversion or both?
- Who must vote for the new shares and by what majority? Do existing holders have a statutory right to subscribe, and how is it waived?
- What makes the conversion actually happen if one owner refuses to sign?
- Which points of this term sheet bind us from signature?

Economics
- Does our model match the document's definitions of capitalisation, cap and conversion price? Where does it differ?
- How is the liquidation preference implemented in our legal form (share class, articles, shareholders' agreement), and does it hold against a later buyer?
- How is anti-dilution delivered, and is that mechanism valid here?

Control and founders
- Which consent matters are unusual for a round of this size in this country?
- Are the leaver events and prices enforceable here? Is reverse vesting built in a way that works under our law?
- What personal liability do founders take on through warranties, and how is it capped?
- Is the non-compete enforceable, and does it require compensation?

Process
- What is unusual in this document, and what costs the most if the company sells badly?
- What will the whole round cost in legal and notarial fees, and who pays if it falls through?
- What is the realistic timetable to money in the bank?

## Questions for the tax adviser

- How is money received under this instrument treated for the company: loan, capital or income? Is there a transfer or stamp tax on it?
- Is interest on a convertible loan deductible, and is there withholding if the lender is abroad?
- What must the company do, and avoid doing for the next three years, so that investors keep their relief?
- When are founders or employees taxed on shares that vest or options that are exercised?
- If founders hold through personal holding companies, what changes?

## What this skill will not do

- Say a clause is valid, enforceable or "market" in the founder's case.
- Draft the final instrument, shareholders' agreement or articles.
- Give tax treatment as fact.
- Fill in a third party's template for signature without a lawyer. It can prepare a comparison and a first draft of commercial terms for the lawyer to finish.

## If the founder cannot afford a lawyer

Say plainly that signing an investment document without one is the expensive option. Then offer what helps: national startup associations sometimes list firms with fixed-fee packages; some investors agree that the company pays the founders' counsel up to a cap from the round (the Startup Poland template's notes mention this practice); university law clinics and accelerator office hours can review a term sheet. Founders who have closed a round in the same country are the fastest route to a good lawyer: Founders Dojo (https://japonics.io/startups/founders-dojo) is one place to ask them.
