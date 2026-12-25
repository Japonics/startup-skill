# Poland

Load this when the company or the founder is in Poland. No amounts, rates or dates here: open the official page, read the items under "Read there now", and record "read on <date>, at <url>". PARP's website blocks automated reading: if you cannot open a PARP page, ask the founder to open it and paste the call announcement (ogłoszenie o naborze) and the rules (regulamin wyboru projektów). Do not fill the gap from memory or from a news site.

## Contents

1. How the money is organised
2. Only an idea: Start-up Platforms, loans
3. The employment office grant
4. Startup Booster Poland and PARP's own programmes
5. First research project: Innovation Coach and INNOSTART
6. The SMART path
7. Warsaw
8. Katowice and Silesia
9. Mistakes specific to Poland

## 1. How the money is organised

- **PARP** (enterprise agency) mostly funds startups through operators: accelerators and platforms it selects, which then select startups. A headline about money "for startups" is often a call for operators. The startup waits for the operator's call.
- **NCBR** (research agency) funds research projects.
- **Regional programmes** and **county employment offices** fund local businesses and unemployed people starting one.
- **BGK** (state development bank) lends through regional intermediaries.
- Most of this money comes from the EU budget and follows its multi-year periods. Between periods there are few calls and old guides describe programmes that no longer exist: check which period the call belongs to.
- Poland is a widening country: Polish companies can apply to **EIC Pre-Accelerator**, which German, French or Dutch companies cannot. See `references/eu-programmes.md`.

De minimis aid received is looked up in SUDOP (UOKiK). Service packages from accelerators count.

## 2. Only an idea

Tool: `python3 scripts/cookbook_tool.py run poland-idea-stage answers=2,1`. Its first question is whether the founder has talked to customers. If not, that comes before any programme: `customer-interviews`.

### Start-up Platforms in Eastern Poland (Platformy startowe)

- **Run by**: incubators in the eastern voivodeships, selected and financed by PARP from the EU programme for Eastern Poland.
- **Money or help**: first, incubation in services: workspace, accounting, legal and tax help, visual identity, pitch training, business model analysis, building an MVP, patent search. Mostly services, not cash. Second, a separate PARP grant for companies that finished incubation with the platform's recommendation, to bring the product to market.
- **Takes**: no equity. The founder has to set up and really run a company in the region. The PARP grant requires an own share and is settled like an EU grant.
- **For**: people with an innovative idea, before or just after setting up a company, willing to work from Eastern Poland (Mazovia outside the Warsaw region included).
- **How applying works**: ideas are sent to one platform in rounds and assessed in stages. After incubation, a capital company with an MVP applies to PARP; projects are scored against criteria with minimum points and ranked; a protest is possible within a short deadline. The whole path takes over a year.
- **Typical mistakes**: moving east on paper only; registering the company earlier than the platform expects; treating it as quick cash.
- **Combination**: services and grant are usually de minimis or regional aid: ask for the value in writing.
- **Open**: https://startin.pl/ (platform in Podkarpackie and Świętokrzyskie), https://unicornhub.pl/ (its page needs a browser), and PARP's page for the follow-up grant.
- **Read there now**: the round schedule (harmonogram naboru); which voivodeships qualify; whether the company must be new; PARP's maximum grant, own share and call dates.

### Loan to start a business (pożyczka na podjęcie działalności)

- **Run by**: financial intermediaries chosen by BGK, with public money.
- **Money**: a low-interest personal business loan, with the first capital payments postponed; sometimes free advice. The ceiling is a multiple of the average wage, so it moves every quarter.
- **Takes**: repayment even if the idea fails, plus security such as a guarantor. Part may be written off under conditions: ask.
- **For**: unemployed people, job seekers, graduates and final-year students, carers of people with disabilities. The exact groups are in the rules of the current edition.
- **Changed**: BGK's page for the older programme "Pierwszy biznes, Wsparcie w starcie" says that applications there have ended and points to loans for self-employment (pożyczki na samozatrudnienie). Many guides still describe the old name.
- **Open**: https://zielonalinia.gov.pl/pozyczka-na-podjecie-dzialalnosci-gospodarczej-46371/ for the rules, then BGK's list of intermediaries for the region.
- **Read there now**: who qualifies; the ceiling; interest; security; write-off; whether the intermediary still has money.

City contests give small prizes and useful contacts: ask the city's business unit.

## 3. The employment office grant (dotacja z urzędu pracy)

- **Run by**: the county employment office (PUP). Legal basis: the Act on the labour market and employment services (Dz.U. 2025 poz. 620, checked on the page below; look for later amendments).
- **Money**: a one-off non-repayable grant for the purchases that start a business. The legal ceiling is a multiple of the average wage and changes every quarter; each office sets its own lower limit, list of allowed costs and forms of security.
- **Takes**: running the business for a minimum period without taking a job, spending exactly as in the application, settlement with receipts, security. Breach means repayment with interest from the day of receipt.
- **For**: people registered as unemployed and a few other groups. Not for someone who had a business, even a suspended one, shortly before applying, or who already received public start-up money.
- **State aid**: de minimis.
- **How applying works, in this order**: get the office's current rules; register as unemployed; write the application with evidence that someone will buy; sign the agreement; only then register the business; buy what the application lists; settle.
- **Company form**: the Act speaks of a person starting a business activity. A founder who plans a limited company asks the office in writing whether it allows that before signing.
- **Typical mistakes**: a business registered one day before the agreement; a job taken too early; no acceptable security; costs not on the list; a false statement, which carries criminal liability; forgetting to return deducted VAT.
- **Open**: https://zielonalinia.gov.pl/dotacja-na-otwarcie-dzialalnosci-gospodarczej-z-urzedu-pracy/ and the site of the founder's own office.
- **Read there now**: the office's limit; call dates; waiting period since the last business; how long the business must run; permitted suspension; security accepted.

Tool: `employment-office-grant`, with the office's own limit and the VAT rate on the invoices. It shows the grant, the founder's addition and the VAT to return.

## 4. Startup Booster Poland and PARP's own programmes

**Startup Booster Poland** is a government programme that funds accelerators. The rules, dates and quality depend on the operator, so the founder is choosing people.

- **Money or help**: a grant, a pilot with a large customer, entry to a foreign market, or dual-use technology support, depending on the track. Packages are partly or wholly services.
- **Takes**: time; usually no equity, but each contract says so or not. It uses de minimis room.
- **Choosing an operator**: start from the goal (a corporate pilot, a foreign market and finishing the product are different tracks); ask which technology recipients have stated a real need; write to two companies from earlier editions; count cash and services separately; read the contract for equity, rights to the code and repayment.
- **Read there now**: which tracks have a call for startups (not for operators), who the operators are, cash against services, contract terms.

Tool: `python3 scripts/cookbook_tool.py run startup-booster-poland operator="..." company="..." product="..." since="..." stage="..." aid="..." goal="..."` builds the email to an operator.

**Internationalisation programmes run by PARP itself** (such as "Start-ups Are Us") pay for training and foreign missions as services; no cash reaches the company. They are for SMEs with a few full financial years, a prototype or product and foreign plans, take a limited number of companies, and can close early when enough applications arrive. Apply early in the window, through PARP's LSI system.

Applying is free and needs no intermediary. PARP charges nothing for an application or an award. Anyone who asks for a "processing fee" in its name is a fraud: call the number on parp.gov.pl.

## 5. First research project: Innovation Coach and INNOSTART

- **Innovation Coach** (NCBR): an adviser helps a company new to research grants find and describe a project, and can issue a recommendation. Free help, no cash. https://www.innovationcoach.pl/
- **INNOSTART** (NCBR):
  - **Money**: a grant for a first R&D project at proof-of-principle or proof-of-concept stage, including specialist advice and steps towards a patent.
  - **Takes**: an own share; de minimis room.
  - **For**: only SMEs active in Poland that completed Innovation Coach with a recommendation, never ran an EU-funded R&D project, and whose project fits a national smart specialisation (KIS).
  - **How it selects**: formal criteria yes or no, one failure rejects; then scored criteria with a minimum in each: fit with the recommendation, innovation and feasibility, team, realistic timetable and budget, own share.
  - **Typical mistake**: waiting for the INNOSTART call before starting Innovation Coach. The recommendation comes first and takes time.
- **Open**: https://www.gov.pl/web/innostart
- **Read there now**: is a call open; maximum grant; own share; project length; KIS list.

## 6. The SMART path (Ścieżka SMART)

- **Run by**: PARP for SMEs, under the EU programme for a modern economy (FENG).
- **Money**: a large grant covering part of eligible costs, at a rate that depends on company size and region (the regional aid map).
- **Watch the edition.** The content changes completely between calls. Earlier editions funded research from scratch. The announcement read for this skill made one module mandatory: putting the results of completed R&D into production or services, with a high minimum project cost. Promotion abroad, IP protection and training were optional additions. Read which modules are mandatory now before anything else.
- **Takes**: own money for the rest plus non-eligible costs, additional security, reporting, audit, and a durability period in which the investment stays in use and in place.
- **For**: established SMEs registered in Poland with research results, rights to them and money to co-finance. Not for a company still building an MVP, for a project whose main cost is developers' pay and advertising, or for a founder who needs money this quarter.
- **Evidence of research results** means new knowledge: what was unknown, how it was tested, what came out, with test records and a rights agreement. A working product alone is not that.
- **Typical mistakes**: no documented R&D behind the investment; contracts signed or deposits paid before the allowed start; a project larger than the company can co-finance; an expensive purchase only to pass the minimum; changing the business during the durability period.
- **Open**: the call page at https://www.parp.gov.pl/ (in a browser), tab "Dokumentacja".
- **Read there now**: call number and dates with the closing hour; mandatory modules; minimum project cost; maximum grant; rate for the company's region and size; eligible cost list; scoring criteria.

Tool: `smart-path`, with the minimum project cost and maximum grant you have just read, shows the own money needed.

A better order for a small company: Innovation Coach, then INNOSTART, then EIC Pre-Accelerator, and the SMART path only when results are ready and production money is missing.

Before this application: a grant adviser and the accountant, with several years of accounts, the list of shareholders and their other companies, research results, rights agreements and supplier quotes. See `references/advisers.md`.

## 7. Warsaw

Not grants, but places and programmes. Prices and entry rules change: call before visiting.

- **City centres for entrepreneurs and creative industries** (Smolna, Targowa) and district "integrators": free training and advice, desks and offices on good terms. The city's pages did not open for this skill: start from um.warszawa.pl.
- **City acceleration contests**: months of work with city units and prizes. Ask whether the next edition is announced.
- **University of Warsaw Incubator**: free consultations, workshops, programmes, prototyping space and mentoring, for people studying or working at the University of Warsaw or the Medical University. https://inkubator.uw.edu.pl/
- Paid programmes that also take equity or a warrant are an accelerator question: `accelerator-selection`.

Tool: `python3 scripts/cookbook_tool.py run warsaw done=1,2` tracks a first-month checklist. Choose two things from the list, not ten.

## 8. Katowice and Silesia

Japonics, the publisher of this skill, is based in Katowice.

| Place | City | What to go for |
|---|---|---|
| Rawa.Ink, city incubator, https://rawaink.katowice.eu/ | Katowice | Desks, offices, a fab lab, a podcast studio, free training |
| INCUB4TE, University of Economics | Katowice | Student incubator |
| spinPLACE, University of Silesia, https://spinplace.us.edu.pl/ | Katowice | Creativity centre and coworking |
| Fundusz Górnośląski, https://fgsa.pl/ | Katowice | Loans, training and advice for small companies |
| GAPR, https://gapr.pl/ | Gliwice | Offices, halls, advice |
| KSSE | Sosnowiec | Tax relief for investments |
| ARR | Częstochowa | Loans, a technology park |

**Kopalnia Start-upów**: a City of Katowice contest judged on innovation, business potential, team and scalability. Cash prizes and a desk at Rawa.Ink for the winners; finalists get a bootcamp and pitch to a jury. No equity. Open https://kopalniastartupow.katowice.eu/ and read: is the next edition announced, the prizes, the bootcamp and final dates. If nothing is announced, write to the organiser and ask to be told.

For regional grants ask Fundusz Górnośląski and the Marshal's Office. A missing entry in the catalogue is not proof that there is no call.

Tool: `python3 scripts/cookbook_tool.py run katowice-and-silesia answers=2,1`.

## 9. Mistakes specific to Poland

- Registering a business before the employment office agreement, or before a platform expects a new company.
- Moving to Eastern Poland on paper only.
- Reading a PARP headline for operators as a call for startups.
- Planning around an earlier edition of the SMART path, or around a programme period that has ended.
- Not counting accelerator services in the de minimis total.
- Paying someone who "arranges" a place in an accelerator or claims to be PARP.
