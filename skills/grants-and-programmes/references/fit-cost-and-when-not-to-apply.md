# Fit, effort, the cost of the money, and when not to apply

Load this at steps 3 to 5 of the workflow (shortlist, calendar, the decision to apply) and again before the founder signs a grant agreement.

## Contents

1. Scoring fit
2. Estimating effort
3. A realistic calendar
4. The cost of the money
5. When the answer is "do not apply"
6. Cheaper alternatives to compare with

## 1. Scoring fit

For each candidate programme, answer five questions with evidence. Fit is the count of clear yes answers; anything below four of five is "weak" and needs a reason to stay on the list.

1. **Formal fit.** Does the company meet every eligibility condition today (country, age, size, legal form, TRL, sector)? A "not yet" is a no.
2. **Purpose fit.** Was the programme created for this kind of project? Research money for research, expansion programmes for expansion, start-up benefits for people starting from unemployment.
3. **Would do it anyway.** Is the project on the company's plan without the grant? A project invented for a call takes two years of the founders' time.
4. **Can carry it.** Is there cash for the own share and for the months before the first payment, and a person to do reporting?
5. **Timing.** Does the money arrive when it is still useful? Compare the expected payment date with the runway.

Then record what the programme gives beyond cash (customers, partners, credibility, a Seal of Excellence) and what it takes (section 4).

## 2. Estimating effort

Preparation times are rules of thumb for founders' working time, to be corrected with the team's own experience. They assume that the evidence and company documents exist. How long the funder takes to decide and pay is a term of the call: read it on the official page.

| Type of programme | Preparation (rule of thumb) | Then | How the money comes |
|---|---|---|---|
| Employment-office or personal start-up grant | 1 to 3 weeks, mostly waiting for the office | The office decides | After the agreement, before the purchases |
| Small open-source grant | 1 to 2 weeks | Months of review | After each milestone |
| Two-step grant for young companies (Women TechEU) | 4 to 6 weeks | Eligibility letter, then a ranking | After the agreement |
| University-hosted stipend (EXIST) | 2 to 4 months with the university | Weeks of expert review | Monthly |
| National agency grant or contest | 1 to 3 months | Months | Often reimbursement, last part after the report |
| EIC Pre-Accelerator | 3 to 4 months | Evaluation, then months to the agreement | A large advance |
| EIC Accelerator | 3 to 6 months | Short proposal, full proposal, interview, agreement | Close to a year from the first form is normal |
| Consortium calls (EIT, Eurostars) | Add 2 to 3 months to find partners | Per call | Per call |

Effort label for the shortlist: **low** (under 2 weeks of one person), **medium** (2 to 6 weeks), **high** (over 6 weeks or a consortium).

Rule of thumb: at most 20% of the founders' time on applications. The best update to any application is progress with customers.

## 3. A realistic calendar

1. Take deadlines from the official page, with hour and time zone. Convert to the founder's time zone. Write down the day you read them.
2. Back-plan with `python3 scripts/grant_calendar.py id=YYYY-MM-DD,read=YYYY-MM-DD,weeks=N,url=...`. It subtracts a buffer and the preparation time, dates each task, says "enough time", "tight" or "too late", and warns when the reading is older than 14 days.
3. Add fixed lead times that are not writing: registering on the portal and getting a PIC (EU), university or partner signatures, letters of intent from customers, accountant's statements, translation, the eligibility step where there is one.
4. Add the dates after submission: expected decision, agreement, first payment, first report.
5. Lay the calendar over the runway. If cash runs out before the expected first payment, the grant is not a rescue plan: say so.
6. At most two applications in preparation at once for a team under five people. Queue the rest.
7. "Too late" means the next round, not a rushed draft, and never a rushed draft where attempts are limited.
8. Reopen each page two weeks before submission. Calls are extended, suspended when enough applications arrive, and corrected.

## 4. The cost of the money

Non-dilutive does not mean free. Fill this table for every programme the founder is serious about, from the call text and the model grant agreement, and put a euro figure or a number of hours wherever possible.

| Cost | What to find out | Where it bites |
|---|---|---|
| **Own share** | The funding rate, and whether in-kind work counts | Every EIC, NCBR and PARP grant. The larger the project, the larger the cheque the company writes |
| **Pre-financing and payment mode** | Advance, instalments, milestone, reimbursement; when the last tranche is paid | EIC Pre-Accelerator pays a large advance; NLnet pays after each milestone; many national grants reimburse; Bpifrance pays the balance after the final report |
| **Bridge cash** | Cost of financing the gap: a loan, an investor, founders' savings | Reimbursement schemes and the months between award and agreement |
| **Time to money** | Months from deadline to first payment | EU grants: evaluation and agreement together take many months |
| **Application effort** | Founder-weeks, adviser's fee | See section 2 |
| **Reporting** | Frequency, format, who writes it, time sheets | WBSO hour records weekly; EU projects: periodic and final reports, deliverables |
| **Audit and record keeping** | Who may audit, for how long documents are kept | Keep your own records for at least as long as the agreement says; for de minimis aid the state keeps its records for years too (Reg. (EU) 2023/2831, Art. 6) |
| **Security** | Guarantor, blocked account, promissory note | Polish employment office grant; additional security in PARP agreements |
| **IP and publication** | Who owns results, licence obligations, publicity duties, open-access rules | Open-source grants make the result free for ever; some KICs take a financial return; university-hosted schemes need a rights agreement |
| **Equity or financial return** | Shares, options, revenue share, success fee | Some EIT communities take equity; EIC blended finance makes the EIC Fund a shareholder; convertible loans from regional funds |
| **Location and durability** | Where the project must run, how long results must be kept, limits on selling or moving the company | Eastern Poland platforms; EIS Estonia; durability clauses in cohesion-funded grants |
| **Change control** | What happens when the product changes direction | A grant is tied to the project described. A pivot needs the funder's consent or ends the grant |
| **State-aid room** | How much of the de minimis ceiling it uses | Blocks later small grants and reduces the UK SEIS limit |
| **Next-step blockers** | Does the agreement limit a change of ownership, a flip to another country, an acquisition | A US accelerator or a foreign parent during the durability period |
| **Repayment triggers** | What leads to repayment with interest | Closing or suspending early, taking a job (Polish employment office), losing SME status, not meeting indicators |
| **Taxes** | Whether the grant is taxable income and how VAT is treated | Country-specific: the accountant answers this |

End with a month-by-month line next to the runway: cash in, cash out and founder-weeks. The headline amount of the grant says little without it.

## 5. When the answer is "do not apply"

Grants taken for the wrong reasons are a common way to lose six months. Say "do not apply" first and plainly when any of these holds:

1. **A formal condition fails** and cannot be fixed honestly before the deadline. Do not suggest paper fixes (a nominal co-founder, a moved address, a backdated document).
2. **The project exists only because of the call.** Customers did not ask for it.
3. **No evidence of demand yet.** With no customer conversations, the next step is `customer-interviews` or `idea-validation`, and a programme only where it helps to do that (pre-incubation, a mentor).
4. **The company needs money within three months.** Almost no grant pays that fast.
5. **The own share and bridge cash are not there**, and nobody has agreed to provide them.
6. **Nobody can spend the weeks.** A two-person team with a product to ship and no free person.
7. **Limited attempts and a weak score.** EIC Accelerator scorecard below about two thirds: keep the attempt.
8. **The work has already started** in a programme that requires an application first.
9. **The product is ordinary software with no technical uncertainty** and the programme funds research.
10. **The money costs more than it gives**: equity or success fees above what an investor would take, a location or durability clause the business cannot live with, a pivot that is likely within the project period.
11. **The deadline is too close for a good application.**
12. **The ceiling is used up**: de minimis total over the limit.

Paul Graham's test for a startup is whether, on current revenue and costs, it reaches profitability before the money runs out ("Default Alive or Default Dead?"). It is one investor's view, written about venture funding, but it carries over: a grant that arrives in nine months does not change the answer to that question today. Run `runway-and-unit-economics` when the founder treats a grant as the survival plan.

A "do not apply" answer still ends with a next step: what would have to be true to apply to the next round (a test result, three signed pilots, a company age, cash), by when, and what to do meanwhile.

## 6. Cheaper alternatives to compare with

Before a founder commits to a high-effort grant, name what the same weeks could buy:

- A paying pilot customer. Revenue has no reporting duty.
- Tax relief the company is already entitled to (WBSO in nl, JEI in fr, R&D relief in uk, and equivalents elsewhere): lower effort, predictable.
- A personal start-up benefit for a founder leaving unemployment (pl, de, fr).
- A soft loan (KfW StartGeld, Start Up Loan, ENISA, VFF), understood as debt.
- An angel or a small fund: see `fundraising-strategy`.
- Cloud and tool credits for infrastructure costs.
- Other founders who have been through the same programme. Ask two for half an hour each; a peer group such as Founders Dojo (https://japonics.io/startups/founders-dojo) is one place to find them.
