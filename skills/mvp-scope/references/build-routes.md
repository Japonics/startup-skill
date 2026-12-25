# Build routes

Six ways to get a first version made, the rules that close some of them, and the questions to answer for each. Load this for step 6.

Written in December 2026. It gives no prices: read them on the vendor's own page on the day and write the date next to them.

Japonics, which publishes this skill, is a software house and earns money when founders choose that route. The comparison below is written to be used against us as much as for us.

## Rules that close a route

Apply these before comparing. Each is a reason to write "closed" with one line of explanation.

| If | Then |
|---|---|
| Fewer than five people the founder did not know have confirmed the problem | Every route with code is closed. Talk first (`customer-interviews`). |
| The result can be delivered by hand to the first few customers | Start by hand, whatever comes later. |
| The product touches health, money, children or other sensitive data | No-code and AI builders are closed unless an experienced technical person is involved before the first real user. |
| The technology itself is the advantage over others | A software house or freelancer as the only builder is closed. The knowledge has to live inside the company: a co-founder or an employee. |
| The first version would use the whole budget | A software house is closed. Cut the scope or change the route. |
| Nobody on the founder's side has time for decisions every week | Outsourcing is closed. The supplier will guess and the founder will pay for corrections. |
| The product must run for paying customers when the founder is not watching, with several companies' data side by side | No-code and AI builders are closed as the final home. They may still serve as the prototype. |
| The founder needs to show five customers something next week | A software house is the wrong tool. Use a builder or do it by hand. |

The first four are the cookbook's decision tree (`python3 scripts/cookbook_tool.py run mvp answers=...`). Use the tool for the main branch and this table for the rest.

## The six routes

### 1. By hand (a manual service)

- **What it is.** The founder delivers the result with a spreadsheet, a form, a phone and email, and charges for it.
- **When it fits.** Nobody has paid yet. The result can be produced by a person in reasonable time for three to ten customers.
- **Cost.** The founder's hours. Almost no money.
- **How soon.** This week.
- **Who owns what.** Everything is the founder's. Keep the files in the company's account, not a private one.
- **At 1,000 users.** It does not work, and that does not matter yet. The log of manual steps becomes the specification.
- **Main risk.** Staying there too long out of comfort, or hiding from customers that a person does the work in a way that misleads them.

### 2. No-code platform

- **What it is.** A visual tool for building an app with forms, a database and workflows without writing code. Bubble is the example used in the cookbook.
- **When it fits.** An app with forms and a simple process, one kind of user, no sensitive data.
- **Cost.** A monthly subscription plus metered use, so the bill grows with the number of users. On the price page (Bubble: https://bubble.io/pricing) compare: which plan allows a live app on your own domain, monthly against yearly billing, what one unit of use is, what happens above the allowance, and whether a second editor costs extra. Plus the founder's hours, or a no-code freelancer.
- **How soon.** Days to a few weeks.
- **Who owns what.** The data is the founder's. The application logic lives in the platform.
- **Export.** According to the cookbook (from Bubble's manual), a Bubble app cannot be exported as code and run elsewhere. Leaving means building again. That can be a fair price for a quick test, as long as it is written down.
- **At 1,000 users.** Possible for simple apps. Check the workload price at that volume before starting, and check where the data is hosted and on which plan a European location can be chosen.
- **Main risk.** Lock-in, and access rules that nobody set. Ask the platform's documentation one question before real data goes in: what can a signed-in user and an anonymous visitor read by default?

### 3. AI app builder

- **What it is.** A tool that writes and runs an app from a description in plain language. Lovable is the cookbook's example. Others work the same way.
- **When it fits.** A prototype to show five customers, an internal tool, a simple form, calculator, catalogue or sign-up page.
- **When it does not, without a technical person.** Health, financial or children's data. A product where many companies keep data side by side. Payments with your own billing logic. A system a customer's daily work depends on.
- **Cost.** A monthly subscription that contains credits; building uses credits, and running the app may use them too. On the price page (Lovable: https://lovable.dev/pricing) compare: credits included, the price of more, whether unused credits carry over, and what a live app consumes. Add extra credits, a domain, email, and a review before real users.
- **How soon.** A weekend for a prototype.
- **Who owns what.** Lovable, for example, syncs the code two ways with a GitHub repository created in the account or organisation you connect. Confirm in the builder's documentation that your plan includes it. Connect the company's GitHub organisation, not a private account.
- **Export.** Code: yes, through GitHub or a download, depending on the plan. Data: separately. Lovable's built-in backend is based on Supabase's open-source foundation. Moving away means exporting the database, restoring it elsewhere, moving stored files and code, and setting up sign-in and secrets again. The data region cannot be changed after the backend is switched on, and removing a database deletes its backups, user accounts and files.
- **At 1,000 users.** The code can move to ordinary hosting. Whether it should be kept or rewritten is a decision for an experienced developer after reading it.
- **Main risk.** Security and upkeep. The builder's own documentation says its scanners do not replace a full review and that the owner stays responsible for the app's security.

Details of working with a builder are in `references/ai-builder-playbook.md`.

### 4. Technical co-founder

- **What it is.** A person who builds the product and owns part of the company.
- **When it fits.** The technology is the heart of the advantage, or the product will need years of continuous engineering judgement.
- **Cost.** Equity, usually a large share, and months of searching. Little cash.
- **How soon.** Unknown. Searches often take months. Do not wait: run the manual service meanwhile.
- **Who owns what.** Not the company, by default. Code written by a founder without an employment contract belongs to that founder until it is transferred in writing. Shares change nothing about that.
- **At 1,000 users.** The strongest route, if the person is right.
- **Main risk.** A bad split, no vesting, no written transfer of rights, and a break-up that takes the code with it. Use `cofounder-search`, then `founders-agreement`.

### 5. Freelancer

- **What it is.** One independent developer, paid by the hour, the day or the stage.
- **When it fits.** A small, well-described first version. A founder who can decide quickly and test every week.
- **Cost.** Ask three people for a quote on the same one-page description. This skill holds no dated source for rates.
- **How soon.** Weeks, depending on availability.
- **Who owns what.** The freelancer, unless a written agreement transfers the rights or, under German law, grants an exclusive right of use. Paying the invoice does not transfer anything. See `references/ownership-and-contracts.md`.
- **Export.** Complete, if the repository and the cloud are on the company's accounts from the first day.
- **At 1,000 users.** Depends on one person's availability. Ask what happens when they are ill or busy, and who else has read the code.
- **Main risks.** One person holding all the knowledge. No tests or documentation. A relationship that looks like employment: in several countries a contractor who works only for you, at your hours, on your tools can be reclassified as an employee. `first-hire` covers that.

### 6. Software house

- **What it is.** A company that builds software to order, with a team: developer, designer, tester, someone managing the work.
- **When it fits.** The problem is confirmed, there is a budget with a reserve, there is a date, and somebody on the founder's side can make decisions every week.
- **When it does not.** See the rules at the top: unconfirmed problem, whole budget in version one, technology as the only advantage, nobody with time to decide.
- **Cost.** The highest cash cost of the six. Get three offers for the same page. State the budget, or the offers describe three different projects.
- **How soon.** A first paid stage of two to four weeks should end with something working.
- **Who owns what.** The supplier, until a written agreement says otherwise, under the law that governs the contract. Accounts must be the company's from day one.
- **Export.** Complete, if the contract describes handover and parting ways, and the company holds the repository, the cloud and the domain.
- **At 1,000 users.** A good supplier builds for it or says what will need rebuilding. Ask.
- **Main risks.** Too much scope. Dependence on the supplier. Paying for process the stage does not need.

How to run the selection is in `references/software-house-selection.md`.

## The same five questions for every open route

Write the answers into `build-route.md`. An unanswered question is an unknown, and it stays marked as one.

1. **Cost.** Money to the first usable version, money per month afterwards, and the founder's own hours per week.
2. **Speed.** The date a real user can try the path.
3. **Ownership.** Who is the legal owner of the code, and on whose accounts are the repository, the cloud, the domain, the database and the payment provider?
4. **Exit.** Can the code and the data be taken elsewhere, in what form, and how long would it take? Has anyone tried?
5. **Growth.** What breaks first at 1,000 users: cost, speed, security or the people?

## Combining routes

The usual order for a non-technical founder with a confirmed problem and no sensitive data:

1. Deliver by hand to three to five customers.
2. Build a prototype of the one path in an AI builder to show the next five.
3. When someone asks "when can I start", pay for a review, then either keep the code with an experienced developer or have the path rebuilt by a freelancer or a software house, with the prototype as the specification.

Each step is a decision point with its own success number. Skipping to step 3 is the expensive mistake. Staying at step 2 with real customers' data and no review is the dangerous one.

## Costs people forget

- Extra credits or usage charges in builders and no-code tools.
- Domain, company email, a password manager, a code repository, hosting, a database with backups. `runway-and-unit-economics` has a calculator for the monthly bill.
- A security review before real data.
- Maintenance: updates, bugs, backups, customer questions. Ask every supplier what a month costs and what it includes.
- The founder's time: decisions, testing, content, customer contact.
- Changes after the first users. Always more than expected.

## Worked example (made up)

Two co-founders in Tallinn, neither technical, want a tool that lets training venues see which trainers have cancelled. Evidence: nine conversations with trainers they did not know, two venues said they would pay, nothing sensitive. Budget €15,000, of which they want €8,000 left after the first version.

- By hand: open. They can collect cancellations by message and send venues a daily list. Starts Monday.
- AI builder: open, for a prototype with made-up data.
- No-code: open, but they would rather keep the option to move the code.
- Technical co-founder: not needed yet. The technology is not the advantage.
- Freelancer: open later, for a rebuild of the proven path.
- Software house: closed for now. The budget left for version one is €7,000 and the path is not proven with paying venues.

Decision: by hand for four weeks with two venues, prototype in a builder in parallel, review before real data. Fallback: a freelancer for a fixed first stage if both venues pay in month two.
