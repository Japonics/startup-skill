# When a founder leaves

Load at step 7, with `country-filings.md`. A company lawyer checks the separation terms, and a tax adviser the price and any payment, before anyone signs or pays.

## Contents

1. Three roles, three endings
2. The order of work: 48 hours, a week, a month
3. Leaving the board
4. The shares
5. Work, rights and access
6. Separation terms: what to agree
7. What to tell the team, customers and others
8. If you are the one leaving
9. Mistakes
10. A worked example (made up)

## 1. Three roles, three endings

| Role | How it ends | What remains if it is forgotten |
|---|---|---|
| Board member or director | resignation or removal, then a filing | a signature for the company, a name in the public register, possibly liability |
| Shareholder | sale or cancellation of shares | a vote, a share of profit, a say in a sale of the company |
| Person doing the work | end of contract and handover | passwords, customers, knowledge in one head |

Start by asking which roles end, and when. There is a good middle way: someone stops working and leaves the board but keeps the shares they have earned.

Paul Graham noted in 2006 that roughly a fifth of the startups Y Combinator had funded by then had lost a founder, and that this need not kill the company. A departure handled in order is survivable.

## 2. The order of work

The cookbook checklist (tool id `when-a-founder-leaves`) has thirteen items in three groups. The order matters.

**First 48 hours**

1. The last working day, written and confirmed by both.
2. Read the articles and the founders' agreement: vesting, price, deadlines. The window for using a buyback right can be short.
3. A second administrator on every account before anyone loses access.
4. The team told by both people in one joint message.

**First week**

5. A list of tasks, customers and passwords, each with a new owner.
6. Rights to code, designs and brand transferred to the company in writing.
7. Resignation from the board in writing, dated.
8. Powers of attorney, bank access and company cards withdrawn.

**First month**

9. The board change filed with the register within the country's deadline.
10. Shares bought back in the required form; the company notified; the list of shareholders updated.
11. Company register and beneficial-owner register checked and updated.
12. Guarantees, leases and loans in the leaver's name settled.
13. A final settlement signed: sums, dates, confidentiality, what is said publicly.

Item 3 before item 8, always. The domain, the app store account and the payment provider are often tied to one person and one phone. Recovering an account without that person's help can take weeks.

## 3. Leaving the board

- A board member can usually resign by a written statement to the company. Leaving suddenly without a serious reason may create liability for damage, so agree a date.
- Check who remains. If nobody would, appoint a successor first; the law may set extra conditions. In a Polish sp. z o.o., a resignation that would leave the board empty must be addressed to the shareholders together with a notice calling a shareholders' meeting, and takes effect the day after the date set for that meeting (commercial companies code, Art. 202 § 6).
- Check how the company signs. If two signatures are required and one person remains, the company may be unable to sign anything until the rule is changed.
- File the change. Until then the old name is what banks and counterparties see.

Removal against the person's will is a legal step with its own procedure in each country. Lawyer first.

## 4. The shares

1. **How much was earned.** With vesting: run the calculator in `founders-agreement`. Without anything written: the leaver owns all their shares, and a buyback is a negotiation, not a right. Say so plainly.
2. **Which category of leaver**, if the agreement has them, and who decides.
3. **Price and payment.** Per the agreement. If there is none: a valuation both accept, instalments, and what secures them. Tax adviser before fixing it.
4. **Form.** A notary in some countries, a written form in others (see `country-filings.md`).
5. **Notify the company** and update the list of shareholders.
6. **Register**, where the law requires it.
7. **Tax and duty** on the transfer itself and for the seller.
8. **Beneficial owner.** If the person who controls the company, usually with more than 25%, has changed, update that register.

If the remaining founders cannot buy: agree how the kept shares vote on a sale of the company, a right of first refusal for the others, and drag and tag terms. A large stake held by someone outside the company with no rules is what investors ask about first.

US advice on departures assumes US vesting, where unearned stock returns to the company automatically. In a European company each outcome (the board seat, the votes, the shares) has to be agreed and carried out in the required form.

## 5. Work, rights and access

- **Handover register** (`assets/handover-register.md`): tasks, customers, suppliers, accounts, secrets, each with a new owner and date. Customer names as initials or company names only.
- **Rights.** Whatever the leaver made that is not yet the company's is transferred in writing in the form national law requires. If the leaver wrote the product and never transferred it, this is the most important paper in the whole process: lawyer.
- **Access.** Add the new administrator, test their login, rotate shared secrets, then remove the leaver. Record the date for each account.
- **Devices and data.** Return of equipment; deletion of company data from personal devices, confirmed in writing.
- **Personal data.** A leaver who keeps a copy of the customer database creates a data protection problem for the company and for themselves.

## 6. Separation terms: what to agree

Template: `assets/separation-heads.html` (company in Poland: `separation-heads.pl.html`), filled and exported with `scripts/document.py`. It is a list, and nobody signs it. When the points are agreed, `assets/founder-exit-agreement.html` (Polish law: `.pl.html`) turns them into a draft contract for the lawyer. Points:

| Point | Question |
|---|---|
| Dates | last working day; date each role ends |
| Shares | earned, bought back, price, who buys, instalments, form and date of transfer |
| Kept shares | voting commitment on a sale, first refusal, drag and tag |
| Money owed | unpaid salary, expenses, founder loans in both directions |
| Guarantees | personal guarantees, leases and loans in the leaver's name: release or replacement, with the bank's or landlord's consent |
| Rights | transfer of code, designs, brand; confirmation nothing is withheld |
| Access and property | handover completed, equipment returned, data deleted |
| Confidentiality | what, for how long |
| Competition and solicitation | what applies after leaving, whether it is paid (see `founders-agreement`, decision 11) |
| Liability | what each releases the other from, and what cannot be released by law |
| Communication | the agreed sentence for team, customers, public profiles; no disparagement, both ways |
| References | what each will say if asked |
| Disputes | mediation first, then which court |

Four points decide whether the exit agreement protects both sides:

- **Order.** Price paid, shares passed, then claims settled. A leaver who gives up claims first has nothing left to press with.
- **Company's signature.** The leaver never signs for the company. In Poland, with a board member on the other side, the supervisory board or a proxy appointed by the shareholders does (KSH Art. 210 § 1).
- **What stays.** Wages an employee cannot give up, rights of creditors and the tax office, intentional harm, and facts someone kept quiet. A sale of the company under discussion is such a fact.
- **Time.** Give several days to read it. A signature under pressure or in illness is open to attack.

Whether the buyback right in the old agreement holds, and at what price, is in `exit-clause-by-country.md` of the skill `founders-agreement`.

## 7. What to tell the team, customers and others

Principles: short, joint, early enough that nobody hears it elsewhere, and true.

**Team**, the same day, both present or both signing:

> From [date], [name] will no longer work at [company]. [One sentence of true reason, or none.] [Name] takes over [areas]. Nothing changes in [pay, projects, plans] for you. Questions to [name], today or any time.

**Customers** (from the cookbook):

> Hello,
>
> From [date], [full name] will no longer work at [company]. We are parting on good terms and are grateful for the work we did together.
>
> [Full name] is taking over your account: [phone], [email]. The dates and terms of your contract stay the same. [Name] will contact you by [date] to go through current work.

Write "on good terms" only if it is true. Otherwise delete the sentence.

**Others to tell:** investors (before the team hears, if the agreement requires consent), the bank, the accountant, key suppliers, the insurer. Update the website, email signatures and public profiles on the agreed date.

Rumours will be worse than the facts. Silence towards the team is the common mistake.

## 8. If you are the one leaving

- Resign in writing with a date, and ask for written confirmation.
- Check a few weeks later that your name has gone from the register. Until it has, others still see you as responsible.
- List every guarantee, lease and loan in your name. Leaving the company does not cancel them. The bank or landlord has to agree to a change.
- Ask a lawyer of your own about liability for debts and taxes from your time on the board. The company's lawyer acts for the company.
- Know what you own: read the articles and any agreement before the first conversation about price.
- Hand over properly. It protects your reputation and the value of any shares you keep.
- Take nothing: no customer database, no code, no documents "as a souvenir".
- Agree what both sides will say, and say only that.

## 9. Mistakes

- Leaving on a handshake. A year later, with an investor at the table, the missing documents come back.
- Cutting access before someone else holds it.
- Treating the end of work as the end of everything: the board seat and the shares remain.
- Missing the buyback window in the agreement.
- A large stake outside the company with no voting rule.
- Forgetting the beneficial-owner register.
- Personal guarantees left in the leaver's name.
- Telling customers before the team, or nobody at all.

## 10. A worked example (made up)

Piet in Utrecht holds 30% of a BV and leaves two years into a four-year vesting. He has earned half, so he keeps 15%. The other two have no cash for the remaining 15%, so they agree to buy it in six instalments; the transfer is by notarial deed. Piet agrees in writing that if the company is sold above a set price he will vote with the majority. He resigns as director in writing; the change and the new beneficial-owner position are reported (in the Netherlands, UBO changes within 7 days: see `country-filings.md`). Before his access is removed, a second founder becomes administrator of the domain and the payment account and tests both. The customer note goes out on the day the team is told.
