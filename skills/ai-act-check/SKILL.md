---
name: ai-act-check
description: Classifies a startup's use of AI under the EU AI Act (Regulation (EU) 2024/1689) and produces a one-page classification with reasons, a list of duties with their articles, the notices to show users, and a note on who owns AI output. Use when a founder asks "does the AI Act apply to us", "is our AI high-risk", "are we a provider or a deployer", "do we have to say it is a chatbot", "do we need to label AI-generated content", "when do the AI Act deadlines apply", "what is AI literacy", "who owns what the AI generated", "can we copyright our AI logo", or builds a feature that screens CVs, scores people, recognises emotions or generates images, voice or video. Covers prohibited practices, Annex III high-risk areas, Art. 50 transparency, general-purpose models, measures for small companies, national authorities and the UK position. Not for personal data in AI tools, use `data-processing-agreement`. Not for other regulated sectors, use `regulated-product-check`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# AI Act check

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

The founder walks away with one page that says which role the company holds for each AI use, which tier each use falls into and why, and a list of duties with the article and whether each applies today. Plus the wording to show users, and a short position on ownership of AI output. This skill does not issue a conformity opinion, and when a use looks high-risk or prohibited it says stop and see a lawyer before building.

The cookbook articles behind this skill have not yet been reviewed by a lawyer. A classification from this skill is a reasoned first screen. Say so on the page.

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

## Before you start

Read `startup/brief.md`, `startup/build/`, `startup/legal/` and `startup/ai/` if they exist.

The AI Act applies in stages, and the legislator can move them, so guides and slides often give superseded dates. This skill names the article and the stage, not the calendar. Before you state any date, open the Commission's [implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act) and Art. 113 in the current consolidated text on [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), and say where and when you read it. If you cannot open them, give the links and no date.

Ask only what you cannot find:

1. List every place AI is used: inside the product (each feature), and as a tool at work. For each: what goes in, what comes out, who sees the output, and what happens to a person because of it.
2. Whose model is it: built or fine-tuned in house, or someone else's model through an API? Under whose name is the product offered?
3. Where are the company, the customers and the people affected? The Act applies when a system is placed on the EU market or its output is used in the EU, wherever the company sits (Art. 2(1)).
4. Does any use touch hiring or managing workers, education, credit, insurance, health, biometrics, emotions, children, or public services?
5. Is anything already live, and since when? This decides whether a transitional rule in Art. 111 matters.

## Workflow

### 1. Make the inventory of AI uses

One row per use, not per company. A company is often a deployer for the tools its team uses and a provider for the feature in its own product. Use the table in `assets/classification-one-page.md`.

First check that each row is an "AI system" at all (Art. 3(1)): a machine-based system that infers from inputs how to generate outputs such as predictions, content, recommendations or decisions. A fixed rule written by a person (if order is over EUR 100 then free shipping) is not. A language model behind a text box is.

Done when: every use has inputs, outputs, the affected people and the model's origin.

### 2. Decide the role for each use

Load `references/roles-and-classification.md`, section 1.

- **Provider** (Art. 3(3)): develops an AI system, or has it developed, and places it on the market or puts it into service under its own name or trademark, paid or free. An app with an assistant built on another company's model through an API is, as a rule, the app maker's system.
- **Deployer** (Art. 3(4)): uses an AI system under its authority in the course of work.
- **Becoming a provider by accident** (Art. 25(1)): putting your name on a high-risk system, substantially modifying one, or changing the intended purpose of a system, a general-purpose one included, so that it becomes high-risk.

Run the cookbook tool `ai-act-for-small-companies` with the founder's answers as a cross-check.

Done when: each row says provider, deployer or both, with the reason.

### 3. Screen each use, strictest tier first

Same reference, sections 2 to 6. Work in this order and stop at the first tier that fits, but keep checking transparency, because it applies on top of high-risk.

1. **Prohibited** (Art. 5). If a use resembles any item, stop. Do not suggest a workaround. Lawyer before any more building.
2. **High-risk through a product** (Art. 6(1), Annex I): the AI is a safety component of a product, or is itself a product, under EU product law that requires third-party conformity assessment (medical devices, machinery, toys and others).
3. **High-risk by area** (Art. 6(2), Annex III): the eight areas. Compare the intended purpose, including what the website and sales material say, with the wording of each point.
4. **The Art. 6(3) way out**: an Annex III system is not high-risk if it does not pose a significant risk, for example because it only performs a narrow procedural task or a preparatory task. It never applies where the system profiles people. A provider relying on it documents the assessment before launch and registers (Art. 6(4)). Treat a claim to this exception as a point for the lawyer, never as the conclusion.
5. **Transparency** (Art. 50): talks to people; generates synthetic text, image, audio or video; recognises emotions or categorises biometrically; publishes deepfakes or AI-written text on matters of public interest.
6. **General-purpose model** (Art. 51 to 55): only if the company itself trains or substantially modifies a model with general capability and offers it to others.
7. **Everything else**: no specific duties beyond AI literacy (Art. 4), and all the other laws that apply anyway.

Write the reason for each tier in one or two sentences that quote the facts, not the conclusion: "ranks applicants by predicted fit and recruiters see the top 20: Annex III point 4(a)".

Done when: every row has a tier, the article, and the reason, marked known, assumed or unknown.

### 4. Build the duty list

Load `references/duties-and-dates.md`. For each row list the duties for that role and tier, each with its article. Read the timetable first (see "Before you start") and open every article the list depends on, through `references/official-sources.md`. Then mark each duty: applies now, applies later (with the date you read, the page and the day you read it), or depends on a fact still unknown. Every "applies later" also becomes a line with its date in the founder's plan (`startup/brief.md` or the file they plan in). Add the duties that sit outside the AI Act and are usually closer: GDPR (legal basis, Art. 22 on automated decisions, impact assessment), consumer law, sector rules.

For a use that looks high-risk, do not write out a compliance programme. Write: the classification with reasons, the application date as read today, the three decisions to take now (drop or redesign the feature, ask the authority, budget for conformity work), and the lawyer brief.

Done when: every line of `duty-list.md` has an article and a status, and every date in it has a page and a reading date.

### 5. Write the user notices

Use `assets/user-notices.md`: the chatbot line, the label for generated content, the deepfake disclosure, the notice to workers and to people affected by decisions. Put them in the language of each market. Say where each goes in the interface and that it must be shown at the latest at the first interaction or exposure, in an accessible form (Art. 50(5)).

### 6. Record AI literacy

Art. 4 asks providers and deployers to take measures to support the AI literacy of their staff and others who operate AI on their behalf. For a small team this is a short log: which tools, who uses them, what each person was shown (limits, data rules, checking output), and when. Add it to the duty list. `ai-for-founders` writes the team's rules.

### 7. Answer the ownership question, if asked or if the product generates content

Load `references/ai-output-ownership.md`. Split the question in two: may we use it (usually yes, under the vendor's terms) and can we stop others (uncertain, depends on the human contribution and the country). Give the practical steps: keep a record of how it was made with the cookbook tool `who-owns-ai-output`, register a trademark for names and logos, sign transfer agreements with human contributors, and tell users of the product honestly what they get.

### 8. Say where to ask, and hand over

Load `references/authorities-and-where-to-ask.md`. Name the authority for the founder's country, the free first step (the Commission's AI Act Service Desk) and, in Poland and Germany, the national route to an early view. Then tell the founder: the tier of each use, what applies today, the next date, what is unknown, and what a lawyer must confirm. Append decisions to `startup/decisions.md`.

## Tools

Run from this skill's folder.

```bash
# Decision tree: which part of the AI Act applies. One number per question; run with fewer to see the next question.
python3 scripts/cookbook_tool.py show ai-act-for-small-companies
python3 scripts/cookbook_tool.py run ai-act-for-small-companies answers=2,2,1

# Builder: a record of how an AI-assisted work was made (evidence of human contribution).
python3 scripts/cookbook_tool.py show who-owns-ai-output
python3 scripts/cookbook_tool.py run who-owns-ai-output work="..." people="..." tool="..." human="..." changes="..." inputs="..." checks="..." files="..."
```

Tool ids used: `ai-act-for-small-companies`, `who-owns-ai-output`. The decision tree is coarser than the workflow above: where they disagree, follow the stricter result and say why. If Python is not available, read the files in `tools/` and follow them by hand.

## Output

Write to `startup/legal/ai-act/`:

- `classification.md`: one page. The inventory table with role, tier, article and reason per use; known, assumed, unknown; what a lawyer must confirm; date.
- `duty-list.md`: duties per use with article, status and, where a duty starts later, the date with its source, plus the related duties outside the AI Act.
- `user-notices.md`: the wording per market and where it appears.
- `ai-literacy-log.md`: tools, people, what was covered, date.
- `ai-output-ownership.md`: only if step 7 ran.
- `lawyer-brief.md`: only for a possible high-risk or prohibited use: what the system does, on what data, who uses the result, what happens to the person after the decision.

## Quality bar

- Is there one row per AI use, with a role for each, and not one label for the whole company?
- Does every tier cite the article or Annex III point and rest on stated facts about inputs, outputs and affected people?
- Were prohibited practices checked first, and Annex III before transparency?
- Does every duty carry an article and a status, and was the timetable read today on the Commission's page or EUR-Lex, with the reading date written down?
- Was the text of each article the result depends on opened today, with the page and the day next to it?
- Where the Art. 6(3) exception is mentioned, is it marked as needing a lawyer and is profiling ruled out explicitly?
- Are GDPR duties listed alongside, with a note that meeting the AI Act gives no legal basis for processing personal data?
- Is the UK treated separately?
- Does the page say it is a first screen from sources not yet lawyer-reviewed, and list what a lawyer must confirm?
- On ownership: are "may use" and "can exclude others" kept apart, with countries named?

## When to bring in a specialist

A lawyer who has worked on the AI Act, with `lawyer-brief.md`, when:

- any use resembles a prohibited practice;
- any use touches an Annex III area, or the founder wants to rely on Art. 6(3);
- the AI is part of a medical device, machine, toy, vehicle or other product with CE marking;
- the company trains or fine-tunes a model and offers it to others;
- a general model is being repurposed for hiring, credit, education or insurance;
- the product generates realistic images, voice or video of real people;
- a business customer asks for a statement of AI Act compliance in a contract;
- for ownership: before a trademark application, a sale of the code or the company, or when someone alleges copying.

What a lawyer must confirm: the role for each use; each tier and the reading of the Annex III point; any reliance on an exception; which duties apply today and when the later ones start; the notice wording per country.

## Related skills

- `regulated-product-check`: when the same product also falls under sector rules (medical devices, finance, employment).
- `data-processing-agreement`: model providers as sub-processors, and customer data in AI tools.
- `privacy-policy`: telling people about AI features that process their data.
- `ip-and-open-source`: transfer of rights from contractors, licences, trademarks.
- `ai-for-founders`: the team's rules for using AI, which carry the literacy measures.
- `terms-of-service`: what the terms say about AI features and their limits.
- `brand-and-interface-copy`: placing the notices in the interface.
- `launch-compliance-check`: the go/no-go over the whole product once the AI notices are in place.
- `honest-marketing`: claims about what the AI can do.
- `mvp-scope`: deciding to leave a high-risk feature out of the first version.
- `ai-agent-liability`: who answers for what an AI agent does, and the clauses for it.
- `customer-support`: a support chatbot: notice, limits, way to a person.

## Sources

- Japonics Startup Cookbook: [The AI Act for a small company](https://japonics.io/startups/cookbook/ai-act-for-small-companies) and [Who owns an AI-made logo or code](https://japonics.io/startups/cookbook/who-owns-ai-output), with the same tools in the browser. Neither has been reviewed by a lawyer yet.
- Regulation (EU) 2024/1689 (AI Act), Art. 2 to 6, 25, 26, 50, 99, 111, 113 and Annex III.
- European Commission: AI Act Service Desk with the implementation timeline; list of market surveillance authorities.
- Amtsgericht München, 142 C 9786/25; US Copyright Office, Copyright and Artificial Intelligence, Part 2 (copyrightability); UK Copyright, Designs and Patents Act 1988, s. 9(3).
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
