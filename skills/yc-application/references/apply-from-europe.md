# Applying from Europe: should you, and what it sets in motion

Applying costs a few days of work and nothing else. Accepting costs equity, a new company structure, three months abroad and tax questions in every founder's home country. Keep the two decisions apart: almost any serious team can apply, and far fewer should accept without advice.

How YC works is in `yc-facts.md`; its current terms and dates are only on its own pages. The tax notes come from the Startup Cookbook article on the Delaware flip, which **has not yet been reviewed by a tax adviser**. Use them to prepare questions, never as an answer.

## Contents

1. What YC gives and what it takes
2. Reasons not to apply, and reasons that only sound like reasons
3. The four situations a European team can be in
4. The flip in plain words
5. Tax on the share swap, by country
6. Things in a European company that block or slow a flip
7. Visas and the three months in San Francisco
8. Budget for the trip
9. Solo founders, no company yet, applying late
10. What to take to the lawyer and the tax adviser

## 1. What YC gives and what it takes

| It gives | It takes |
|---|---|
| Money on signing, no milestones (read the sum on the [deal page](https://www.ycombinator.com/deal)) | a fixed percentage for the first part |
| One partner who works closely with the company during the batch | more equity for the second, larger part, priced by your next round |
| A group of other founders at the same stage | a right to buy into later rounds |
| A presentation to investors near the end | three months in San Francisco for the whole founding team |
| A network of alumni and partner discounts | a parent company in a country on YC's list, which has been a list of countries outside Europe: read it on the deal page |
| A name that investors and early employees recognise | full-time work on this company during and after |

YC's own test, from its FAQ: ask whether the programme is likely to improve the company's outcome by more than the share it costs. Put the total at your likely cap into that sentence, not the fixed part alone. For a European team add three costs YC does not carry: the flip, the trip and the weeks the founders are far from their customers.

What changes in Europe compared with the US founder YC writes for:

- **Customers.** If the first customers are German clinics or Polish accountants, three months nine time zones away is a real cost. Say in the application who looks after them.
- **Money habits.** A European seed round is usually smaller and slower than the rounds YC founders raise after the batch. The uncapped second SAFE takes its price from that next round, so a low European valuation makes YC more expensive. Run `scripts/yc_check.py deal` with the current terms and a cap the team could really get.
- **Structure.** A US parent with a European subsidiary is normal for US investors and still unusual for some European grant bodies and banks. Ask before, not after.
- **Public money.** Many European teams hold a grant. Grants come with conditions on ownership, location and intellectual property that US advice does not cover.

## 2. Reasons not to apply, and reasons that only sound like reasons

YC's head of admissions listed in a 2018 talk the excuses he hears and the two reasons he accepts. In our words:

**Real reasons not to apply**

- The business will never need venture capital, by size or by the founders' wish. A profitable agency, a local service or a product for a small national market belongs here. Nothing is wrong with such a company. Selling a share of it for a programme built around fast growth is the mistake.
- The founders are not sure they want to work on this for years.

We add three for Europe:

- **Nobody on the team can go.** Care duties, a job the founder cannot leave, a visa that cannot be had. YC is in person. See `accelerator-selection` for programmes that are not.
- **A grant or investor agreement forbids the change of ownership** and the other side will not consent. Check before the interview.
- **The tax on the share swap is larger than the team can pay**, and no deferral applies. This happens when the company is already valued highly. See section 5.

**Not reasons**

- "We are too early." YC funds teams with only an idea. Its FAQ gives the current share.
- "We are too far along." YC says it can probably help any startup that has not had a Series A.
- "We are a solo founder." Accepted regularly, though harder.
- "We applied before." So had many accepted companies. The FAQ gives the current share.
- "YC already funded a competitor." YC says this is not a factor.
- "We do not know anyone there." No introduction is needed.
- "We would have to live in California for ever." The team can leave after three months.

## 3. The four situations a European team can be in

Run the cookbook decision tool first. It asks up to three questions and names the next step:

```bash
python3 scripts/cookbook_tool.py run y-combinator-from-europe
python3 scripts/cookbook_tool.py run y-combinator-from-europe answers=2,1,1
```

| Situation | What it means | Do now |
|---|---|---|
| No company yet | The cleanest case. YC helps set up the right company after a yes. | Apply. Do not register a Delaware company "just in case": it creates filings and costs in two countries before anyone has offered money. Write down today who owns the code written so far. |
| European company, only the founders in it, no grant, no investor | A flip is needed. Paperwork is light. Tax depends on the country and on what the company is worth on the day. | Apply. Book one tax consultation before the interview. |
| European company with investors, a grant, loans or large contracts | A flip needs consents and may break grant terms. | Adviser and application in parallel. No signature before the answers. |
| Parent already in a country on YC's list | Nothing to change. | Apply. |

A fifth case sits outside the tool: **the team cannot spend three months in San Francisco.** Then YC is not the programme. Go to `accelerator-selection`.

## 4. The flip in plain words

1. A new parent company is formed in one of the countries YC accepts. For most teams this is a Delaware corporation.
2. Every shareholder of the European company hands their shares to the parent and receives shares in the parent in the same proportions.
3. The European company is now a subsidiary. It keeps its employees, customers, bank account and tax number.
4. A contract between parent and subsidiary says who owns the code and who pays whom for what.
5. YC invests in the parent.

What this adds every year:

- a second set of accounts and US tax returns;
- Delaware's annual report and franchise tax. The tax is not a tax on profit: a corporation owes it for existing. The state allows two ways of computing it, by the number of authorised shares or by an assumed par value of capital. A startup with millions of authorised shares can get an alarming bill under the first and a far smaller one under the second. Ask the US lawyer or accountant which applies, and read the current rates and due date on the Delaware Division of Corporations site (corp.delaware.gov);
- a registered agent in the state;
- rules on prices between the two companies.

The `company-formation` skill holds the details.

**A trap with a European name.** A US company whose directors live and decide in Europe can be treated as tax resident in Europe. The address in Delaware does not settle where the company pays tax. Ask the adviser where the parent will be managed from and what that means.

## 5. Tax on the share swap, by country

Swapping shares in the old company for shares in the new one can count as selling the old shares at today's value. No money arrives, and tax may still be due.

**Why EU law does not help.** The EU directive on cross-border reorganisations protects shareholders from tax on an exchange of shares ([Directive 2009/133/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0133), Art. 8(1)), but only where the companies involved are companies from Member States as defined in Art. 3 (Art. 1). A Delaware corporation is not. National law therefore decides, and it differs widely.

| Country | What the cookbook found (not reviewed by a tax adviser; confirm that the provision still reads so) | Ask the adviser |
|---|---|---|
| `pl` | The income tax exemption for share swaps requires, among other things, that the companies are taxed on all their income in the EU or EEA ([PIT Act](https://api.sejm.gov.pl/eli/acts/DU/1991/350/text/U/D19910350Lj.pdf), art. 24 ust. 8a and 8b). A Delaware company usually is not. A company on the Polish "Estonian CIT" loses that scheme after a flip, because its shareholders may only be individuals ([CIT Act](https://api.sejm.gov.pl/eli/acts/DU/1992/86/text/U/D19920086Lj.pdf), art. 28j). | Tax per founder at today's value. Whether a binding ruling (interpretacja indywidualna) is worth requesting. What happens to Estonian CIT. Civil-law transactions tax. |
| `de` | The reorganisation tax act allows a swap without showing a gain when the acquiring company has its seat and management in the EU or EEA ([UmwStG § 1](https://www.gesetze-im-internet.de/umwstg_2006/__1.html)). Delaware usually falls outside. Transfers of GmbH shares need a notary ([GmbHG § 15](https://www.gesetze-im-internet.de/gmbhg/__15.html)(3) and (4)). | Whether another provision applies. Tax per founder. Notary costs. Whether a binding ruling (verbindliche Auskunft) is sensible. |
| `fr` | Deferral may be possible even with an acquiring company outside the EU, if its country has an administrative assistance agreement with France. A separate regime applies when the founder controls the new company, with its own conditions, which are amended often. Read the rules in the general tax code (CGI) on [Légifrance](https://www.legifrance.gouv.fr/) in the version of the day of the swap. | Confirm for the United States and for each founder's stake. |
| `nl` | For stakes of 5% or more, the share merger facility (aandelenfusie) may apply. Whether it covers a US acquiring company is not settled here: treat it as unchecked. | Exactly that, with the article. Whether to ask the tax office for its view first. |
| `ee` | The income tax act does not tax the gain when shares are acquired in return for a non-cash contribution such as other shares (Income Tax Act § 15, on [Riigi Teataja](https://www.riigiteataja.ee/en/)). | Confirm it covers a US company, and when tax arises later. |
| `uk` | A swap for newly issued shares may not count as a disposal for capital gains tax if the conditions are met, one being that the acquiring company ends up with more than a quarter of the shares or most of the votes (HMRC Capital Gains Manual [CG52523](https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg52523)). The UK is outside the EU, so the directive never applied. | Advance clearance from HMRC. Effect on SEIS or EIS relief already claimed by investors. |
| `other` | Not checked. | Does the country defer tax when the acquiring company is outside the EU? On what valuation? Can it be paid in instalments? Each founder asks in the country where they are tax resident. |

Three rules that hold everywhere:

- **Earlier is cheaper.** Tax follows the value on the day of the swap. A flip before any round or large contract is a small question. A flip after a priced round can be a very large one.
- **Each founder has their own answer.** Co-founders resident in two countries get two answers.
- **US rules apply too.** Founders whose new shares are subject to vesting should ask the US lawyer about the section 83(b) election, which has a 30-day deadline from the transfer.

## 6. Things in a European company that block or slow a flip

Go through these with the founder before the interview. Each "yes" is a question for the lawyer, not a reason to stop.

| Check | Why it matters |
|---|---|
| Is there a public grant, in progress or within its durability period? | Agreements often require the project to stay in a region and require consent to a change of owner or a transfer of results. |
| Are there investors, convertible loans or option holders? | Each may have a consent right, and each must swap into the parent. |
| Is all code, design and brand assigned to the company in writing by everyone who made it, including former co-founders and contractors? | A parent cannot own what the subsidiary never owned. Fix this before any investor asks. |
| Is there a founders' agreement with vesting? | US investors expect four years with a one-year cliff. Many European companies have none. |
| Does the company use a tax scheme tied to its ownership (for example Estonian CIT in Poland, innovation or start-up status, investor reliefs such as SEIS and EIS in the UK)? | The scheme may end when a company becomes the shareholder. |
| Are there bank loans or leases with change-of-control clauses? | Consent takes weeks. |
| Do large customer contracts forbid assignment or a change of control? | Rare at this stage, costly when missed. |
| Do share transfers need a notary or registration? | Germany does for a GmbH (GmbHG § 15(3)). Other countries have their own form rules: ask the local lawyer. It adds days and fees. |

## 7. Visas and the three months in San Francisco

What YC says in its FAQ: founders do not need a visa to apply. After acceptance YC connects the team with immigration lawyers it works with.

What the US government says: B-1 business visitor status covers short-term business such as consulting with business associates, attending a conference, negotiating a contract or short training, and does not allow local employment ([USCIS, B-1 Temporary Business Visitor](https://www.uscis.gov/working-in-the-united-states/temporary-visitors-for-business/b-1-temporary-business-visitor)).

What this skill does not do: decide which status fits a founder. Whether taking part in a batch, being paid by the new US company or staying on afterwards fits a visitor status or needs a work status depends on the person, their citizenship and what they will do. That is for the immigration lawyer. The agent's job is to make sure the question is asked early:

- List every founder's citizenship and country of residence. Co-founders with different passports may need different routes.
- Note anything that complicates entry: earlier refusals, overstays, travel that affects visa-waiver eligibility.
- Do not book flights before the lawyer has named the status.
- Do not write in the application that visas are "sorted" unless they are.

After the batch the team may go home. Decide in advance who returns, who stays for investor meetings and who serves customers in Europe. San Francisco is nine hours behind Paris, Berlin and Warsaw for most of the year, eight behind London and ten behind Tallinn and Helsinki, so joint calls fall early in the European evening.

## 8. Budget for the trip

YC pays no housing allowance. Its FAQ says the investment may be used for founder salaries and travel. Build the budget with the founder's own quotes. Do not use remembered prices: San Francisco rents change quickly.

| Line | Per person or team | Where to get the figure |
|---|---|---|
| Housing for three months | per person | current listings for furnished short lets |
| Food and local transport | per person | the founders' own estimate |
| Return flights | per person | airline sites, for the real dates |
| Health and travel insurance for the United States | per person | an insurer's quote for the stay |
| Immigration lawyer and government fees | per person | the lawyer's quote |
| US lawyer for the parent and the swap | team | quote, ask what YC's standard documents already cover |
| Home-country lawyer, notary and tax adviser | team | quotes |
| Rent and bills that continue at home | per person | bank statements |
| Bookkeeping for two companies | team, per year | quotes |

Then state the total as a share of YC's investment, as read today, and as months of runway lost. The money arrives after signing, so the first weeks are paid from savings.

## 9. Solo founders, no company yet, applying late

**Solo.** YC accepts solo founders and says one-person companies are harder. The application must make two things plain: this person can build the product, and they have tried to find a co-founder or have a reason not to. YC runs a free co-founder matching service. Do not add a "co-founder" for the form who is not one: YC asks about the split of shares and how long the founders have known each other, and a partner will ask again in the interview.

**No company yet.** Normal. Write down who has contributed what so far and get any code written under an employment contract or at university checked: the employer or university may own it. See `ip-and-open-source`.

**Late.** If the deadline has passed and the application is ready, send it. YC funds late applicants every batch, promises no date and reads when it can. If the application is not ready, a rushed late one is worse than a good one for the next batch through Early Decision.

**A job or studies.** Applying is allowed. Accepting means full time. European notice periods can be three months: say in the application on which date each founder is free.

## 10. What to take to the lawyer and the tax adviser

Two people are needed once the company exists: a tax adviser in each founder's country of residence and a US corporate lawyer. Fill in `assets/flip-decision-memo.md` and bring:

- articles of association and the current shareholder list or register extract;
- the cap table with every convertible loan, option and promise of shares;
- the founders' agreement and all assignments of rights to code and brand;
- the latest accounts and a simple estimate of today's value, with how it was reached;
- grant agreements, investment agreements, loans and the three largest customer contracts;
- YC's deal page and, after acceptance, YC's documents.

Questions for the tax adviser:

1. Is the share swap taxed for each founder, on what value, and when?
2. Is there a deferral or exemption when the acquiring company is in the United States, and what are its conditions?
3. What happens to tax schemes and reliefs the company or its investors use today?
4. Where will the parent be tax resident if its directors live here?
5. Can we get a binding answer from the tax office before signing, and how long does it take?
6. What do the parent and subsidiary need between them: a licence, a services contract, a price?

Questions for the US lawyer:

1. Which of YC's standard documents will we sign, and what is in the YC Agreement beyond the two SAFEs?
2. Who must sign the swap, and which consents do we need first?
3. Where should the intellectual property sit, and what does each choice cost?
4. What do founders need to file in the United States, and by when?
5. What does it cost to run the parent each year, and what does it cost to close it?
