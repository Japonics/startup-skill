# Reviewing the code before launch

What to read, in which order, and what a finding looks like. Load this for steps 2 to 4.

Based on the vendors' own documentation. Limits, plans and deprecation dates of a service are left out: read them on the linked pages.

## Why this order

- **Broken access control is first** on the OWASP Top 10:2025 (A01), and it is the typical failure of apps written with AI help: the screen looks right while the database or the API answers anyone.
- Veracode tests code written by AI models and reports that a large part of the tasks end with a known vulnerability, with cross-site scripting and log injection the weakest areas and SQL injection among the strongest. Veracode sells security tools, so it has an interest. Use it as a reason to look at output rendering and logs first, not as a prediction for one codebase. The figures are in [its report](https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk).
- A scanner finds patterns. It does not know that in this company the bookkeeper must not see salaries. That part is done by reading.

## The frame

**OWASP Top 10:2025** ([text](https://top10.owasp.org/2025); look at [owasp.org](https://owasp.org/www-project-top-ten/) for a newer edition and use that one):

| Code | Category | What to look for in a small product |
|---|---|---|
| A01 | Broken Access Control | one user reading or changing another's data, admin pages open, direct database access with no row rules, server-side requests to addresses a user supplies |
| A02 | Security Misconfiguration | debug mode, default credentials, open storage buckets, permissive CORS, test endpoints left on |
| A03 | Software Supply Chain Failures | no lockfile, unpinned or abandoned packages, install scripts, compromised build steps |
| A04 | Cryptographic Failures | http, home-made encryption, passwords stored readable, secrets in code |
| A05 | Injection | SQL built from strings, HTML inserted unescaped, shell commands with user input, prompts that carry user text into tool calls |
| A06 | Insecure Design | no limit on attempts, price or role decided in the browser, no separation between customers |
| A07 | Authentication Failures | weak recovery flow, sessions that never end, no second factor for admins |
| A08 | Software or Data Integrity Failures | webhooks accepted without a signature, updates or uploads trusted unverified |
| A09 | Security Logging and Alerting Failures | nobody is told when sign-in fails a hundred times or an error rate jumps |
| A10 | Mishandling of Exceptional Conditions | errors that fail open, stack traces shown to users, half-finished payments |

If you know the earlier edition: Software Supply Chain Failures widens the old "vulnerable components" category, Mishandling of Exceptional Conditions was added, and server-side request forgery was folded into A01.

**OWASP ASVS 5.0.0** is a list of testable requirements in three levels. Level 1 is the minimum baseline, aimed at first-layer defences against common attacks. The standard itself suggests that an early-stage startup with limited sensitive data might start at Level 1. Use it as the checklist behind this guide when a customer asks "which standard did you check against", and cite requirements in the versioned form the standard recommends, for example `v5.0.0-1.2.5`. This skill does not reproduce the requirement list: open the standard.

## 1. Access control

Make an inventory first. Without it the review is a sample.

- Every route, API endpoint, server action, background job and webhook.
- Every database table and view, and every storage bucket.
- Every role: anonymous, signed-in user, member of an organisation, admin, support.

For each row of the inventory, find the line on the server that decides who may proceed.

| Check | A finding looks like |
|---|---|
| Is the user identified on the server for this request? | the handler trusts a user id sent in the body or the query |
| Is ownership checked, not only sign-in? | `where id = :id` with no `and owner = :current_user` |
| For multi-company products, is the company taken from the session? | organisation id read from the request |
| Are list endpoints filtered? | "get all" returns every customer's rows |
| Are admin functions checked on the server? | the admin link is hidden in the interface, the endpoint answers anyone |
| Can identifiers be guessed? | sequential numbers in addresses with no ownership check |
| Are files private? | public bucket, or signed links that never expire |
| Can a user change fields they should not? | the update accepts `role`, `price`, `owner_id` or `is_admin` from the client |
| Does the server fetch addresses supplied by users? | image or webhook fetchers with no allow-list |

### When the browser talks to the database directly (Supabase and similar)

From Supabase's documentation:

- Enable row-level security on every table in an exposed schema. A table without it can be read and written by any role that has a grant, and existing projects often grant the `anon` and `authenticated` roles broad privileges by default.
- With row-level security on and no policies, nothing is reachable through the API with the publishable key. That is the safe starting state.
- The publishable key (`sb_publishable_...`, or the legacy `anon` JWT) is public by design. The secret key (`sb_secret_...`, or the legacy `service_role` JWT) bypasses row-level security: server only, never in a browser, a shipped app, source control or logs. The legacy keys are being phased out: check the timetable in the API keys documentation if the project still uses them.
- `auth.uid()` is empty for every signed-out request. A policy branch such as "or auth.uid() is null" returns rows to everyone. Write policies `to authenticated` and compare `(select auth.uid())` with the owner column.
- Users can change their own `user_metadata`. Never use it to decide permissions. Use `app_metadata` or a table.
- Views bypass row-level security by default. On Postgres 15 and later set `security_invoker = true`, or keep the view out of the exposed schema.
- Storage objects have their own policies. Check each bucket.

What to do: list every table with its policies ("show me the list of tables and the access rules for each one"). A table with no rules is the first question. A policy with `using (true)` is fine for a public catalogue and wrong for anything personal. Then prove it with the two-account test.

### Firebase

From Firebase's documentation on insecure rules: rules that allow read and write to everyone must never reach production, and rules that only check that someone is signed in give every registered user everyone's data. In the Realtime Database a grant at a parent path cannot be taken back at a child path. Look for `allow read, write: if true;`, `allow read, write;`, `".read": true` and conditions that stop at `request.auth != null`.

### No-code and AI builders

Run the platform's own security scan and read its findings, then do the two-account test by hand. Lovable's documentation says its checks cover database access rules, vulnerable packages and, in the deeper scan, sign-in, permissions, private data, keys, input and payments, and that the owner remains responsible and the checks do not replace a full review.

## 2. Sign-in, recovery and sessions

- Use the framework's or the provider's sign-in. Home-made password storage is a finding by itself.
- Password recovery: links that expire, single use, and the same reply whether or not the email exists.
- Email confirmation on, so that an account cannot be created on someone else's address.
- A limit on sign-in and recovery attempts. In Supabase the built-in email sender has a very low hourly limit and is meant for testing: production needs custom SMTP, and CAPTCHA is available for sign-up, sign-in and reset (Supabase production checklist).
- Sessions end on sign-out and on password change. Cookies carry Secure, HttpOnly and SameSite.
- A second factor for every administrator of the product and of the services behind it.

## 3. Payments and paid access

- The amount, the currency and the product are decided on the server. A price sent from the browser is a finding.
- Paid access is granted from a verified webhook or a server-side check with the provider, never from a redirect to a "success" page.
- Webhooks verify the provider's signature before acting. Stripe's documentation says that without verification an attacker could send fake events to the endpoint.
- Keys: only the publishable key (`pk_...`) in the browser. Secret keys (`sk_...`) and restricted keys (`rk_...`) on the server. Prefer a restricted key with the fewest permissions and one key per service. Rotation in the dashboard can keep the old key alive for a short overlap so that nothing breaks (Stripe documentation).
- Use the provider's hosted payment page, so that card details never pass through the product's server.
- Webhook handlers cope with the same event arriving twice.

`payments-europe` covers the setup. This skill checks it.

## 4. Input, uploads and output

- Database queries use parameters. No query text built by joining strings with user input.
- User text is rendered as text. Every use of raw HTML insertion is listed and justified.
- Validation happens on the server, with types, lengths and allowed values, even if the form validates too.
- File uploads: allowed types and size limit checked on the server, files stored outside the web root or in a private bucket, names generated by the server.
- If the product passes user text to an AI model that can call tools or read private data, treat that text as untrusted input. Actions that send, pay, delete or publish need confirmation by a person.

## 5. Secrets and configuration

- No secret in the repository, in its history, in the browser bundle or in AI chat logs. A secret that was ever there is replaced: GitHub's guidance is to revoke or rotate first, because rewritten history still leaves copies in clones, forks and cached views.
- Environment variables with a public prefix (`NEXT_PUBLIC_`, `VITE_`, `REACT_APP_` and similar) are shipped to every visitor. Only public values may carry them.
- `.env` files are ignored by git. An example file with empty values is committed.
- Debug mode off, test endpoints removed, default passwords changed, CORS limited to the product's own origins.
- Spending limits and alerts on every paid API and on the cloud account, so that a leaked key does not become a bill for thousands.
- Secret scanning: free and automatic on public GitHub repositories. On private repositories it is a paid feature for organisations. A pre-commit hook is the free alternative.

## 6. Dependencies and licences

- A lockfile is committed and the build installs from it.
- No package pinned to "latest" or "*".
- Run the ecosystem's own audit where it exists (`npm audit`, `pip-audit`, `composer audit`, `bundle audit`) and read the critical and high results. This needs network access, so ask the founder before running it.
- Remove packages nothing imports.
- Licences: list the direct dependencies. Permissive licences (MIT, BSD, Apache-2.0) are routine. Copyleft and source-available licences (GPL, AGPL, SSPL, BUSL and similar) need a decision before launch. `ip-and-open-source` explains what each asks. `python3 scripts/repo_scan.py PATH --licences` lists installed npm packages with such licences.

## 7. Errors, logs and limits

- Users see a plain message and a reference. Stack traces, queries and file paths stay on the server.
- Failures close the door: if the permission check throws, the request is refused.
- Log sign-in successes and failures, permission refusals, admin actions, payments and errors.
- Keep out of logs, following OWASP's logging guidance: passwords, access tokens, session identifiers, encryption keys, connection strings, payment card and bank data, health and identity-number data, and personal data beyond what is needed to investigate. Log a user id, not an email address.
- Somebody is told when errors spike. Logging without alerting is category A09.
- Limits on sign-in, sign-up, password reset, sending of emails or texts, uploads, and every endpoint that costs money per call (AI, search, maps).
- Decide how long logs are kept and who can read them. Logs with personal data fall under the GDPR like any other store.

## The two-account test

Thirty minutes, no developer needed. Use a staging copy or test users.

1. Create two accounts, ideally in two different browsers.
2. As the first, add data with names that are easy to recognise: an order, a note, a file.
3. Copy the address of the page that shows it, and the address of the file.
4. Open both as the second user. The answer must be a refusal.
5. Repeat signed out. Try the admin area too.
6. Change the number or code at the end of the address by one.
7. If the product has an API, repeat with the second user's session against the first user's identifiers, for read, update and delete.
8. For multi-company products, repeat with two users in two different companies.

Passing does not prove that everything is fine. Failing proves that something is wrong, and the launch waits. Repeat after every large change: put it on the release list.

## Severity

| Level | Meaning | Examples |
|---|---|---|
| Blocker | fix before any real user | another user's data reachable, a live secret in the repository or the browser, fake payment events accepted, admin area open, no backup |
| Fix within 30 days | real weakness, limited reach or a compensating control | no limit on sign-in attempts, verbose errors, missing lockfile, copyleft dependency not yet assessed |
| Can wait | hygiene | missing headers on a static page, unused packages, version numbers in headers |

Raise the level by one when the data is health, financial or children's data, or when many companies share the product.

## How to write a finding

```text
[Blocker] Orders of other customers can be read
Where: src/app/api/orders/[id]/route.ts, line 14; table public.orders has no row-level security
What a stranger can do: any signed-in user reads any order by changing the id in the address
Reproduce: sign in as user B, open /api/orders/<id of user A's order>
Fix: enable row-level security on public.orders with a policy on user_id; add an ownership check in the handler
Check the fix: repeat the two-account test; expect 403 or 404
Reference: OWASP Top 10:2025 A01
```

No secret values, no real customer data in the example or in the report. This example is made up.

## What this review cannot do

- Find flaws in business rules nobody described.
- Replace a penetration test or a review by someone who has broken such systems before.
- See settings that live only in a provider's dashboard, unless the founder shows them.
- Stay valid after the next large change.

Say this in the report.
