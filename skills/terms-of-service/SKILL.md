---
name: terms-of-service
description: Writes or reviews terms of service for a European tech startup and ends with a draft in the market's language, a product facts sheet, checkout and withdrawal texts, an acceptance-record spec and a list of points for a lawyer. Has anonymous reference cases for B2B SaaS, consumer apps, AI assistants and agents, APIs, marketplaces and free betas, and three complete worked examples. Use when a founder says "write our terms", "regulamin dla firm", "regulamin aplikacji", "AGB for our SaaS", "CGV / CGU", "terms for our AI agent", "who is liable for what the agent does", "API terms", "beta terms", "check my terms", "can I limit my liability", "how do I change my terms". Not for the privacy policy (use `privacy-policy`), the processing agreement (use `data-processing-agreement`), a refund policy page (use `returns-and-refunds`), checking all legal pages against the live site (use `legal-docs-audit`) or negotiated enterprise contracts.
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Terms of service

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder walks away with terms that describe what the product really does: who may use it, when each contract is concluded, what a plan includes, how payment, renewal, cancellation, complaints, withdrawal, content rules and changes work. Or, in review mode, with a findings report on existing terms. Every result is a draft for a lawyer's review and says so in its first lines.

This skill does not paste a template, does not copy another company's terms, and does not draft for regulated services (financial, health, gambling, products for children, marketplaces that hold consumers' money) before the founder has seen a lawyer.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Why this skill works the way it does

Terms fail in three ways. They describe a product that is not this one. They contain clauses that are void towards the people who read them, most often liability exclusions and "no refunds" shown to consumers. Or the company cannot prove who accepted which version. So the method is: facts first, the right variant for each audience, each clause checked against what the law makes mandatory, and acceptance records designed with the text.

A wrong clause is not neutral. An unfair term does not bind the consumer and a court will not trim it into a fair one, so over-reaching protects less than a modest clause. A missing withdrawal notice extends the withdrawal period by up to 12 months. A wrong order button means the consumer is not bound at all. Tell the founder these consequences when they ask for "the strongest possible terms".

Y Combinator's legal talk for founders treats terms as something a generator can cover in simple cases, with lawyer money reserved for products that are sensitive. That is a US view from 2018. In Europe, consumer law, the Digital Services Act and national rules on cancellation make the simple case rarer. This skill keeps the spirit, which is to spend lawyer time where it matters: it produces a specific draft and a short list for the lawyer instead of a blank brief. The cookbook articles behind it are marked as not yet reviewed by a lawyer. Say so at hand-over.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md` and `startup/legal/` (privacy policy, inventory, vendor list, processing agreement, earlier terms). Do not ask for what is there.
2. Decide the mode: **write** or **review**. And which documents: one product can need two (business customers and their end users).
3. Inspect what you can: the pricing page, signup and checkout, the billing code and payment provider configuration, cancellation and deletion flows, emails sent after purchase.
4. **Stop check.** If the product is a financial, payment, insurance, health, gambling or children's service, a marketplace that takes consumers' money for third parties, or anything that needs a licence, say first that a lawyer is needed before terms are drafted, and offer the product facts sheet and the lawyer brief only. Use `regulated-product-check` if unsure.
5. Ask only what you cannot find out, at most five questions in one message. Usually: (1) company country and customer countries; (2) who buys: businesses, consumers, both, and can a private person or sole trader sign up; (3) what is sold and how it is charged: subscription, one-off, download, trial; (4) do users store or publish content, do the customer's own clients use the product; (5) how do cancellation and refunds work today.

## Workflow: write mode

1. **Fill the product facts.** Copy `assets/product-facts.md` to `startup/legal/terms/product-facts.md` and fill it from inspection and answers, with evidence codes and gaps. Run the cookbook checklist `documents-your-site-needs` to see which documents the site needs at all. Done when every row is filled or marked as a gap.

2. **Choose the variants and the case.** First the audience: B2B, B2C, END, or a combination (`references/clause-blueprint.md`, top). Then the product type from the table "Which case to load" below. Load one base case, and add another only if the product really has that part. Settle the "Decisions the founder must make" section of each with the founder: propose an answer for each and ask only about those that change the text. If private people or sole traders can buy a "B2B" product, either block that at signup or treat them as consumers: decide with the founder and record it in `startup/decisions.md`. Done when each audience has exactly one document and the case decisions are recorded.

3. **Classify the service.** Load `references/platform-duties.md`. Decide: no user content, hosting service, online platform, marketplace, online intermediation service for business users; micro or small enterprise or not; AI features facing users; and whether the service is a data processing service under the Data Act, which most SaaS products should assume. Done when you can list which DSA, P2B, Data Act and AI Act articles apply and why.

4. **Apply consumer law, if any consumer is involved.** Load `references/eu-consumer-law.md`. Decide for each thing sold: subscription, download, one-off service, free account. Fix the withdrawal handling, the checkout statements and the confirmation email using `assets/checkout-and-withdrawal.md`. Compute a sample refund with the cookbook tool `selling-to-consumers`. Done when each product has its row in the withdrawal table and the texts for checkout exist.

5. **Apply the country layer.** Load `references/country-layer.md` for the company's country and each consumer country: legal notice, cancellation function, withdrawal function, complaint deadline, limits on liability clauses, mediator or arbitration statement, language. Before a duty goes into the draft, open its article (link in that file, or through `references/official-sources.md`), check that it applies to contracts concluded today, and note page and day in the lawyer's list. Done when each national duty is either met in the draft or on the founder's task list.

6. **Draft clause by clause.** Load `references/clause-blueprint.md`, the clause map of the chosen case, and the matching outline in `assets/terms-outlines.md`. Open the worked example for the type, if there is one, to see how the clauses fit together. Its company, numbers and periods are invented: never carry them over as the founder's facts. For each clause write what it must settle from the facts sheet, keep the mandatory elements, leave out the unfair ones. Numbers come from the facts or become gaps. Point the data clause to the `data-processing-agreement` skill and attach its result as an annex instead of writing Art. 28 clauses here. Write natively with `references/native-drafting.md`. For an AI agent write the action table first (`references/case-ai-agent.md` section 3) and check each row against the product. Done when no clause describes something the product does not do.

7. **Design acceptance and changes.** Load `references/acceptance-and-changes.md`. Write the change clause with listed reasons, notice and exit. Fill `assets/acceptance-log.md` as a spec for the developer: versions with permanent addresses and hashes, the acceptance record, separate consumer statements. Tell the founder that the privacy policy needs a row for these records. Done when the founder knows what to build for the terms to be provable.

8. **Check consistency.** Deletion periods, export windows, vendors, roles and complaint deadlines must equal those in the privacy policy, the processing agreement and the pricing page. Fix or record the contradiction. Done when a search for every number in the draft finds the same number elsewhere.

9. **Review your own draft.** Load `references/review-rubric.md` and run sections A to G. Fix, or turn into gaps and lawyer points.

10. **Hand over.** Write the files under Output. Tell the founder, in this order: that the draft is a base and goes live only after a lawyer has confirmed it; what must be built first (order button, statements, withdrawal and cancellation functions, acceptance log, confirmation email); the gaps; the lawyer's list, with the liability clause always on it. Append decisions to `startup/decisions.md`.

### Which case to load

| The product | Load | Worked example |
|---|---|---|
| software that businesses subscribe to | `references/case-b2b-saas.md` | `assets/example-terms-b2b-saas.md` |
| app or online service that private people pay for | `references/case-consumer-app.md` | `assets/example-terms-consumer-app.md` |
| AI assistant, or AI agent that acts for the user | the base case for the buyer, plus `references/case-ai-agent.md` | `assets/example-terms-ai-agent.md` |
| API, SDK or developer platform | `references/case-b2b-saas.md`, plus `references/case-api-platform.md` | none: use the SaaS example with the case wording |
| marketplace, booking or matching platform | `references/case-marketplace.md`, with one document for each side | none: a lawyer drafts from the clause map |
| free beta, test version or pilot | `references/case-free-beta.md` | none: the model wording is nearly the whole document |

The cases are drawn from several public documents each and name none of them. If the founder asks whose terms they are based on, say that they are a synthesis in our own words. Do not guess at companies. If the founder brings another company's terms as a model, use them only to find topics, never text.

## Workflow: review mode

1. Read the terms and note date and version. Read the checkout, signup and cancellation flows if you can reach them: half of the findings live there, not in the text.
2. Fill the product facts as far as possible, so that you can test the terms against the product.
3. Classify the service and the audiences, and load the matching case (steps 2 and 3 above). Use its clause map as the yardstick: the "weak documents" column names the usual findings. The most common finding is terms written for the wrong audience.
4. Run `references/review-rubric.md` sections A to G with `references/eu-consumer-law.md`, `references/platform-duties.md` and `references/country-layer.md` open.
5. Report: stop conditions first, counts by severity, findings with the quoted clause, the provision, and the replacement text or the decision needed, then the lawyer's list and the limits of the review. Save it as `startup/legal/terms/review-<date>.md`.
6. Offer to redraft in write mode.

## Tools

Run from this skill's directory.

```bash
# Which documents does the site need? (checklist; pass the numbers already done)
python3 scripts/cookbook_tool.py show documents-your-site-needs
python3 scripts/cookbook_tool.py run documents-your-site-needs done=1,3

# Refund when a subscriber withdraws within 14 days (calculator)
python3 scripts/cookbook_tool.py show selling-to-consumers
python3 scripts/cookbook_tool.py run selling-to-consumers price=120 period=365 used=10 informed=1 asked=1
```

Pass the founder's own price, period and days, and say which inputs were defaults. The calculator covers digital services, not downloads or goods. If Python is not available, read `tools/documents-your-site-needs.json` and `tools/selling-to-consumers.json` and follow them by hand.

To hand a document over, export it. The script reads Markdown, needs no installation beyond a browser for PDF, and sends nothing:

```bash
python3 scripts/document.py check startup/legal/terms-business.<lang>.md                                  # text in [square brackets] is still missing
python3 scripts/document.py render startup/legal/terms-business.<lang>.md --out startup/legal/terms-business.<lang> --pdf --lang <lang>
python3 scripts/document.py compare startup/legal/terms-business.<lang>.md returned.docx --out startup/legal/changes.md
```

Before the final export delete the notes for the drafter, the lawyer list and the intro of a worked example: the script prints everything in the file. Send the lawyer the text in the format they ask for and publish the terms as a web page; the PDF is the copy that goes with the confirmation email and into the version archive. `--lang` takes en, pl, de, fr, nl or et. The export stays marked as a draft. `--final` works only when nothing is missing and `--reviewed-by` and `--reviewed-on` carry the name and date the founder gave you; never fill them in yourself. After `compare`, go through every difference: accept, refuse or answer. It also lists changes made in Word without tracking.

## Output

All under `startup/legal/`:

| File | Content |
|---|---|
| `terms-business.<lang>.md`, `terms-consumers.<lang>.md`, `terms-users.<lang>.md` | the drafts that apply, each with the draft notice on top, annexes, a change log, the "to confirm with a lawyer" list and open gaps |
| `terms/product-facts.md` | what the product does, with evidence and gaps |
| `terms/checkout-and-withdrawal.md` | checkout summary, button, statements, confirmation email, withdrawal function and form, per country |
| `terms/acceptance-log.md` | version table and the acceptance record spec |
| `terms/legal-notice.<lang>.md` | the company details block the country requires |
| `terms/lawyer-brief.md` | from `assets/lawyer-handoff.md` |
| `terms/review-<date>.md` | review mode only |

## Quality bar

- Is the first line of each draft `Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.`?
- Does every clause describe something the product does, with numbers from the facts sheet?
- Is each audience served by its own document, with no liability cap or "no refunds" shown to consumers?
- Is the moment each contract is concluded stated, including trial and paid stages?
- For consumers: are the withdrawal handling, the checkout statements, the button wording, the confirmation and the model form correct for what is sold?
- Are the national duties of each country met or listed as tasks: legal notice, cancellation function, withdrawal function, complaint deadline, mediator?
- Does the handover list each article the draft depends on, with the page and the day it was read, or the word "unchecked"?
- If users store or publish content: are the moderation rules, the reporting route with its four elements, reasons for restrictions and the contact points in the terms?
- Is every row of the case's clause map covered, or left out with a reason?
- For SaaS and other cloud services: are the switching, export, retrieval and erasure clauses of the Data Act there, with the public page they refer to on the task list?
- For an AI agent: do the terms say which actions need approval, what limits, stop and log exist, and what the provider answers for, and does the product really have these controls?
- Is nothing left over from a worked example: name, price, number or period?
- Does the change clause list reasons, give notice and an exit, and is every version kept?
- Is there a spec for recording who accepted which version?
- Is there no link to the EU ODR platform and no law that no longer exists?
- Do periods and vendors match the privacy policy and the processing agreement?
- Is the lawyer's list specific, with the liability clause and the withdrawal handling on it?

## When to bring in a specialist

A lawyer before drafting: regulated services; marketplaces handling consumers' money; products for children; a German-law liability clause; an AI agent that spends money or accepts contracts for its users; any plan to sell to consumers in a country whose layer you could not confirm.

A lawyer after drafting, for every set of terms: the points in `terms/lawyer-brief.md`. Bring the draft, the facts sheet and phone screenshots of signup, checkout, the confirmation email and cancellation. Ask for a list of void clauses and a tracked-changes version, not for "new terms".

A tax adviser or accountant: invoices, VAT on cross-border digital sales, whether a merchant of record changes who the seller is. See `payments-europe`.

When a business customer wants to negotiate, the online terms stop being enough: use `b2b-contracts` for our own agreement or `contract-review` for theirs, and have a lawyer check the result.

Other founders are a good source on what customers push back on and which clauses they regretted: a Founders Dojo Circle is one place to ask, https://japonics.io/startups/founders-dojo . It does not replace the review.

## Related skills

- `privacy-policy`: must agree with the terms on roles, vendors and periods
- `data-processing-agreement`: the annex for customers' personal data
- `returns-and-refunds`: the public policy on withdrawal, returns, refunds and complaints; the terms hold the contract clause and must say the same
- `consent-and-forms`: checkboxes and consents at signup and checkout, separate from accepting the terms
- `data-map-and-vendors`: where the data goes and which suppliers and model providers are involved
- `honest-marketing`: claims, reviews, price reductions and offers that the terms must not contradict
- `cookie-consent`: consent for what the site stores
- `legal-docs-audit`: all public legal pages checked together and against the live site
- `launch-compliance-check`: the wider go or no-go check before launch, of which the terms are one part
- `payments-europe`: payment providers, merchant of record, holding money for others
- `pricing`: plans and price changes that the terms then describe
- `regulated-product-check`: whether a licence or sector law applies
- `ai-act-check`: AI features beyond the transparency clause
- `launch-readiness`: the checklist these documents feed
- `b2b-contracts`: a negotiated agreement, order form, SLA or pilot for one business customer.
- `ai-agent-liability`: clauses for an agent that acts.
- `data-act-and-switching`: switching and exit clauses for cloud and SaaS providers.
- `app-store-launch`: when the store is the seller.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

Built on two articles of the Japonics Startup Cookbook, where the same tools run in the browser: [Documents your site needs](https://japonics.io/startups/cookbook/documents-your-site-needs) and [Selling to consumers](https://japonics.io/startups/cookbook/selling-to-consumers). Both are marked as not yet reviewed by a lawyer.

Primary sources opened for this skill are listed in `references/sources.md`: Directives 2011/83/EU, (EU) 2019/770, 93/13/EEC, (EU) 2019/2161, (EU) 2023/2673, (EU) 2024/825 and 2000/31/EC; Regulations (EU) 2022/2065, (EU) 2019/1150, (EU) 2023/2854, (EU) 2024/1689, (EU) 2018/302, (EU) 2024/3228, Rome I and Brussels I bis; and the national statutes for pl, de, fr, nl, ee and uk. Method credit: Y Combinator, "Startup legal mechanics" (Carolynn Levy, Jon Levy, Jason Kwon).
