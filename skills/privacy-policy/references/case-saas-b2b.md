# Reference case: B2B SaaS

Anonymous. Put together in our own words from reading several public policies of European and UK software companies with business customers. No company is named, linked or hinted at, and no text is taken from any of them. Every period below is an example to test against your own system, never a default to copy. Not reviewed by a lawyer.

## The product in this case

A web application sold by subscription to companies. An owner opens a workspace, pays and invites colleagues. The team then enters data about its own clients, contacts or staff. There is a marketing site with a demo form, a newsletter, consent-based statistics, a support desk and a few integrations the customer can switch on.

## What decides the quality of this policy: two groups of data

| | Data we decide about (controller) | Data our customer decides about (processor) |
|---|---|---|
| Whose | workspace owners, invited users, leads, site visitors | the customer's clients, contacts, staff, whoever the customer enters |
| Where the rules are | this policy | the data processing agreement; the customer's own policy |
| Who answers a request | we do | the customer; we forward the request and help |
| Sub-processors | listed here as recipients | listed in the agreement, same vendor register |

The policy says this near the top, in words a person who found their own name in the product can use. Two facts blur the line and need a sentence each:

- **Usage data.** Logs that keep the service secure belong to the service. Studying how named users behave to plan the product is our own purpose: controller, own basis, own row.
- **"Aggregated" customer content.** Deriving statistics or data sets from customer content for our own ends is not covered by the processor role just because names were removed afterwards. Either the agreement allows it and the policy says so, or it does not happen.

## Processing situations

| Situation | Data | Purpose | Legal basis | Retention logic | Recipients |
|---|---|---|---|---|---|
| Someone writes to us or books a demo | name, work email, company, message, calendar slot | answer, prepare an offer | steps before a contract at the person's request, Art. 6(1)(b), if they would be the party; otherwise legitimate interest in answering business enquiries, Art. 6(1)(f) | conversation plus [n] months after the last contact, because deals resume | mailbox, scheduling tool, CRM |
| The owner opens a workspace | name, email, password hash or sign-in id, company, role, language | create and run the account | Art. 6(1)(b) if the owner is the contract party (sole trader); Art. 6(1)(f) if the company is | until the account is deleted, then [n] days | hosting, email, sign-in provider |
| A colleague is invited | name, email, role, given by the inviting company (Art. 14: name the source) | access to the workspace | Art. 6(1)(f): the employer's and our interest in giving access; Art. 6(1)(b) only if the user concludes a contract of their own | invitation: [n] days if not accepted; account: until removed by the company or the user | hosting, email |
| Subscription and invoices | billing name, tax number, address, payment status; card data goes to the payment provider | collect payment; keep accounts | Art. 6(1)(b) or (f) for billing; Art. 6(1)(c) for records the tax law requires | the period in national tax and accounting law, counted as that law counts it | payment provider (partly a separate controller), accountant |
| Acceptance of the terms | version, time, account | show what was agreed | Art. 6(1)(f), defending claims | limitation period for contract claims | hosting |
| Support | messages, screenshots, account data | solve the problem | Art. 6(1)(b) or (f), as for the account | [n] months after the ticket closes | ticket system |
| Security logs | IP address, user id, event, time, browser | detect abuse, investigate incidents | Art. 6(1)(f), security of the service | log rotation in days; longer only for an open incident | hosting, error tracking |
| Product analytics on users | user id, feature events, device | decide what to build or fix | Art. 6(1)(f) with an objection route, or consent where the national device-storage rule needs it | [n] months, then aggregated | analytics provider |
| News about our own similar features to users | email, name | direct marketing | national e-communications rule first (some countries always need consent), then either consent (Art. 6(1)(a)) or, where the country has it and all conditions hold, the existing-customer exception alone (`references/lawful-bases.md`) | until objection or withdrawal; keep only a suppression entry | email provider |
| Newsletter to anyone | email, proof of consent | send it | Art. 6(1)(a) with the national rule | until withdrawal; proof for the limitation period | email provider |
| Website statistics | cookie id or none, pages, referrer | see what works | Art. 6(1)(a), or an exemption that really applies | tool setting | analytics provider |
| An integration the customer connects | tokens, chosen fields | the sync that was switched on | processor for customer content; Art. 6(1)(b) or (f) for the token | until disconnected; then the token is revoked and deleted | the integration's own provider, under the customer's account |

## What good policies do

- Put the role split before the list of data, and repeat it where people look: rights, retention, recipients.
- State for invited users that the employer supplied the data, and what the employer can see and do with the account.
- Describe deletion per role: owner, invited user, person in the customer's data. The three get different answers.
- Name each supplier with its legal entity, country and job, in one list that also feeds the agreement.
- Say what happens at the end of an unpaid trial and how long backups live.
- For an integration with a mailbox, calendar or drive: say which fields are read, which are stored, which are written, what is never read, and that data stops flowing on disconnect.
- Quote limited-use promises of the platform whose API is used only if the product keeps them.

## What weak policies do

- "We are usually the controller" with no test for the rest.
- A separate section listing all six legal bases with examples, and a separate list of purposes. The reader cannot connect the two, so Art. 13(1)(c) is not met in substance.
- "We keep data in accordance with applicable law" as the whole retention section.
- "By using the service you agree to this policy." A notice informs. It is not agreed to, and acceptance is not consent.
- "AI service providers, for example to support our operations" with no names, no data and no training statement.
- An objection route that asks for a scan of an identity document from everybody. Art. 12(6) allows extra proof only where there are reasonable doubts.
- The current feature list says call recording, the policy never mentions voice.

## Model wording

Rebuild in the document's language. Every bracket is a fact from the inventory.

> **Whose rules apply.** [Company] decides how the data of workspace owners, invited users, leads and visitors is used, and this policy explains it. What a company enters into its workspace about its own [clients / contacts / staff] belongs to that company's responsibility. We store and process it on its instructions under [the data processing agreement]. If you found your data in a workspace, ask the company that runs it. If you write to us, we pass your request on within [n] working days and tell you to whom.

> **If someone invited you.** Your name, email address and role came from [the company that invited you]. Its administrators can see your profile and [activity in the workspace], change your role and remove your account.

> **How we learn from use.** We record which features a signed-in user opens ([event list or link]) to find faults and decide what to improve. This is our legitimate interest in developing the product (Art. 6(1)(f) GDPR). We do not record what you type into [content fields]. You can object: [setting or address].

> **When a workspace ends.** The owner can export and delete it under [menu path]. We delete the workspace within [n] days and it disappears from backups within a further [n] days. We keep invoices and the record of the accepted terms, because [law / possible claims], for [period].

## Questions the inventory must answer for this type

1. Which party signs the contract: a company or a natural person? It decides between Art. 6(1)(b) and (f) for the owner's data.
2. Does any customer content reach product analytics, error tracking, session recording or a support tool?
3. Can staff open a customer's workspace? Who approves it, and is it logged?
4. What does "delete" do in the database: remove, blank or hide?
5. Does the promised sub-processor notice period in the agreement match how vendors are really added?
