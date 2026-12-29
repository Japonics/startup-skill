# The rest of Europe

Load this when the founder is in a European country without its own reference file. The table names what exists, not its current terms: open the official page, confirm status, company age and seat, and record "read on <date>, at <url>" before a programme goes on the shortlist.

## The rule that holds almost everywhere

A founder can come from anywhere, but the company has to be local and the project has to happen there. So the first place to look is the country where the founder lives, and moving a company for one programme is nearly always a mistake: a second set of bookkeeping, tax and banking for an uncertain result. Customers or a team first, the address second.

## Country pointers

| Country | Programme and who runs it | Money or help | Takes, requires, how it selects | Open |
|---|---|---|---|---|
| Spain | ENISA loans (state company) | A loan without security, with interest only at the start | A loan, repaid. Own capital in proportion to the loan. Application online, analysis, decision in weeks. ENISA also certifies startups under the startup law, which opens tax advantages | https://www.enisa.es/ |
| Portugal | Startup Portugal and IAPMEI | Programmes, incubation, a startup status | StartUP Voucher, a monthly grant for young people with an idea described in many guides: look for it on Startup Portugal's programme list, and if it is not there ask IAPMEI whether it returns | https://startupportugal.com/ and https://www.iapmei.pt/ |
| Italy | Smart&Start Italia (Invitalia) | An interest-free loan for most of the plan's cost; companies in the south get part as a grant; teams of women or young people get a larger share | Mostly a debt. For small innovative startups in the special register, teams, and foreign companies opening a site in Italy. No ranking and no deadline: examined in order of arrival. Part of the loan can be converted when private capital comes in | https://www.invitalia.it/incentivi-e-strumenti/smartstart-italia |
| Ireland | Pre-Seed Start Fund (Enterprise Ireland) | An early investment with mentoring | Enterprise Ireland invests, so it leads to equity: read the instrument and the founders' cash match | https://www.enterprise-ireland.com/en/supports/pre-seed-start-fund |
| Ireland | Feasibility and Priming Grants (Local Enterprise Offices) | Part of the cost of testing or starting a small business | An own share; time limit from the start of the business. The local office decides | https://www.localenterprise.ie/ |
| Finland | Sprint grant and Deep Tech Accelerator (Business Finland) | A grant to test a new solution before a larger R&D project; a separate track to launch deep tech companies | A Finnish limited company, a committed team, prior equity, international aim, mostly R&D work. Once only for a young company. De minimis. Replaced the older Tempo funding | https://www.businessfinland.fi/en/services/funding/ |
| Sweden | Innovative Startups (Vinnova) | A grant for young limited companies with a knowledge-based, internationally competitive idea | Periodic calls; a sister call for impact startups was suspended, so check which is open. Free EU funding advice for SMEs is linked from the page | https://www.vinnova.se/en/calls-for-proposals/innovative-startups/ |
| Denmark | Innofounder (Innovation Fund Denmark) | A monthly grant per founder for a year, development money, mentors | Completed higher education, full-time work, a minimum share in the company; a Danish company before the start, not before applying. Three equal criteria: idea, impact, execution; the best are invited to pitch. Market validation is expected | https://danmarksinnovationsfond.dk/en/programmes/innofounder/ |
| Norway | Innovasjon Norge | Early funding in stages | Its site refused automated reading: ask a regional office | https://www.innovasjonnorge.no/ |
| Austria | aws Preseed (Austria Wirtschaftsservice) | A grant for a first proof of concept, paid in tranches after milestones | Two tracks: "Innovative Solutions" for scalable ideas with social or ecological impact, outside deep tech; "Deep Tech" for high technology. Before incorporation or only months after it. Part of the cost must come from the shareholders in cash. Terms follow multi-year programme documents | https://www.aws.at/en/aws-preseed-innovative-solutions/ |
| Czechia | Technologická inkubace (CzechInvest) | Money and long incubation in thematic hubs (AI, mobility, space, creative, eco, life and others) | No equity. Young technology companies; calls while the project runs: ask about the next | https://technologickainkubace.org/ |
| Belgium, Flanders | Innovatieve starterssteun (VLAIO) | A fixed grant with guidance for a proof of concept or proof of business | A small, very young company in the Flemish Region. Entry only through one of VLAIO's selected partners: choose one. Then a written file and a pitch to a jury; open all year | https://www.vlaio.be/nl/subsidies-financiering/innovatieve-starterssteun ; Brussels: https://www.innoviris.brussels/ |
| Switzerland | Initial Coaching (Innosuisse) | A voucher for work with an accredited coach, the entry to later coaching | Not in the EU. A science-based, scalable idea, a Swiss company or a Swiss address with a plan to incorporate. Continuous; a rejected application can be revised | https://www.innosuisse.admin.ch/en/initial-coaching-for-start-up |

**Read on every page**: status of the call; maximum and minimum amount; rate and own share; company age and what starts the clock; seat; payment mode; language; for loans, interest and what happens if the company closes.

Widening countries also have access to EIC Pre-Accelerator: see `references/eu-programmes.md`.

## A country not in the table

Look up, in this order:

1. The national innovation agency and the national development or promotional bank. Search in the country's language for "start-up grant", "innovation voucher", "founder stipend" and the agency's name.
2. The employment service, for start-up support for unemployed people. Most EU countries have one.
3. The regional authority and the city, for incubators and small contests.
4. The country's National Contact Point for Horizon Europe and the local Enterprise Europe Network office: both are free and will say which EU money fits.
5. The EU's access-to-finance portal, for loans and guarantees backed by the EU through local banks.

For each programme found, record: status (open, closed, announced), company age and seat rule, own share, payment mode, language, and the date and URL of the page.

## Choose in half an hour

1. Start with the country where the founder lives.
2. Open the official page and find three things: status of the call, the company's age limit, its seat.
3. Work out the own share. For example, a grant for 75% of costs means every fourth euro is the founder's.
4. Write to the agency. Build the email with `python3 scripts/cookbook_tool.py run rest-of-europe-programmes programme="..." product="..." stage="..." company="..." people="..." costs="..." name="..."`. It asks the five questions that save a week of reading: can we apply, must the company exist first, how much own money and does team work count, advance or reimbursement, when does the call close and in which language.
5. Settle the order: in some programmes the company must exist first, in others only after the decision.

## Typical mistakes

- Trusting a deadline from a grant portal's headline. Only the status on the agency's page counts.
- Calling a loan "support". ENISA and Smart&Start are repaid: read what happens if the company closes.
- Forgetting that grants from different programmes add up under the de minimis ceiling.
- Moving the company for one programme.
