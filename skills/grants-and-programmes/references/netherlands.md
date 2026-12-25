# Netherlands

Load this when the company pays wage tax in the Netherlands or is in the KVK register. No amounts, rates or dates here: open the official page, read the items under "Read there now", and record "read on <date>, at <url>".

## How the money is organised

The Netherlands rarely hands founders cash. It lowers the cost of technical work (WBSO, a tax credit), lends for the risky stage (VFF, a loan) and runs regional development companies (ROMs) with their own funds. Most of it goes through RVO, the state agency for entrepreneurs, whose pages show the date they were last checked and the status "open" or "closed".

## Programmes

### WBSO (tax credit for research and development)

- **Run by**: RVO.
- **Gives**: a reduction of wage tax on R&D hours and costs, in brackets, with a better rate for starters; for self-employed people a fixed deduction. The parameters are set in the yearly tax plan and are final only when parliament has approved it.
- **Takes**: hour records per person and project, kept as the work goes on; a report of realised hours and costs after the year.
- **For**: companies and self-employed people who themselves develop technically new software, products or processes, or do technical research, inside the EU and in a planned way. The self-employed need a minimum number of R&D hours a year.
- **How applying works**: online, before the period starts. Only future work counts. RVO may send questions with a short deadline.
- **Software and AI**: the technical problem must be yours to solve. Connecting an API, prompting an existing model or configuring a framework is not R&D; a new method you have to develop because existing tools fail can be.
- **Typical mistakes**: applying after the work; describing the business idea in place of the technical problem; assembling existing components; rebuilding hour records at year end. A company with no wages has nothing to deduct from.
- **Combination**: it stacks with other support within limits, and the decision doubles as proof of innovation for VFF.
- **Open**: https://www.rvo.nl/subsidies-financiering/wbso
- **Read there now**: rates and bracket for the year of the work; starter conditions; the WBSO calendar with the last day for the chosen start; hours needed for the self-employed.

### Vroegefasefinanciering (VFF)

- **Run by**: RVO for the national desk; regional desks in several provinces; NWO for academic starters.
- **Money**: a loan to find out whether an idea works technically and commercially: from proof of principle to proof of concept.
- **Takes**: repayment with interest after a few years, owed even if the technology fails. An investor willing to step in after the project.
- **For**: innovative starters, established SMEs with a technically new idea, and academic starters, each with an own desk or budget.
- **How it selects**: against criteria, in order of receipt until the budget is gone. So everything is ready before the desk opens: the plan, the investor's letter, the WBSO decision or an expert opinion. RVO offers a quick scan.
- **Typical mistakes**: treating it as a grant; work already started; another subsidy for the same project; no investor letter; applying to the national desk from a province that has its own; arriving after the budget is gone.
- **Open**: https://www.rvo.nl/subsidies-financiering/vroegefasefinanciering
- **Read there now**: is the desk open and does it still have budget; which desk serves the province; maximum loan; interest and start of repayment; age limit for starters.

The readiness scorecard: `python3 scripts/cookbook_tool.py run netherlands-programmes answers=y,y,y,y,p,y,y,p` (eight answers).

### Others

- **Regional funds** of the development companies. Example: UNIIQ in South Holland gives a convertible loan with guidance to research-driven startups and handles that province's early-phase applications. https://www.uniiq.nl/en/ . A convertible loan means equity later: `cap-table-and-terms`.
- **Qredits**: a non-profit lender: microcredit and larger business loans, with coaching and training. A debt with interest. https://www.qredits.nl/
- **YES!Delft**: an incubator for deep tech with a validation programme and an accelerator. Its site says it takes no equity; the programmes charge fees, so ask for the price and any success fee. https://yesdelft.com/ . See `accelerator-selection`.

## Foreign founders

EU citizens open a business freely. People from outside the EU use the start-up residence permit: a limited time to develop the company, guided by a facilitator from RVO's list, who may charge a fee. https://ind.nl/en/residence-permits/work/start-up . Citizenship does not decide WBSO or VFF: what counts is a business that pays tax in the Netherlands and, for VFF, its establishment there.

## Typical mistakes

- Doing the research first and applying for WBSO afterwards.
- Reconstructing hour records at the end of the year.
- Treating VFF as a grant.
- Paying an adviser a percentage of WBSO for a first simple application the team could write itself: see `references/advisers.md`.
