---
name: ai-for-founders
description: Sets up AI in a small company and writes it down, producing a delegation map (which tasks go to AI, which stay with a person), a tool list with real monthly cost and the data settings to switch on, a one-page AI use policy for the team, and a card for checking an AI answer before acting on it. Use when a founder asks "which AI tools do we need", "is ChatGPT Plus or Claude Pro enough for the company", "can I paste customer emails into AI", "does it train on our data", "do we need a data processing agreement for AI", "write an AI policy for my team", "what should I let AI do", "can I trust this AI answer", or "what is the AI literacy duty". Not for writing or testing a skill for one task, use `skill-authoring`. Not for AI inside the product, chatbots shown to customers or high-risk uses under the AI Act, use `ai-act-check`. Not for the privacy policy text or processor contracts, use `privacy-policy` and `data-processing-agreement`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: founder
---

# AI for founders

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

The founder walks away with four short documents: what the company hands to AI and what it keeps, which tools it pays for and how they are set, the rules the team follows, and a method for checking an answer. This skill does not recommend a supplier for a fee or a favour, does not let AI make decisions the founder signs for, and does not tell anyone that pasting customer data into a personal account is fine because the plan is paid.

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

Read `startup/brief.md` and `startup/decisions.md`, and, if they exist, `startup/legal/` (privacy policy, processor list), `startup/operations/` (handbook, knowledge base) and `startup/skills/register.md`. Do not ask for what is already there.

Ask only what is missing, five questions at most:

1. Which country is the company in, and where are its customers?
2. How many people will use AI at work, and are any of them employees or contractors?
3. Which AI tools are in use today, on whose account (personal or company), and who pays? The card statement is the quickest source.
4. What kinds of data would go into them: none about people, customers' contact details, messages from customers, contracts, health or children's data, staff data?
5. Which three to ten tasks take the most time each week?

Two things to settle at once, because everything after depends on them:

- **You are one of the tools.** If this conversation runs on a personal account, the founder should not paste customer data here either. Say so before asking for examples, and work with made-up or changed details.
- **Prices and data terms are read, not remembered.** The references hold none. Open each supplier's own price and privacy pages before you quote anything, and tell the founder which page you read and when. If you cannot open one, give the link and no figure.

## Workflow

1. **List what is in use.** Copy `assets/tool-list.md` to `startup/ai/tool-list.md` and fill one row per tool, including browser extensions, meeting note takers and AI features inside other software, because each is a separate supplier. Mark each account personal or company. Done when every paid line on the card statement that involves AI has a row, and unknowns are written as unknown.

2. **Map the tasks.** Load `references/delegation.md`. For each task the founder named, run the decision tool `what-to-delegate-to-ai` with the founder's answers and record the result in `startup/ai/delegation-map.md` (from `assets/delegation-map.md`): hand over and write down the method, ask for a draft and finish it yourself, learn to judge the result first, or a person decides. Add the keep list: customer conversations, prices, hiring and firing, the final wording of contracts and statements, replies to upset people, promises to customers, anything with legal effect. For each handed-over task write who checks the result and how long checking takes, because time saved is counted after checking. Done when every task has one of the four results, a named checker, and the first task to try this week is chosen.

3. **Set the data rules.** Load `references/data-rules.md`. Open the articles you will rely on (GDPR Art. 28 and 33, AI Act Art. 4 and 50, the national rules in the country notes) through `references/official-sources.md`, and note page and day. For each kind of data the founder named and each tool on the list, run the decision tool `customer-data-in-ai`. Then open the supplier's own privacy and data-use pages for every tool that will see personal or confidential data, and record in the tool list, with today's date: whether inputs train models on that plan, the name and place of the setting, how long data is kept, whether a data processing agreement applies and how it is accepted, where data is processed, and the list of subprocessors. The reference lists what to look for and where. Done when each tool is marked: no personal data, personal data allowed with these settings, or stop using for work.

4. **Choose the set and count the cost.** Load `references/toolset-and-costs.md`. Pick the smallest set that covers the handed-over tasks: usually one assistant. If customer data is involved, a business plan with a data processing agreement, one account per person, on company email. Run the calculator `ai-starter-toolset` with the founder's own hours and say which inputs were defaults. If the product itself will call a model, estimate the API bill with the formula in the reference and set a spending limit. Done when the tool list shows a monthly total in the plan's currency, with tax noted as excluded or included, and a cancel list for tools nobody can name a task for.

5. **Write the AI use policy.** Load `references/ai-policy-guide.md` and fill `assets/ai-use-policy.md` to `startup/ai/ai-use-policy.md`: one page, in the team's language. It names the approved tools, what never goes in, when customer data may go in, recording and transcription, who checks before anything reaches a customer, what AI may never do alone, how to report a mistake, and how new people are introduced. Include the AI literacy paragraph from the reference: the EU AI Act (Art. 4) requires companies that use AI systems to take measures to support the AI literacy of their staff. Done when a new team member could follow it without asking, and the founder has named the person who answers questions.

6. **Make the checking method theirs.** Load `references/checking-answers.md`. Fill `assets/answer-check-card.md` to `startup/ai/answer-check-card.md` with the company's own examples for each level of risk. Then run the method once, live, on a real answer the founder is about to rely on: use the checklist tool `checking-ai-answers`, open every source, recalculate one number outside the chat. If you produced the answer being checked, say that your own review of it proves little and that the opened source is what counts. Done when one real answer has been checked and the result recorded with a name and a date.

7. **Hand over.** Summarise in ten lines: what goes to AI, what stays, the tools and the monthly cost, the three settings to switch on today, what needs a lawyer, and the review date (three months, or at the next change of plan or model). Append decisions to `startup/decisions.md`. Tell the founder which other documents now need a change: the privacy policy if a supplier processes customer data, the processor list, the onboarding checklist. Offer `skill-authoring` for the first handed-over task that returns weekly.

If the founder asked one narrow question ("can I paste this", "is this answer right"), run only the step it belongs to and answer it. Offer the rest in one sentence.

## Tools

Run from this skill's own folder. Ids: `what-to-delegate-to-ai`, `ai-starter-toolset`, `customer-data-in-ai`, `checking-ai-answers`.

```bash
python3 scripts/cookbook_tool.py show what-to-delegate-to-ai
python3 scripts/cookbook_tool.py run what-to-delegate-to-ai answers=2,1,1          # cost of a mistake, can you check it, how often
python3 scripts/cookbook_tool.py run customer-data-in-ai answers=1,2,2,1            # stop early to see the next question
python3 scripts/cookbook_tool.py run ai-starter-toolset people=3 plan=25 other=0 saved=3 checking=1 rate=40
python3 scripts/cookbook_tool.py run checking-ai-answers done=1,2,3,5,8
```

The decision tools take one answer number per question and show the next question if you pass fewer. Pass the founder's own answers and numbers, never your guess at them. Always pass `plan` with a price read today: the default is historical. The calculator's `plan` and `other` are monthly amounts in the currency the founder pays in; say so next to the result. If Python is not available, read `tools/<id>.json` and follow it by hand.

## Output

All in `startup/ai/`:

- `delegation-map.md`: task, how often, cost of a mistake, tool result, who checks, minutes to check, the keep list, the task for this week.
- `tool-list.md`: tool, plan, account type, who has access, price a month, data allowed, training setting and where it is, retention, data processing agreement, processing location, date checked, source page, next check. Monthly total and a cancel list.
- `ai-use-policy.md`: the one-page rules, with a version, a date, an owner and a line for each person who has read it.
- `answer-check-card.md`: the four levels with the company's examples, the six steps, the checking prompt, when to stop and ask a person, and the log of checked answers.

No customer names, messages or staff details in any of them. Examples use changed details.

## Quality bar

- Does every task on the map have one result from the tool and a named person who checks?
- Is anything the founder signs for, promises to a customer or files with an authority on the keep list?
- Does every data claim about a supplier carry the date and the page it came from, opened today or marked "not checked, ask the supplier"?
- Is the difference between a paid personal plan and a business plan stated where it matters?
- Does the tool list say in which currency and whether tax is included?
- Is the policy one page, and does it name tools, a contact person and a no-blame way to report a mistake?
- Was every article the policy relies on opened today, with page and day noted, or marked as unchecked?
- Is the AI literacy paragraph there, with the article, and no claim that a certificate is required?
- Was one real answer checked by opening its sources, with a name and date recorded?
- Did you say plainly so if the subscription does not pay for itself or a tool should be cancelled?
- Is every figure from a study given with its limits, and every talk given as someone's opinion?

## When to bring in a specialist

The articles behind the data rules have not yet been reviewed by a lawyer. Say this when the founder relies on them for a decision.

- **A lawyer or data protection adviser**, before health data, children's data or other special categories go into any AI tool; before AI is used in hiring, performance review, pay, credit or access to a service; when a business customer sends a questionnaire about subprocessors or asks for AI clauses in a contract; when data would be processed outside the European Economic Area and the supplier's transfer basis is unclear; when the company has employee representatives or a works council and wants to introduce AI tools at work. Bring `tool-list.md`, the suppliers' data processing agreements, a description of the data, and the draft policy.
- **`ai-act-check` first, then a lawyer**, when AI talks to customers, generates content published as the company's, or is part of the product.
- **An accountant or tax adviser**, before any AI-prepared figure goes into a tax return, an invoice run or a grant report. Bring the source data and the calculation.
- **Someone who reads code**, before AI-written code that handles logins, payments or personal data goes live. See `launch-readiness`.
- **A doctor or psychologist**, never AI, for decisions about the founder's own health. See `founder-wellbeing`.

## Related skills

- `skill-authoring`: turn a handed-over weekly task into a tested skill.
- `ai-act-check`: AI in the product, chatbots, labelling of generated content, high-risk uses, and the full treatment of AI literacy.
- `privacy-policy` and `data-processing-agreement`: name AI suppliers as recipients and processors.
- `data-map-and-vendors`: every company that receives data, AI suppliers among them.
- `company-operating-system`: where the policy and the knowledge base live.
- `launch-readiness`: AI-written code before launch, and depending on one supplier.
- `customer-interviews`: why AI does not stand in for customers, and how to hold the conversations.
- `runway-and-unit-economics`: API cost as part of the cost of serving a customer.
- `ai-agent-liability`: when the agent works for your customers, not for you.
- `incident-and-breach-response`: when data went into the wrong tool.

## Sources

Built on four articles of the Japonics Startup Cookbook, where the same tools run in the browser:

- [What to delegate to AI and what to keep](https://japonics.io/startups/cookbook/what-to-delegate-to-ai)
- [A starter set of AI tools](https://japonics.io/startups/cookbook/ai-starter-toolset)
- [Customer data in AI tools](https://japonics.io/startups/cookbook/customer-data-in-ai)
- [How to check an AI answer](https://japonics.io/startups/cookbook/checking-ai-answers)

The points to compare in data terms and prices come from reading suppliers' own documentation; the figures were left out because they change. Law: GDPR (Art. 28, 33), Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, the EDPB guide for small business and the CNIL's questions and answers on generative AI. Method: Y Combinator Startup School talks, credited as opinions, and one essay by Paul Graham. The full list is in `references/sources.md`.

Japonics builds software for startups and uses AI tools itself, so it has an interest in founders adopting them. No supplier paid to be mentioned, and the first recommendation is usually one tool, used daily.
