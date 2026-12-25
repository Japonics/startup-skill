# Consistency: between documents, and between documents and the product

A contradiction is worse than a gap. A gap shows the company forgot something. A contradiction shows that one of two statements made to customers is false, and a regulator or opposing lawyer will pick the one that hurts. Not reviewed by a lawyer.

## 1. Between documents

Build one table. Each row is a fact that appears in more than one place. Any row with two different values is a finding.

| Fact | Privacy policy | Cookie information and banner | Terms (each version) | Processing agreement | Site, emails, pricing page |
|---|---|---|---|---|---|
| company name, legal form, address, register and tax numbers | | | | | footer, legal notice, invoices, register |
| contact address for privacy requests and for complaints | | | | | does it work |
| roles: controller for what, processor for what | | | | | |
| list of vendors and sub-processors | | cookies by provider | | sub-processor annex | scripts and SDKs seen |
| countries of processing and transfer mechanisms | | | | | "hosted in the EU" claims |
| retention: account data, after trial, after termination, backups, logs, invoices | | cookie lifetimes | deletion and export clauses | return and deletion clause | what the code does |
| deletion: who can ask, how long it takes, what survives | | | | | account settings |
| notice period for changes to the document | | | | sub-processor change notice | |
| complaint deadline and channel | | | | | |
| marketing: who sends, on what basis, how to stop | | marketing cookies | | | signup boxes, email footers |
| AI features: providers, what is sent, training | | | | sub-processors | product UI |
| age limit | | | | | signup form |
| security claims (encryption, certifications, breach notice hours) | | | | | sales pages |
| supervisory authority and dispute bodies | | | | | |
| governing law and courts | | | | | |
| dates and versions | | | | | "last updated" lines |
| language versions say the same thing | | | | | |

Typical contradictions:

- the policy says data is deleted 30 days after the contract ends, the terms say 90, the processing agreement says "without undue delay";
- the terms call the company a processor for everything, the policy lists analytics and marketing on the same data as its own purposes;
- the sub-processor annex has six vendors, the policy names four, the site loads nine;
- the cookie table lists three cookies, the browser shows fourteen;
- terms updated this year, policy three years old and naming a law that no longer exists;
- the English version was updated and the Polish one was not.

## 2. Between documents and the product

| Document says | Check in reality | Evidence |
|---|---|---|
| "we use only necessary cookies" or no banner at all | storage and network before consent | browser check, scanner section 1 to 3 |
| the banner offers a choice | after "reject", nothing non-essential is stored or called | browser check |
| lists of cookies and vendors | equal to what is observed after "accept" | browser check, scanner signatures |
| data collected through forms | the fields the forms really have, including hidden ones | scanner section 5, the form |
| "we do not share data with third parties" | third-party hosts, SDKs, email and payment providers | scanner section 2, codebase |
| retention periods | a deletion job or documented manual routine exists | code, founder |
| "you can delete your account at any time" | the function exists and does what the policy says | walk the flow |
| double opt-in, consent records | confirmation email is sent, record is stored with time and wording | signup test, database schema |
| unsubscribe in every message | footer of a real marketing email | sample email |
| rights requests answered within a month at this address | the mailbox exists and is read | send a test message |
| data stays in the EU | hosting region, vendors' locations | configuration, vendor list |
| AI: "not used for training" | provider plan and settings | provider console, contract |
| terms: plans, prices, trial, quotas | pricing page and billing configuration | compare |
| terms: cancellation "in the account" | the button exists, and in countries with a cancellation-function rule it is reachable as required | walk the flow |
| terms: withdrawal handling | checkout boxes, button label, confirmation email, withdrawal function | screenshots |
| acceptance of terms | a real act at signup, version recorded | signup, database |
| "terms are available at any time" | the link works without login, old versions reachable | scanner section 4 |
| legal notice | same details as the public register | register entry |
| accessibility statement, where one is required or published | exists and is dated | scanner |
| security page, trust badges, "GDPR compliant" seals | each claim has something behind it | founder; unsupported claims are a misleading practice risk: lawyer |

## 3. What contradictions mean for severity

- The product does something the documents deny (trackers before consent, undisclosed vendors receiving personal data, no deletion where deletion is promised): **blocker**.
- Two documents give different values for the same fact: **serious**, and the fix is a decision by the founder about which value is true, then both documents changed.
- The documents promise more than the law requires and the product does not deliver it (a 24-hour breach notice nobody could meet): **serious**. Either build it or stop promising it.
- Differences in wording with the same meaning: **minor**.

Always fix the product or the fact first, then the document. Rewriting the document to match a practice that is itself unlawful only documents the breach.
