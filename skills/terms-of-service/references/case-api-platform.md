# Reference case: API or developer platform

This case is drawn from several public documents of this type and names none of them on purpose. The model wording is our own. It is not a text to publish: adapt it to the product facts and have a lawyer in the right country review it.

Start from `case-b2b-saas.md`, including its section on Data Act switching rules. This file adds what changes when software, not a person, is the user.

## 1. What this type is

A developer gets a key and builds your service into their own product. Three relations meet: you and the developer (your contract), the developer and its end users (its contract), and you and those end users (none, but their data may pass through you). There are two sub-types, with opposite interests:

- **The API is the product.** The developer pays per call or volume. It needs stability, limits it can plan with, and an uptime promise.
- **The API opens your main product to others.** Apps by third parties reach your customers' data. You need rules on data use, security and fair access.

Say in the first section which one it is. Many weak documents mix them and end up with rules that fit neither.

## 2. Clause map

| Clause | Good documents | Weak documents | Why it matters | Provision |
|---|---|---|---|---|
| Keys and credentials | One key per app and environment, kept secret, rotate and revoke in the console, report a leak at once; charges after a report stop | Developer liable for all use of a key without end | Leaks happen; the rule must be workable | contract law; GDPR Art. 32 |
| Permitted use | Build and run applications; clear list of what is not allowed; resale rules | "Any use we consider inappropriate" | Developers invest on the strength of it | national law on standard terms |
| Rate limits and quotas | Published numbers, response headers and error codes in the documentation, warning, a way to ask for more | Limits can change at any time without notice | A silent cut breaks somebody's product | contract law; Data Act Art. 23 for obstacles |
| Versions and deprecation | Definition of a breaking change, minimum notice, parallel running of versions, exceptions for security and law | "We may change or stop the API at any time" | The clause developers look for first | contract law; for platforms P2B Art. 3(2) |
| Documentation | Named as part of the contract; decides what "works as described" means | Not mentioned | It is the specification | contract law |
| SLA | Measure, exclusions, credits, deadline to claim, and the right to leave after repeated failures | Percentage with credits as the only remedy for everything, even intent | Credits can be a remedy, not a way round mandatory liability | national law |
| Usage and billing | Which calls count, failed calls, rounding, live usage, alerts and a hard cap | Provider's metering is final | Bill shock is the main dispute | national law; burden of proof |
| Data passing through | Processor role, retention of payloads and logs, region, no reuse | Vague "we may use data to improve" | The developer has promised its own users something | GDPR Art. 28 |
| End users of the app | Developer has its own terms and privacy notice, passes on the necessary rules, handles support | Tries to bind end users directly by a link | You have no contract with them | contract law |
| Data of your customers | Minimum scope, purpose limit, deletion on uninstall, no training of AI models without permission | Only a ban on "misuse" | Third-party apps are a common way data leaks | GDPR Arts 5, 28, 32 |
| Interoperability | States that mandatory rights to observe, test and decompile for interoperability remain | Total ban on reverse engineering | That part of the ban is void | Directive 2009/24/EC Arts 5(3), 6, 8 |
| Client libraries | Refers to the open-source licence of each library | Terms contradict the licence | Two licences for the same code | the licence text |
| Suspension | Limits first, then the key, then the account; notice unless there is danger; reasons | Immediate shutdown at will | It switches off all end users of the app | DSA Art. 17 where content is hosted |

## 3. Decisions the founder must make

1. **Your promise of stability.** How many months' notice for a breaking change. Promise what your team can keep.
2. **What counts as breaking.** Removing a field, changing a type, a default, an error code or an authentication method. New optional fields usually are not.
3. **Hard stop or overage.** When the quota ends: reject calls, or bill them up to a maximum the developer set.
4. **Competing products.** A ban on building a competitor is common and hard to enforce, and competition law can limit it. Ask the lawyer before you add one.
5. **Resale.** May the developer sell bare access under its own name.
6. **Retention of payloads and logs.** Default periods, zero retention as an option, and what support staff can see.
7. **SLA from which plan.** And whether the free tier is excluded in plain words.

## 4. Traps

- **A free tier is a contract.** It still needs terms on data, security and ending.
- **Private developers.** A hobbyist who signs up for private purposes is a consumer. Limit the service to professional use at signup, or apply the consumer rules.
- **Switching rules.** A platform that is a data processing service owes the Data Act clauses, open interfaces to customers and new providers free of charge for switching (Art. 30(2)), and structured exports (Art. 30(5)). Charges for switching, egress included, are at cost at most and then banned from the day named in Art. 29(1). For parallel use, egress may be passed on at cost (Art. 34).
- **Marketplace for apps.** If consumers can get third-party apps through you, the P2B Regulation and the DSA may apply: use `case-marketplace.md`.
- **AI models behind the API.** Add `case-ai-agent.md`. The developer may be the provider of its own AI system under the AI Act, and needs information from you to comply.
- **Security research.** Forbid attacks, and publish a route for reporting vulnerabilities in good faith.
- **Benchmarks.** Blanket bans on publishing test results are disliked and doubtful. Ask for fair methods instead.

## 5. Model wording for the clauses specific to this type

> **Keys.** Each key belongs to one application. Keep it secret and never put it into code that runs on a user's device. If a key may have leaked, revoke it in the console or tell us at once. You do not pay for use by others after you have revoked it or told us[, or for obvious misuse that we could have recognised].

> **Limits.** The limits of your plan are in the documentation. When you reach one, the API answers with [error code] and says when you can try again. You can ask for a higher limit in the console. We lower a limit only with [number] days' notice, unless a lower limit is needed at once to keep the service secure or stable. Then we tell you without delay and lift it as soon as we can.

> **Versions.** A change is breaking if an application that follows the documentation stops working because of it. We announce breaking changes by email and in the change log at least [number] months ahead and keep the old version running until then. The period may be shorter only where the law, a security risk or a supplier outside our control forces us. Then we give as much notice as possible.

> **Usage records.** We count [successful requests] as described in the documentation. You see your use in the console [with a delay of up to number hours]. If you think a count is wrong, tell us within [number] days of the invoice. We show you the records behind it. If they do not support the amount, we correct it.

> **Your application and its users.** You run your application under your own terms and privacy notice. You make sure that its users keep to the usage rules in annex [n]. You are their contact for support.

> **Data from our customers' accounts.** Request only the permissions your application needs. Use the data only for the function the customer switched on. Do not sell it, do not use it to train AI models without the customer's express permission, and delete it within [number] days after the customer disconnects the application.

> **Interoperability.** Nothing here limits the rights that the law gives you to observe, study and test software or to decompile it where this is necessary for interoperability.

> **Service credits.** If monthly availability is below [percentage], you get [credit scheme] on request within [number] days. If it is below [percentage] in [number] months within [period], you may end the contract at once and get back prepaid fees for the unused time. Rights that the law does not let us limit remain.

## 6. Provisions to open

Software Directive: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32009L0024 . Data Act: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2854 . P2B and DSA: `references/platform-duties.md`.
