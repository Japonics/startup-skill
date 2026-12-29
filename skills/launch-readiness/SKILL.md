---
name: launch-readiness
description: Checks a product before real users and real data go in, and writes a launch readiness report with findings by severity, the fix for each and a clear go, go with conditions or no-go. Built for products made with AI tools or by a small team. Inspects the codebase and live site when it has access (secrets in the repository and its history, access control on every endpoint, row-level security in Supabase and similar, dependencies and licences, rate limits, logs without personal data), then covers restored backups, company-owned accounts with MFA and a second admin, rollback, monitoring, an incident page, and an exit plan for the platform or AI model the product depends on. Use when a founder says "is my app safe to launch", "check my Lovable or Supabase app before customers", "did I leak an API key", "do we have backups", "what if our provider shuts down". Not for the legal side of a launch (use launch-compliance-check), accessibility (use accessibility-check) or choosing who builds (use mvp-scope).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: build
---

# Launch readiness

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

The founder leaves with a dated report that says whether the product may take real users, what must be fixed first and how, plus the pages a small company needs on a bad day: an accounts register, an incident page, a restore drill log and an exit plan for the service it depends on most. This is the technical side of a launch. The legal side (company data on the site, policies, consents, terms, claims, local rules) is `launch-compliance-check`: run both before real users arrive. This skill does not certify anything, does not replace a review by an experienced person where sign-in, permissions or payments are involved, and never tests a system the founder does not own.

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

1. Read `startup/brief.md`, `startup/decisions.md`, `startup/build/` and any earlier report in `startup/launch/`. The scope and the build route tell you what was meant to exist.
2. Find out what you can see for yourself. If there is a repository in the working folder, read it before asking about it. If there is a live or staging address, note it. If neither, the check becomes a guided interview and the report says so on its first line.
3. Ask only for what is missing, five questions at most, in one message:
   - What goes live, for whom and when? Which countries are the users in?
   - Which data will real people leave in it: contact details, payments, files, health, finances, children's data?
   - How was it built and where does it run: builder or framework, database, hosting, sign-in, payment provider, AI model?
   - Who has administrator access to the domain, email, repository, cloud, database and payment provider today?
   - Is there a test or staging copy where you may create two accounts and try things?

Three rules of conduct for the check itself, because a careless check causes the harm it looks for:

- **Never print, copy or paste a secret.** Refer to it by kind, file and line. If you see one in a chat or a file, tell the founder to replace it, without repeating it.
- **Only test what the founder owns**, and prefer staging. No scanning of third parties, no attempts on other customers' data in production, no load tests.
- **Read-only by default.** Change code or settings only when the founder asks you to fix a finding, one finding at a time.

## Workflow

### 1. Frame the launch

Write three lines: what launches, which data it holds, and the worst realistic thing that could happen to that data. This sets the bar. A waitlist page with email addresses needs an afternoon. A product with many companies' records side by side, payments, or health, financial or children's data needs an experienced reviewer before launch whatever this skill finds: say so now and put it in the report.

### 2. Scan the repository

Run the scanner on the code, with history (see Tools). It looks for keys and passwords in files and in git history, secrets given a browser-visible name, tables without row-level security, open Firebase rules, switched-off certificate checks, payment webhooks without a signature check and missing lockfiles. It never prints a secret.

Treat every secret it finds as leaked: the fix is to revoke or rotate the secret at its provider first. Removing the line leaves it in history and in every copy. Confirm each finding by opening the file. A scanner knows patterns, not your product, so a clean result means the common mistakes are absent and nothing more.

### 3. Review the risky places by reading

Load `references/code-review-guide.md`. Read the code for the areas that scanners miss, in this order, because the order follows where AI-built apps fail most:

1. access control on every route, server action, database table and file bucket;
2. sign-in, password recovery and sessions;
3. payments and anything that grants paid access;
4. input handling, file uploads and output rendering;
5. secrets, configuration and what reaches the browser;
6. dependencies and their licences;
7. errors, logs and what happens when something fails.

For each endpoint or table ask one question: who may call this, and where in the code is that enforced on the server? "The button is hidden" is not enforcement. Record what you checked, including what was fine, so the report shows coverage.

Done when every route and table in the product is on a list with "enforced at <file>" or a finding.

### 4. Test it from outside

- **Two-account test.** On staging, or with test users, create two accounts, add data as the first, then try to read and change it as the second and without signing in, including file addresses and the admin area, and by changing the identifier in the address by one. If the founder must do it, give them the steps from the reference and wait for the result. A failure is a blocker.
- **Site check.** With the founder's confirmation that the site is theirs, run the site check (see Tools) for https, headers, cookie flags and files that must never be public.

### 5. Accounts and access

Load `references/operations-checklist.md`. Run the accounts and security checklists with what the founder tells you and what you can see, then write `accounts.md`. An account is the company's when it has a company address, a company payment method and two administrators, each with their own sign-in and a second factor. Start with email and the domain: whoever holds the mailbox can reset everything else.

### 6. Backups, rollback and watching

Still in `references/operations-checklist.md`:

- Find out what the plan really backs up, for how long, and what it leaves out. Run the backup calculator with the founder's numbers.
- Ask whether a backup has ever been restored. If not, schedule the restore drill and give the steps. A backup that has never been restored is a hope.
- Write down how to go back one version and how to switch the product off.
- Check that someone learns about an error before a customer writes, that a cost alert exists, that sign-in and expensive endpoints have limits, and that logs carry identifiers, not personal data or secrets.

### 7. One page for a bad day

Fill in `assets/incident-page-template.md` with names, phone numbers and the authority for the founder's country from `references/incident-and-law.md`. Add the short status note customers will see. Nobody looks for a procedure during an incident, so it has to exist before.

### 8. Dependence and the way out

Load `references/platform-dependence.md`. List the services the product stops without. For the one whose loss would hurt most, answer the four questions and write the exit plan with the builder tool. If the product calls an AI model, add the model section: tests of your own, one place in the code where the model is named, retirement notices sent to an address someone reads.

### 9. What the law asks of a company this size

Load `references/incident-and-law.md`. State in the report, with article numbers: the duty to secure personal data (GDPR Art. 32), the 72-hour breach notification and the breach register (Art. 33), and whether NIS2 or the Cyber Resilience Act can apply to this product. For most early startups the last two do not apply, but downloadable software, connected devices and certain digital infrastructure services are in scope whatever the size. Open each article and its date of application in the current text (`references/official-sources.md`), and note page and day in the report. Do not guess: give the test and the question for a lawyer.

### 10. Score, decide, report

Run the readiness scorecard with answers you can support. "Probably" is a no. Then write the report from `assets/launch-readiness-report-template.md`:

- **Blocker**: fix before any real user. One person can reach another's data, a live secret is exposed, payments can be faked, no backup exists, the only administrator is one private account.
- **Fix within 30 days**: real weakness with limited reach or a compensating control.
- **Can wait**: hygiene.

Each finding carries: where, what a stranger could do, how to reproduce it, the fix, and how to check the fix. The decision is one of: no-go, go with conditions (named, dated), go. State what was not checked and why. Offer to fix findings one at a time, and re-run the relevant check after each fix. Append the decision to `startup/decisions.md`.

Then say what this report does not cover: it is the technical half. If `startup/legal/launch-check/` holds no go/no-go sheet, offer `launch-compliance-check` next. A technical "go" does not open the site by itself.

## Tools

Run from this skill's folder. Scripts are standard-library Python, read-only, with no network access except the site check, which contacts only the address given and the one it redirects to.

```bash
# Repository: secrets and risky patterns. Add --history to read git history, --licences for the licences of installed npm packages, including those they pull in.
python3 scripts/repo_scan.py /path/to/repo --history
python3 scripts/repo_scan.py /path/to/repo --json --fail-on high

# Live site you own: https, headers, cookie flags, exposed /.env and /.git. At most ten GET requests. Follows a redirect to www and tests there too.
python3 scripts/site_check.py https://app.example.com --own-site

# Cookbook tools
python3 scripts/cookbook_tool.py run ai-code-before-launch answers=y,n,y,y,p,n,n,n,p   # 9 answers: readiness scorecard
python3 scripts/cookbook_tool.py run security done=1,2,5                               # 13 items: one afternoon's list
python3 scripts/cookbook_tool.py run accounts done=1,2,3                               # 10 accounts the company should own
python3 scripts/cookbook_tool.py run backups interval=24 records=40 minutes=5 restore=6 standstill=40 work=25 notice=3 retention=7
python3 scripts/cookbook_tool.py run platform-dependency service="payment provider" stops="new purchases at once" \
  share="about 90% of revenue" data="customers and subscriptions, weekly export" other="second provider, account verified" \
  time="5 working days, tried once" bridge="invoice and bank transfer" trigger="price rise above 30%"
python3 scripts/cookbook_tool.py show security
```

Pass the founder's own numbers and say which inputs were defaults. If Python is not available, read `tools/<id>.json` and follow it by hand, and do the repository review by reading.

## Output

All files go to `startup/launch/`.

- `readiness-report.md` from `assets/launch-readiness-report-template.md`: the frame, the decision, findings by severity with fix and re-check, coverage (what was inspected and how), scorecard result, what the law asks, what was not checked.
- `accounts.md` from `assets/accounts-register-template.md`: every service, account address, administrators, payment, renewal, what stops without it. No passwords.
- `incident-page.md` from `assets/incident-page-template.md`: who runs it, first hour, whom to notify, the authority, where backups are, the status note.
- `restore-drill.md` from `assets/restore-drill-log-template.md`: the steps, the time it took, what was missing, the next date.
- `exit-plan-<service>.md`: the builder tool's output for the service that matters most.
- `review-request.md` from `assets/review-request-template.md`, when an outside reviewer is needed.
- An entry in `startup/decisions.md`.

## Quality bar

Each answer must be yes before you hand the report over.

- Does the first line say what was inspected directly (code, live site, dashboards) and what rests on the founder's word?
- Is every finding tied to a file, an address or a setting, with a way to reproduce it and a way to check the fix?
- Is no secret, password or personal record reproduced anywhere in the report or the chat?
- Was access control checked for every route, table and file bucket, or is the gap listed under "not checked"?
- Is the two-account test done, or scheduled with a named person and a date, and does the decision depend on it?
- Does the report say whether a backup has been restored, and when?
- Does every important account have a company address and two administrators, or a finding?
- Is there a rollback step and a way to switch the product off?
- Are the legal statements tied to an article, with any date of application read at the source today, with NIS2 and the Cyber Resilience Act answered as applies, does not apply or ask a lawyer?
- Is the decision one of no-go, go with conditions or go, with no softening?

## When to bring in a specialist

- **An experienced developer or security reviewer, before launch**, whenever the product has sign-in with private data, more than one customer's data side by side, payments with its own logic, or was built with an AI builder or no-code tool. Use `assets/review-request-template.md`. Bring the repository, the list of routes and tables from step 3 and this report. A different tool or person from the one that wrote the code: the same model is a poor judge of its own work.
- **A penetration tester** before selling to larger companies that ask for a test report, or when the product handles health, financial or children's data.
- **A data protection lawyer, at once**, if personal data may have leaked. The 72 hours of GDPR Art. 33 run from the moment the company becomes aware. Bring the incident page, the timeline, the kinds of data and the number of people. The cookbook articles on security and accounts have not been reviewed by a lawyer yet.
- **A lawyer for NIS2 or the Cyber Resilience Act** if the product is downloadable software, a connected device, or a cloud, data centre, managed or DNS service, or the company is medium-sized.
- **The payment provider's support** before changing anything in a live payment flow.

## Related skills

- `launch-compliance-check`: the legal side of the same launch, with its own go/no-go sheet. Both must say go.
- `mvp-scope`: what was meant to be built and who built it.
- `payments-europe`: the payment setup this skill checks from the security side.
- `privacy-policy` and `data-processing-agreement`: what the company tells people about their data and what it agrees with suppliers.
- `ip-and-open-source`: licences of the dependencies the scan lists, and who owns the code.
- `domain-and-email`: the domain and mail settings that account security starts from.
- `ai-act-check` and `regulated-product-check`: when the product uses AI on people or sits in a regulated field.
- `accessibility-check` and `legal-docs-audit`: the other checks before real users.
- `company-operating-system`: where the accounts register and the incident page live afterwards.
- `ai-for-founders`: working with AI coding tools without leaking keys or customer data.
- `incident-and-breach-response`: the day something goes wrong, and the plan before it.
- `app-store-launch`: requirements of the App Store and Google Play.
- `cyber-resilience-act`: security duties of products with software that are placed on the EU market.
- `data-act-and-switching`: your rights to leave a cloud vendor, and your customers' rights to leave you.
- `security-questionnaire`: the same facts as answers for a buyer.

## Sources

The frame is the OWASP Top 10:2025 and Level 1 of the OWASP Application Security Verification Standard 5.0, read with the vendors' own security documentation (Supabase, Firebase, Stripe, GitHub, Lovable) and the texts of the GDPR, the NIS2 Directive and the Cyber Resilience Act. All are listed with dates in `references/sources.md` and `sources.extra.json`.

Built on these Japonics Startup Cookbook articles, where the same tools run in the browser:

- [AI-written code before launch](https://japonics.io/startups/cookbook/ai-code-before-launch)
- [Security in one afternoon](https://japonics.io/startups/cookbook/security-in-one-afternoon) (not yet reviewed by a lawyer)
- [Backups you can restore](https://japonics.io/startups/cookbook/backups)
- [Accounts your company should own](https://japonics.io/startups/cookbook/accounts-your-company-should-own) (not yet reviewed by a lawyer)
- [Depending on a platform or an AI model](https://japonics.io/startups/cookbook/platform-dependency)
