# Audit method: collect, observe, compare

An audit of legal documents compares three things: what the law requires, what the documents say, and what the product does. Most audits check only the first two. The third is where a small company is usually wrong, because the documents were written once and the product changed every week. Not reviewed by a lawyer.

## 1. Scope and permission

- Audit only sites the founder owns or has been asked to audit. The scanner makes plain GET requests like a browser would, but a competitor's site is not the founder's business here.
- Fix the scope in one line: which domains, which documents, which countries, which audiences (businesses, consumers, end users of customers).
- Fix the date. Everything observed is "as seen on [date]". Sites change.

## 2. Collect the set

| What | How |
|---|---|
| every public legal document | footer links, signup and checkout links, app settings, the sitemap, `/legal`, `/privacy`, `/terms`, `/regulamin`, `/impressum`, `/agb`, `/mentions-legales`. Save each as text with its URL, date line and version |
| language versions | each language is its own document: they drift apart |
| documents not on the site | the processing agreement sent to customers, the sub-processor list, the cookie banner texts, consent checkbox labels, emails with legal content (order confirmation, renewal reminder) |
| the product facts | codebase if available: forms, signup, billing, deletion jobs, env variable names, SDKs, email and SMS providers, cron jobs for retention. Never print secret values |
| the commercial pages | pricing, FAQ, sales claims about security, uptime, data location, "GDPR compliant" badges |
| company register entry | the public register record, to compare name, address and numbers with the footer |

If a document is missing altogether, that is a finding, not a reason to stop.

## 3. Observe the live site

### 3a. The scanner

```bash
python3 scripts/site_scan.py https://founder-site.example
python3 scripts/site_scan.py https://founder-site.example/signup --json > scan-signup.json
```

It reports: cookies set by the server before any consent, third-party hosts the HTML loads from, tracker and embed signatures in the HTML and in same-site scripts, whether legal links exist in the page and footer and answer with HTTP 200, a date line and word count for each legal page, outdated markers in those pages, and forms with their fields and whether a privacy link sits inside them.

Run it on the home page and on each page with a form, a checkout or an embed. Options: `--no-follow` reads only the one page; `--max-follow` limits the scripts and legal pages read; `--delay` sets the pause between requests; `--json` gives the full data.

What it cannot see, stated by the tool on every run: anything JavaScript does in the browser (cookies written by scripts, tags injected by a tag manager, content rendered client-side), what happens after a click on the banner, and whether code that is present has fired. A clean scan proves nothing. A hit is evidence to verify, not a conclusion.

### 3b. The browser check (the founder, or you with a browser tool)

The decisive test for cookies and consent takes ten minutes:

1. Open a private window with developer tools open: the storage panel (cookies, local storage, session storage) and the network panel.
2. Load the page. **Before touching the banner**, record what is stored and which third-party hosts were contacted.
3. Click "reject" or the equivalent. Reload. Record again. Anything non-essential that appears is a finding.
4. Clear, reload, click "accept". Record again: this is the list the cookie information must match.
5. Check the banner itself: is refusing as easy as accepting on the first layer; are boxes unticked; can consent be withdrawn later from a visible link.
6. Repeat on a phone-width window: banners often hide the reject button there.

Then walk the flows with screenshots: signup, checkout (every box, the button label, the summary above it), the confirmation email, cancelling a subscription, withdrawing, deleting the account, unsubscribing from a newsletter, sending a data request to the published address. Does the address work, and does someone answer?

### 3c. The codebase, if available

Search for what the documents promise:

- retention: is there a job that deletes or anonymises after the stated period, or is the period only words?
- deletion: what does "delete account" do in code, and what stays?
- consent: are the timestamp, the wording version and the source stored? Is there double opt-in if the policy says so?
- acceptance of terms: is the version recorded?
- vendors: every SDK, API host and env variable name against the vendor list.
- AI: which model providers are called and with what data.

## 4. Compare

Run in this order:

1. completeness of each document (`references/document-checklists.md`)
2. documents against each other and against reality (`references/consistency-checks.md`)
3. national mandatory information (`references/country-mandatory-info.md`)
4. unfair and void terms, currency, readability (`references/findings-and-severity.md`)

## 5. Evidence discipline

- Every finding carries its evidence: a quoted passage with document and section, a scanner line, a screenshot name, a file path and line.
- Mark each fact as **seen** (you observed it), **stated** (the founder said so) or **inferred** (you concluded it). Findings built on inference say so.
- Do not paste personal data from the product into the report. Describe the category.
- Keep the evidence log (`assets/evidence-log.md`) so that a lawyer or a later audit can repeat the check.

## 6. What an audit is not

It is not a certificate. It cannot prove compliance: it can show where the documents and the product disagree with the law or with each other on the day of the check. Say this in the report's first lines, with the list of what could not be seen.
