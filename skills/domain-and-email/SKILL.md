---
name: domain-and-email
description: Chooses and registers a startup's domain, sets up email on it and gets SPF, DKIM and DMARC from nothing to enforcement, with a script that checks the live DNS records and prints the exact record to add. Use when a founder asks "which domain should I buy", ".com or .eu or .de", "is this name free", "who should own our domain", "set up company email", "Google Workspace or Microsoft 365", "our emails land in spam", "set up SPF DKIM DMARC", "check my DNS", "what do Gmail and Outlook require from senders", or wants to move a domain away from an agency or a founder's private account. Covers name checks against trade marks and company registers, who may register .eu and national endings, registrar choice, registrant and access, mailboxes versus aliases, and the bulk-sender rules of Google, Yahoo and Microsoft. Not for registering a trade mark (use `ip-and-open-source`), not for writing or sending the newsletter itself (use `waitlist` or `marketing-channel`), not for where the website is hosted (use `landing-page`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Domain and email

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

The founder ends with a domain the company owns, mailboxes that work, and three DNS records that get their email delivered and stop others sending in their name, plus a dated plan for tightening DMARC. This skill does not buy anything, log in anywhere or change DNS by itself unless the founder gives it access and says so, and it does not promise the inbox: records prove who sent a message, they do not make people want it.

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

Read `startup/brief.md`, `startup/decisions.md` and `startup/domain-and-email/` if they exist. A name, a country and a team size found there are not asked for again.

Work out which of three situations this is, because they start at different steps:

- **Nothing yet.** No domain. Start at step 1.
- **Domain exists, email does not work well.** Start at step 2 (who owns it), then step 5.
- **"Our email goes to spam" or "check my DNS".** Run the checker first (step 6), then go back to whatever it shows is missing.

Ask only what is missing, five questions at most:

1. Which country is the company in (or will be), and where are the customers: one country or several?
2. What is the name, and is there a company already or only people?
3. If a domain exists: where was it bought, and whose name and email are on the registrar account?
4. How many people need a mailbox, and what does the team already use for documents (Google, Microsoft, neither)?
5. What sends email in the company's name besides people: website form, newsletter tool, invoicing, the product itself?

You never ask for passwords, the transfer code or DKIM private keys. If the founder pastes one, tell them to rotate it.

## Workflow

### 1. Check the name before the domain

A free domain gives no right to the name. Load `references/choosing-a-domain.md`, section "Is the name free". Search the public trade mark database and the company register of the country, and write down what you searched, where and on which date. You cannot give a legal opinion on similarity: report identical and close hits in the same line of business and say plainly when the result needs an attorney.

Then run the phone test from the cookbook: the founder says the name once to someone on a call and asks them to type it. If it has to be spelt, keep looking.

Done when: the plan lists the searches with dates and one of three verdicts: clear so far, needs an attorney, pick another name.

### 2. Decide the ending and who owns it

Use the decision table in `references/choosing-a-domain.md`. Check that this company may register the ending at all (country table in the same file): a UK company with no EU link cannot hold .eu, a company outside the EEA and Switzerland cannot hold .fr. Then open the registry's page linked in that table, read the rule as it applies today, and note page and day in the plan.

Two rules decide most later trouble, so state them as decisions, not tips:

- **The registrant is the company.** The registrant holds the rights. A founder's or an agency's name there means the company does not own its address. If there is no company yet, the founder registers in their own name and the plan records that it passes to the company, with a date.
- **Two people can get in.** The registrar account uses a shared role address, two-step verification is on, renewal is automatic, and the expiry date is in two calendars.

If the domain already exists, look up who the registrant is before anything else. If it is an agency, a freelancer or a former co-founder, that is the first thing to fix, and the reference says how to ask for it.

Done when: ending, registrar, registrant and the two people with access are written in the plan and in `startup/decisions.md`.

### 3. Work out the cost over five years

The first year is a promotion. Compare renewal prices, with the founder's own numbers from the registrar's page:

```bash
python3 scripts/cookbook_tool.py run domain first=<€> renewal=<€> domains=2 years=5
```

Always pass `first` and `renewal`: the tool's defaults for them are invented examples and must not reach the founder. If you cannot read a price, leave the sum out and say what to look up. Two domains are enough for almost everyone: the main one and one that only redirects.

Done when: the plan shows the five-year total and the renewal price of each domain.

### 4. Choose the mail service and the mailboxes

Load `references/mailboxes.md`. Pay for people's mailboxes; make contact@, invoices@ and accounts@ aliases. Run the calculator with the service's current price:

```bash
python3 scripts/cookbook_tool.py run email-on-your-domain people=3 roles=3 price=<€ per person a month>
```

Read the price on the service's own page first and pass it: the default is historical. Then write the address plan: who gets a mailbox, which addresses are aliases, who the two administrators are.

Done when: service, plan, monthly and yearly cost, the address list and both administrators are in the plan.

### 5. Set up the records in order

Load `references/spf-dkim-dmarc.md`. First list every service that sends as the domain (question 5): each needs its entry in SPF and its own DKIM key, and a missing one is the usual reason an invoice lands in spam six months later.

Build the three records with the founder's values:

```bash
python3 scripts/cookbook_tool.py run spf-dkim-dmarc domain="yourcompany.eu" \
  senders="include:_spf.google.com" selector="google" \
  key="v=DKIM1; k=rsa; p=..." reports="dmarc@yourcompany.eu"
```

The order matters and the reference explains why: one SPF record, then DKIM and switching signing on, then 48 hours of waiting, then DMARC at `p=none` with a report address. Compare every value with the mail service's own setup page before the founder saves it.

Done when: the plan holds the three records exactly as they should appear in DNS, with name, type and value.

### 6. Check what is really published

```bash
python3 scripts/dns_check.py yourcompany.eu -s google
```

Read the output with the founder, finding by finding. Each `[FAIL]` and `[WARN]` comes with the record to add. Then do the one thing the script cannot: the founder sends a message to a Gmail address, opens "Show original" and confirms SPF, DKIM and DMARC each say PASS, and does the same to an Outlook.com address and to a mailbox common in the customers' country. Save the output in the workspace with the date.

Done when: the script reports no `[FAIL]`, the test messages pass, and both are recorded.

### 7. Plan the way to enforcement

`p=none` only watches. Write the dates into the plan and the founder's calendar: reports reviewed weekly, `p=quarantine` when a month shows only known senders, `p=reject` after a further clean month. Wait longer when the company sends rarely, because a month with forty messages proves little. Do not use the `pct` tag to go gradually: the DMARC specification (RFC 9989) removed it. Load "From watching to enforcement" in `references/spf-dkim-dmarc.md`.

If the company will send a newsletter or product email in volume, load `references/bulk-sender-rules.md` now and put the newsletter on a subdomain from the start.

Done when: the plan has three dated steps and names who reads the reports.

### 8. Hand over

Write the files in Output, append the decisions to `startup/decisions.md`, and tell the founder the three things only they can do: confirm the registrant at the registrar, switch DKIM signing on in the mail panel, and send the test messages.

## Tools

Run every command from this skill's folder.

```bash
# Cookbook tools (ids: domain, email-on-your-domain, spf-dkim-dmarc)
python3 scripts/cookbook_tool.py show domain
python3 scripts/cookbook_tool.py run domain first=<€> renewal=<€> domains=<n> years=<n>
python3 scripts/cookbook_tool.py run email-on-your-domain people=<n> roles=<n> price=<€ per person a month>
python3 scripts/cookbook_tool.py run spf-dkim-dmarc domain="..." senders="..." selector="..." key="..." reports="..."

# Live DNS check (this skill's own script, standard library only)
python3 scripts/dns_check.py <domain> [-s <dkim selector>]... [--mta-sts] [--bimi] [--json]
python3 scripts/dns_check.py --help
```

`dns_check.py` is read-only. It uses `dig` when installed and otherwise asks a public resolver over HTTPS (Cloudflare by default, `--doh google` for Google). Only the names being looked up leave the machine; with `--mta-sts` it also fetches the policy file from the domain. Tell the founder this before the first run if their domain is not public yet. Exit status 1 means at least one failure. It cannot list DKIM selectors: a selector it does not find proves nothing, so get the real one from the `s=` tag of a sent message.

If Python is not available, read `tools/<id>.json` and follow the tool by hand, and check records with `dig TXT _dmarc.<domain>` or the free test at internet.nl.

## Output

Write to `startup/domain-and-email/`:

- `plan.md`, from `assets/plan-template.md`: name checks with dates; the domain decision (ending, registrar, registrant, access, renewal date, five-year cost); the mail service and address plan; the list of senders; the three DNS records as they must appear; test results; the dated DMARC steps; open points.
- `dns-check-YYYY-MM-DD.txt`: the checker's output. A new file each run, so the founder can see progress.

Append to `startup/decisions.md`: the domain and why, the registrant, the mail service, each change of DMARC policy with its date. Update `startup/brief.md` with the domain and the contact address.

## Quality bar

- For the chosen ending, was the registry's own page opened for who may register and what happens after expiry, with page and day in the plan, or is it marked "unchecked"?
- Is the registrant named, and is it the company or a dated promise to transfer to it?
- Do two named people have access to the registrar and to the mail administration?
- Does every price carry the page and the day it was read, was none taken from a tool's default, and are renewal prices shown, not first-year prices?
- Was the name searched in a trade mark database and a company register, with dates, and is the verdict one of the three?
- Is there exactly one SPF record, and does it list every sender from question 5?
- Is each record given with name, type and value, ready to paste?
- Did the checker run on the real domain with the real selector, and is its output saved?
- Is the DMARC policy that is live today stated, with dated next steps and no `pct`?
- Does the plan say what the records do not do (they do not guarantee the inbox)?
- Are no passwords, transfer codes or private keys in any file?

## When to bring in a specialist

- **Trade mark attorney.** An identical or similar earlier mark or company name in the same line of business; a name the founder plans to use in several countries; a letter from someone claiming the name. Bring: the searches from step 1, the list of countries, what the product does.
- **Lawyer.** The domain is registered to an agency, a former co-founder or an employee who will not transfer it; someone else registered the company's name as a domain (the .eu and national registries have dispute procedures). Bring: the contract or emails with that person, invoices for the domain, proof of who paid.
- **Accountant.** How to book and handle VAT on domain and mail services bought from another country. Bring: the invoices.
- **Deliverability or mail specialist.** DMARC reports show failures the founder cannot explain after a month; the company is about to send more than a few thousand messages a day; mail is being rejected with a 5.7.x error after the records pass. Bring: the checker's output, a week of reports, one bounced message with full headers.

## Related skills

- `landing-page`: the site that will live on this domain.
- `consent-and-forms`: who may be emailed at all, and how to prove it.
- `waitlist`: sends confirmation emails, so it needs steps 5 to 7 done first.
- `ip-and-open-source`: registering the trade mark once the name is settled.
- `company-operating-system`: the wider list of accounts the company must own.
- `privacy-policy` and `data-processing-agreement`: the mail service processes personal data for the company.
- `launch-readiness`: checks these records again before launch.

## Sources

Built on three Startup Cookbook articles, where the founder can read the human version and use the same tools in a browser:

- [Domain: which one to buy and in whose name](https://japonics.io/startups/cookbook/domain)
- [Email on your own domain](https://japonics.io/startups/cookbook/email-on-your-domain)
- [SPF, DKIM and DMARC without jargon](https://japonics.io/startups/cookbook/spf-dkim-dmarc)

Primary sources opened for this skill are in `references/sources.md`: the registries' own rules (EURid, Afnic, DENIC, NASK, SIDN, the Estonian Internet Foundation, ICANN), RFC 7208, RFC 9989 and RFC 8461, and the sender requirements of Google, Yahoo and Microsoft. Japonics builds software for startups and has no commercial tie to any registrar or mail service named here.
