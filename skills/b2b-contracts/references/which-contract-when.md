# Which contract, and when

Contents: 1. The short answer. 2. Decision tree. 3. The documents and how they fit. 4. Online terms or a negotiated contract. 5. When you need no contract. 6. What should not be signed yet.

## 1. The short answer

Use the smallest set that covers the real risk. Each extra document costs a review on the other side, and a review costs weeks. For a first paying business customer the usual set is an order form with a subscription agreement behind it, plus a data processing agreement if personal data is involved. Everything else is an answer to a specific question.

## 2. Decision tree

Go from top to bottom. Stop at the first line that describes today.

| Where the deal stands | Document | Template |
|---|---|---|
| First talk, demo, price list, nothing secret | none | see section 5 |
| One side must show something that is really secret: source code, unpublished figures, security details | confidentiality agreement | `assets/nda.html` |
| The product is unfinished, the customer gives time and opinions, little or no money | design partner letter | `assets/design-partner-letter.html` |
| The product works, the customer wants proof on its own data, and pays for a limited test | pilot agreement | `assets/pilot-agreement.html` |
| Many small customers, standard price, nobody negotiates | your online terms, accepted at sign-up | skill `terms-of-service` |
| One customer wants its own price, term, invoice or signature, but accepts your terms | order form that refers to the terms | `assets/order-form.html` |
| The customer's lawyer negotiates | subscription agreement and order form | `assets/saas-agreement.html`, `assets/order-form.html` |
| The customer needs a promise on availability or answer times | service level agreement, listed in the order form | `assets/sla.html` |
| You build, migrate or connect something for this customer | statement of work under the subscription agreement | `assets/statement-of-work.html` |
| A signed contract changes: more users, new price, longer term | amendment. For extra users alone a second order form is enough | `assets/amendment.html` |
| Renewal on the same terms | nothing if it renews by itself, otherwise a new order form | `assets/order-form.html` |
| The customer insists on its own paper | do not fill ours: review theirs | skill `contract-review` |
| The other side sells or refers for you | partner agreement | skill `partnerships-and-expansion` |

Added at any point: **personal data processed for the customer**, a data processing agreement before the first real record goes in (GDPR Art. 28(3)), skill `data-processing-agreement`. **An AI agent that acts by itself**, the annex from `ai-agent-liability`.

## 3. The documents and how they fit

```text
Order form              what, how many, how much, from when, until when; lists all documents with versions
  Subscription agreement  the rules that stay the same for each order
    Service level agreement   availability, answers, credits
    Data processing agreement personal data; wins on questions of personal data
    Security measures         the list the agreement refers to
  Statement of work       one piece of work; wins for that work only
Amendment               changes one signed text
```

Three rules keep the set readable:

1. A number lives in one document. The price is in the order form, never in the agreement. The liability limit is in the agreement, never in the order form.
2. The order form lists each document with a version. A link to a page that can change is not a version.
3. The subscription agreement says which document wins when two disagree.

`scripts/deal_pack.py` checks the set for these faults.

**Confidentiality agreement and later contracts.** The subscription agreement has its own clause. Say in the later contract which one applies from then on, or information is under two different periods.

**From pilot to contract.** Attach the subscription agreement to the pilot. Its review then runs while the pilot runs. If the lawyers start only after a successful pilot, the enthusiasm is gone before they finish.

## 4. Online terms or a negotiated contract

Online terms are enough when all of these are true: the price is on your page; the customer pays by card or a standard invoice; you would treat ten other customers in exactly the same way; the loss you could cause is small compared with your insurance; and the buyer may click on behalf of the company. Keep the record of who accepted which version.

A signed contract is worth its cost when one of these is true: the customer asks for changes; the yearly amount would hurt you if it were not paid; you hold data whose loss would be serious; the customer has to show a contract to an auditor or a supervisor; or you give something unusual (exclusivity, a price for years, source code access).

**One text for all.** Keep the subscription agreement close to your online terms. If a customer signs a contract with other rules, every product change has to be checked against two texts.

**Negotiated and standard terms are treated differently.** A sentence you use for many customers is judged more strictly in Germany, the Netherlands, Estonia, Poland and France than a sentence both sides really negotiated. See `references/liability-and-caps.md` section 3. Keep the emails that show a clause was discussed.

## 5. When you need no contract

- **A sales talk or a demo with invented data.** An NDA before the first call signals inexperience and delays the call. Show what is public or harmless.
- **An idea.** An idea alone is hard to protect by contract, and few experienced buyers sign for it. Show the result, keep the method.
- **An investor's first meeting.** Many investors refuse as a rule. Share secrets later or not at all.
- **An interview about the customer's problem.** Consent for a recording is a different matter: skill `consent-and-forms`.
- **Free software under an open licence.** The licence is the contract.

"No contract" does not mean "no rules". An accepted offer by email is a contract in most cases (`references/form-and-signature.md` section 1). So write "this is a proposal, we are bound only when both have signed" while you still negotiate.

## 6. What should not be signed yet

Stop and tell the founder before you draft, if one of these is true:

| Situation | Why | First step |
|---|---|---|
| There is no company yet, or it is not registered | the founder may be liable personally | `company-formation` |
| The code belongs to a freelancer, an employer or a university | you would promise rights you do not have | `ip-and-open-source` |
| The product needs a licence (payments, medical, insurance, credit) | no contract cures a missing licence | `regulated-product-check` |
| The buyer is a bank, insurer or another financial entity under the DORA regulation | the contract needs additional mandatory content (Regulation (EU) 2022/2554, Art. 30) | lawyer, and `security-questionnaire` |
| The buyer is a public authority | procurement rules decide on the contract text | lawyer, `contract-review` |
| The buyer is a consumer or a sole trader who may be protected like one | these templates are for business customers | `terms-of-service` |
| The customer wants exclusivity, shares, a right to buy the company, or your source code | it binds the company for years and affects funding | lawyer, `cap-table-and-terms` |
