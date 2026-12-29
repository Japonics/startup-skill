---
name: mvp-scope
description: Cuts a product idea down to the smallest version that tests its riskiest assumption, and decides who should build it. Produces a one-page MVP scope (one user, one job, one path, what is done by hand, an explicit "not in this version" list, a time box and a success number), a build-route decision with reasons (by hand, no-code, AI app builder, technical co-founder, freelancer or software house, with costs, risks and who owns the code and the accounts), and when relevant a request for proposals plus a scored comparison of offers. Use when a founder says "what should my MVP include", "help me scope the first version", "should I use Lovable or hire developers", "how do I choose a software house", "write a brief for an agency", "compare these quotes" or "do I need a technical co-founder". Not for testing whether the problem exists (use idea-validation), security before launch (use launch-readiness) or the assignment contract itself (use ip-and-open-source).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: build
---

# MVP scope and build route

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

The founder leaves with a one-page scope they can hand to whoever builds, a written decision on who that is and why, and, if the work goes outside, a request for proposals ready to send. This skill refuses two things: to plan a build when nobody has confirmed the problem, and to estimate a version that has no list of what is left out.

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

1. Read `startup/brief.md`, `startup/decisions.md` and anything under `startup/validation/`, `startup/interviews/` and `startup/build/` if they exist. Interview notes tell you what the first version must prove better than the founder's feature list does.
2. If there is a prototype, a repository or a quote from a supplier in the working folder, open it before you ask about it.
3. Ask only for what is missing, five questions at most, in one message:
   - Who exactly is the first user, and what do they do about the problem today? Name a real person if there is one.
   - What evidence is there so far: how many conversations with people the founder did not know, has anyone paid or signed anything, has the result been delivered by hand even once?
   - Which country is the company in, and where are the first users? Does the product touch health, money, children or other sensitive data?
   - How much money and how many weeks can go into the first version, and how much must be left afterwards?
   - Who is on the team, who can write code, and how many hours a week does each person really have?

Why these five: the first two decide whether to build at all, the third decides which routes are closed, the last two decide what fits.

## Workflow

### 1. Check that it is time to build

Building is the most expensive way to learn whether a problem exists. Run the decision tree first and read its answer with the evidence in the workspace:

```bash
python3 scripts/cookbook_tool.py run mvp answers=1,2,2,2
```

Count a "yes" on the first question only when five people the founder did not know before described the problem themselves. Friends, survey clicks and "sounds interesting" do not count. If the answer is "Do not build yet", say so first. Then offer what this skill can still do today: scope a service delivered by hand for three to five people (step 5), and hand over to `customer-interviews` or `idea-validation` for the missing evidence. Do not write a product scope to be polite.

Done when you can write one sentence: "We build because <evidence>" or "We do not build yet because <missing evidence>".

### 2. Write the question this version answers

Load `references/scoping-method.md`. List the assumptions the business needs to be true, pick the one that would kill it soonest if false, and turn it into a question with a customer, a behaviour, a threshold and a date. "Will three of five practice owners pay €50 a month by 31 March" is a question. "Will people like it" is not, because the answer is always polite.

Say what the thing is: a demo (shows an idea), a test (teaches something) or a product (works when the founder is not watching). The scope, the route and the cost differ by an order of magnitude between the three, and founders often ask for a product when they need a test.

Done when the question fits on one line and the founder agrees that a "no" would change their plan.

### 3. One user, one job, one path

Describe one person arriving with one problem and leaving with one result, in seven steps at most. Use a name and a setting from the interview notes. Everything that is not on this path is a candidate for the "not in this version" list. If the founder cannot choose between two users, pick the one in more pain who can be reached this month, and write the other one down for later.

Done when a stranger could act out the path from the description.

### 4. Cut

Go through each step of the path and each feature the founder mentioned, and put it in one of four columns using the tests in `references/scoping-method.md`:

- **Build**: the path does not work without it and it cannot be done by hand for the first ten users.
- **Do by hand**: invoices, account setup, onboarding, reports, matching, reminders. With five customers these need a person, not code.
- **Use something that exists**: a payment link, a form, a calendar tool, a spreadsheet, the provider's hosted checkout.
- **Not in this version**: everything else, written down by name.

The fourth column protects the budget better than the first. Be specific in it: "no sign-in with Google, no mobile app, no admin panel, no second language" stops an argument in week three. Anything done by hand must be honest: the customer gets the result they were promised, and a person doing the work behind a screen never pretends that a machine made a decision about them.

Done when the Build column has no more than a handful of items and each one carries the reason it survived.

### 5. Time box, success number and what happens next

Set the time box before the estimate, as Y Combinator's Michael Seibel suggests: decide the weeks first, then keep only what fits. If the scope does not fit, cut the scope. Write down:

- the box in weeks and the date it ends;
- the success number and date from step 2;
- what the founder does if the number is reached, and what they do if it is not. Decide both now, while it is still easy to be honest;
- the money and time kept back for at least two rounds of changes after the first users arrive. If the first version would take the whole budget, the scope is too big or the route is wrong.

For a manual service, the "build" is a spreadsheet, a phone and a price. Scope it the same way: who, what result, how often, for how much, for how many weeks.

### 6. Choose who builds

Load `references/build-routes.md`. Compare the routes that remain open for this founder, not all six. For each open route write: what it costs in money and in the founder's own hours, how soon a user can touch something, who owns the code and the accounts, whether the result can be exported, and what happens at 1,000 users. Close a route in one line when a rule in the reference closes it (sensitive data with no experienced person, technology as the only advantage, the whole budget in the first version).

Japonics, the publisher of this skill, is a software house. When that route is on the table, say so in the decision, apply the "when not to order" rules before anything else, and compare it with the same criteria as the others.

Done when one route is recommended, one fallback is named, and the reasons would still make sense to someone who prefers a different route.

### 7. Prepare the handover for the chosen route

- **By hand**: write the service description, the price, the weekly routine and the list of what to record for each customer. Nothing else is needed.
- **No-code or AI builder**: load `references/ai-builder-playbook.md`. Generate the first prompt from the path with the builder tool (see Tools), set the rules of work, and put the security review into the plan with a trigger: the first real person leaving real data.
- **Technical co-founder**: write what the person must be able to build in the first three months and hand over to `cofounder-search` and `founders-agreement`. Do not let a search for a co-founder stop the manual service from starting.
- **Freelancer or software house**: load `references/software-house-selection.md` and `references/ownership-and-contracts.md`. Fill in `assets/request-for-proposals-template.md`. Before you write what the contract must transfer, open the articles in the country row of that reference, or the search page in `references/official-sources.md`, and note page and day. When offers arrive, score each one with the scorecard and write the comparison.

### 8. Write the files and log the decision

Write the outputs listed below. Append the route decision to `startup/decisions.md` with the evidence, the assumptions and a review date (the end of the time box). Tell the founder in three lines what was decided, what was cut and what they do tomorrow.

## Tools

Run from this skill's folder. If Python is not available, open the JSON file under `tools/` and follow it by hand.

```bash
# Decision tree: which route. One number per answered question; run with fewer to see the next question.
python3 scripts/cookbook_tool.py show mvp
python3 scripts/cookbook_tool.py run mvp answers=1,2,2,2

# First prompt for an AI builder, built from the one path in the scope.
python3 scripts/cookbook_tool.py run app-from-an-ai-builder \
  person="a receptionist at a small practice" \
  problem="she phones patients every day to confirm visits" \
  path="1. Sees tomorrow's visits. 2. Ticks the confirmed ones. 3. Gets a list of people to call." \
  data="first name, visit time, status" out="sign-in, payments, a calendar" \
  done="after ticking two visits the call list is two people shorter"

# Scorecard for one supplier's offer: ten answers, y yes, p partly, n no. Run once per offer.
python3 scripts/cookbook_tool.py show choosing-a-software-house
python3 scripts/cookbook_tool.py run choosing-a-software-house answers=y,y,p,n,y,y,n,p,n,y
```

Answer the scorecard from what is written in the offer and the draft contract. "They promised on the phone" is a no. Say which answers the founder gave and which you inferred from the documents.

## Output

All files go to `startup/build/`.

- `mvp-scope.md` from `assets/mvp-scope-template.md`: the question, the user, the path, the four columns, the time box, the success number, both follow-up decisions, open assumptions. One page.
- `build-route.md` from `assets/build-route-decision-template.md`: routes compared on the same criteria, the recommendation, the fallback, ownership and exit answers, the disclosure where a software house is considered, the trigger for a security review.
- `request-for-proposals.md` from `assets/request-for-proposals-template.md`, only when a freelancer or a software house is the route. One page plus the seven written questions.
- `offers-comparison.md`, only when offers exist: one scorecard result per supplier, what each offer leaves out, the proposed first paid stage.
- An entry in `startup/decisions.md`.

## Quality bar

Check your own result before handing it over. Each answer must be yes.

- Does the scope name one user, one job and one path of seven steps or fewer?
- Does the question have a customer, a behaviour, a threshold and a date?
- Is there a "not in this version" list with at least five named items?
- Is every "do by hand" item something the founder can really do next week?
- Is the time box in weeks, with an end date, and was the scope cut to fit it?
- Are both follow-up decisions written, for a good result and for a bad one?
- Does the route decision say who owns the code, the repository, the cloud and the domain, and how the work could be moved?
- If the evidence was missing, did the answer start with "do not build yet"?
- Where a software house is discussed, is Japonics' interest stated and are the "when not to order" rules applied?
- If outsiders write code, was the ownership rule of the country opened today and its page and day noted, or marked "unchecked"?
- Does every price name the page and the day it was read, and is everything unconfirmed marked as assumed or unknown?

## When to bring in a specialist

- **A lawyer, before signing with any freelancer or software house.** The transfer of rights to code depends on the governing law and on the form of the signature, and the cookbook articles behind this skill have not been reviewed by a lawyer yet. Bring the draft contract, the request for proposals and the list of everyone who has written code so far.
- **An experienced developer or security reviewer, before the first real user**, whenever the product was built with a no-code tool or an AI builder, and from day one if it touches health, money or children's data. Bring the repository and the path. Then use `launch-readiness`.
- **A specialist in the regulated field** (medical devices, payments, insurance, legal services) before the scope is fixed. A regulated product may need a longer first version or a different first step. Use `regulated-product-check` to find out.
- **A tax adviser or accountant** when a supplier is in another country and the invoice crosses a border, or when a co-founder is to be paid in shares.

## Related skills

- `idea-validation` and `customer-interviews`: the evidence this skill asks for in step 1.
- `cofounder-search` and `founders-agreement`: when the route is a technical co-founder.
- `ip-and-open-source`: the transfer of rights to code, country by country, and open-source licences.
- `data-processing-agreement`: when a supplier will have access to customers' personal data.
- `launch-readiness`: the check before real users and real data.
- `consent-and-forms`: the first form that collects real people's data.
- `launch-compliance-check`: the legal and content side before the first version goes public.
- `payments-europe` and `pricing`: when the first version takes money.
- `runway-and-unit-economics`: what the technology will cost each month after the build.
- `regulated-product-check` and `ai-act-check`: when the product is in a regulated field or uses AI on people.
- `app-store-launch`: whether an app is needed at all, and what the stores will ask for.
- `b2b-contracts`: statement of work when someone else builds or when you build for a customer.

## Sources

Method: Michael Seibel's two Y Combinator talks on planning and building an MVP, Paul Graham's "Do Things that Don't Scale" and YC's essential startup advice, each summarised in our own words and translated to European conditions in `references/scoping-method.md`. Facts: the vendors' own pricing and documentation pages and the legal texts listed in `references/sources.md` and `sources.extra.json`.

Built on these Japonics Startup Cookbook articles, where the same tools run in the browser:

- [How to build your MVP and who should do it](https://japonics.io/startups/cookbook/how-to-build-your-mvp)
- [An app from an AI builder](https://japonics.io/startups/cookbook/app-from-an-ai-builder)
- [How to choose a software house](https://japonics.io/startups/cookbook/choosing-a-software-house) (not yet reviewed by a lawyer)

The full list of sources with dates is in `references/sources.md`.
