# Reference case: B2B SaaS subscription

This case is drawn from several public documents of this type and names none of them on purpose. The model wording is our own. It is not a text to publish: adapt it to the product facts and have a lawyer in the right country review it.

Complete worked example: `assets/example-terms-b2b-saas.md`. Clause method: `references/clause-blueprint.md`.

## 1. What this type is

A business pays a recurring fee to use software you run. The company account has an owner or administrator who invites people. The customer puts its own data in, often including personal data of its staff and clients. You are therefore three things at once: a seller, a host of other people's content, and usually a processor of personal data.

It stops being this case when a private person can sign up (add `case-consumer-app.md`), when consumers find and book your customers through your site (`case-marketplace.md`), when software acts on its own for the user (`case-ai-agent.md`) or when the API is the product (`case-api-platform.md`).

## 2. Clause map

| Clause | Good documents | Weak documents | Why it matters | Provision |
|---|---|---|---|---|
| Who may be a customer | Limit the service to businesses, ask for a register or tax number at signup, and carve out sole traders whom national law protects | Say "business only" in the text while the form accepts anyone | A person treated as a consumer brings withdrawal, conformity and unfair-terms rules with them | CRD Art. 2(1); Poland: KC art. 385(5) |
| Trial and paid contract | Two separate contracts, two moments, a warning before trial data is deleted | Trial turns into a paid plan with no active step | You must be able to show when payment was agreed | Directive 2000/31/EC Art. 10 |
| What is included | Plan page with date is part of the contract; quotas say what happens at the limit | "Features may change at any time" | The paid scope is what the customer bought | UCTD logic in B2B through national law (de § 307 BGB) |
| Changes to the service | Improvements are free to make; a material cut needs notice and a refund or exit | Any change, no notice, no liability | A buyer's lawyer strikes it first | national law on standard terms |
| Renewal and price change | Notice long enough to leave before the new price applies; increase only from the next period | Renewal for a long fixed period with an early deadline that nobody is reminded of | Most disputes of this type are about renewal | national law; Data Act Art. 25(2)(d) limits the notice for switching |
| Availability and support | Defined measure, defined maintenance windows, a remedy that is easy to claim. Or an honest statement that no percentage is promised | A percentage on the sales page that the terms take back | The two texts are read together | contract law |
| Suspension | Listed reasons, prior notice unless there is danger, only as wide as needed, lifted when the cause ends | Suspension "at our discretion" | For hosted content you owe reasons anyway | DSA Arts 14, 17 |
| Customer data | Customer keeps its data; the provider's licence is limited to running the service; use for statistics is described and limited | A broad, permanent licence to everything uploaded | Blocks sales to any careful buyer; conflicts with the processing agreement | GDPR Art. 28(3)(a); Data Act Art. 13(5) |
| Processing agreement | Concluded together with the terms, with a scope annex and a vendor list | One sentence that "both parties comply with GDPR" | A contract with fixed content is mandatory | GDPR Art. 28(3) |
| Liability | One modest cap, clear base, carve-outs for intent, gross negligence where required, injury, and mandatory law | "No liability whatsoever", or a cap that also covers intent | An overreaching clause can fall away entirely, leaving no cap | pl KC art. 473 § 2; de §§ 276(3), 307, 309 Nr. 7 BGB; ee VÕS § 106(2) |
| Third-party rights | Provider defends the customer if the service itself infringes; customer answers for its content | Only the customer indemnifies | One-sided risk is the usual sticking point in sales | contract law |
| Switching and exit | A section or addendum with notice, transition, export, retrieval, deletion and charges | Data deleted at once, export for a fee, "all fees for the rest of the term are due" | These clauses are mandatory for data processing services | Data Act Arts 23 to 29 |
| Change of terms | Listed reasons, notice by email, exit, old versions kept | Continued use counts as consent | A clause that is too wide may bind nobody | de § 308 Nr. 5 and § 307 BGB; pl KC art. 384(1) |

## 3. Decisions the founder must make

1. **Who is let in.** Registered businesses only, sole traders too, or everyone. The signup form must do what the terms say.
2. **Monthly, annual or both.** With an annual plan decide now what happens if the customer leaves early. The Data Act lets the customer switch during the term; you may agree a proportionate early termination charge, disclosed before the contract (Art. 29(4), recital 89).
3. **Uptime.** Promise a percentage only if it is measured. Otherwise promise effort, notice and a remedy for long outages.
4. **The cap.** Its amount, its base (fees paid in the last [n] months) and what sits outside it. Check it against your insurance.
5. **Data after the end.** One set of periods for the terms, the privacy policy and the processing agreement. The retrieval period is at least 30 calendar days where the Data Act applies.
6. **What you may learn from customer data.** Nothing, aggregated statistics, or product improvement. Training AI on customer content is a separate decision and never hidden in a licence clause.
7. **Whose paper.** Up to which contract value you refuse changes to the standard terms.

## 4. Data Act switching rules: the part most terms still miss

Regulation (EU) 2023/2854, Chapter VI, applies to providers of **data processing services**. The definition (Art. 2(8)) turns on on-demand network access to a shared pool of scalable, elastic computing resources; recital 81 counts software as a service among the delivery models. There is no exemption for small companies in this chapter. Whether your product meets the definition is a question for the lawyer. Assume that it does for ordinary multi-tenant SaaS.

The written contract must be available before signing in a form that can be stored, and contain at least (Art. 25):

- switching to another provider or to the customer's own infrastructure on request, without undue delay
- a notice period of at most **two months** to start it
- a transition of at most **30 calendar days** after that notice; if this is technically not feasible, you say so within 14 working days with reasons and name another period of at most seven months; the customer may extend the transition once
- during the transition: reasonable help, continuity of the service, information on known risks to continuity, a high level of security
- support for the customer's exit strategy, with all relevant information
- the end of the contract when switching succeeds, or at the end of the notice period if the customer only wants erasure, and a notice to the customer that it has ended
- an exhaustive list of the data and digital assets that can be exported, and an exhaustive list of internal data that cannot because of trade secrets
- at least **30 calendar days** to retrieve data after the transition
- full erasure of the exportable data afterwards
- the switching charges, which may not exceed your cost and are **banned altogether** from the day named in Art. 29(1): read it there

Outside the contract you also publish a register of export structures and formats (Art. 26), and on your website the jurisdiction of your infrastructure and your safeguards against unlawful access by third-country governments, with the page named in the contract (Art. 28). Exports come in a structured, commonly used, machine-readable format (Art. 30(5)).

Limits: a service mostly custom-built for one customer and a non-production version for testing are partly or wholly outside (Art. 31), and the customer must be told so before signing.

The Commission has published optional model clauses for cloud contracts (Recommendation (EU) 2026/2394). A proposal, COM(2025) 837, would lighten the regime for some providers and contracts. So open the current consolidated regulation on EUR-Lex and draft from that text.

## 5. Traps

- **B2B is not lawless.** German courts test standard terms between businesses (§ 307 BGB), Estonia presumes the consumer list applies, Poland protects some sole traders. A US-style exclusion may leave you with no limit at all.
- **The order form contradicts the terms.** State the order of precedence.
- **Invited users.** They have no payment duty, but they are people with rights. Give them a short set of rules, not the company's liability clause.
- **Late payment.** Business payment terms and interest follow the national acts under Directive 2011/7/EU. Do not invent a rate: refer to the statutory one.
- **Data clauses imposed on the customer.** Terms on data access and use, or on liability for data duties, that you impose unilaterally may not bind the other business if they are unfair, for example when they stop it from getting a copy of its data (Data Act Art. 13).

## 6. Model wording for the clauses specific to this type

> **Trial.** The trial contract is concluded when you create the account and ends after [number] days. It never becomes a paid contract by itself. We will remind you [number] days before we delete trial data.

> **Paid subscription.** The paid contract is concluded when you select a plan, accept these terms and confirm the order. We send the confirmation, with the accepted version of the terms, to the account owner's email address.

> **Changes to the service.** We may improve and change the service. If a change materially reduces a function included in your plan, we tell you at least [number] days before. You may then end the contract from the day of the change and we refund the fees for the unused period.

> **Suspension.** We may restrict access if (a) an invoice stays unpaid [number] days after a reminder, (b) use of the account endangers the security of the service or of others, or (c) the law requires it. We give notice first unless this would increase the danger. We restrict no more than needed, state the reason, and restore access without delay once the cause has gone. Your data is not deleted because of a suspension.

> **Your data.** Data you put into the service remains yours. We use it only to provide, secure and support the service for you, and as the processing agreement allows. We do not use its content to train AI models [unless you switch this on in the settings].

> **Switching and exit.** You may ask at any time to move your exportable data to another provider or to your own systems, or to have it erased, with [up to two months'] notice. The switch is completed within 30 calendar days after the notice period. Annex [n] lists what you can export, in which format, and what we do for you during that time.

> **Liability.** Nothing in these terms limits liability for intent, [gross negligence], injury to life, body or health, or where the law does not allow a limit. Otherwise our total liability for events in one contract year is limited to [the fees paid for the 12 months before the event]. [National wording: lawyer.]

## 7. Provisions to open

Data Act: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2854 . Model clauses: https://eur-lex.europa.eu/eli/reco/2026/2394/oj/eng . Proposal for changes: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52025PC0837 . The rest is in `references/platform-duties.md` and `references/country-layer.md`.
