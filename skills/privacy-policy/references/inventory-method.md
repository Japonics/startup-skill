# The inventory: how to find every processing situation

A privacy policy is wrong in one of two ways: it describes processing that does not happen (copied from someone else), or it misses processing that does. Both come from writing before looking. This file is the looking.

The unit of work is a **situation**: one real moment in which the company gets or uses data about a person, described the way that person would recognise it ("you fill in the contact form", "your employer adds you to the workspace"). Purposes inside one situation each get their own lawful basis. A situation is finished when every column of `assets/data-inventory.md` is filled or marked as a gap.

## Contents

1. Evidence order: what to trust
2. Inspecting a codebase
3. Inspecting a live site
4. Asking the founder (only what inspection cannot show)
5. Situation catalogue: what to look for and what usually goes wrong
6. Controller, processor, joint controller, separate controller
7. Gaps: how to mark what you do not know

## 1. Evidence order

Trust, from strongest to weakest:

1. What the code or the live site does (a form field, a cookie, an SDK call).
2. What a vendor contract or dashboard setting says (region, retention setting, training switch).
3. What the founder says from memory.
4. What a vendor's marketing page says.

When two sources disagree, write down both and ask. Never settle it by guessing. Mark each row of the inventory with its evidence: `code`, `site`, `contract`, `founder`, `assumed`.

## 2. Inspecting a codebase

You are looking for five things: where data enters, where it is stored, who it is sent to, how long it stays, and how it leaves. Do not print secrets: read the names of environment variables, never their values, and never paste a `.env` file into the conversation.

**Who it is sent to.** Finding vendors is the job of the `data-map-and-vendors` skill: it scans the code for them, settles each one's role, country and contract, and keeps the single vendor register. If `startup/legal/data-map/` exists, read it and do not search again. If it does not and the skill is installed next to this one, run its scanner:

```bash
python3 ../data-map-and-vendors/scripts/vendor_scan.py <path to the repository> --format markdown
```

Without that skill, list the names in the dependency manifests and the names (never the values) of environment variables, and ask what each belongs to. Then read each vendor for its consequence in the policy:

| Vendor category | What it changes in the policy |
|---|---|
| payments | who sees card data; a provider that sells in its own name (merchant of record) is a separate controller for the sale |
| email, SMS | recipient of every address or number; newsletter and service messages are different rows |
| AI model providers | an AI row: what is sent, training, both retention periods |
| error tracking, logs, session recording | IP addresses and user ids in events; recording needs its own row and usually consent |
| analytics, advertising | consent or a real exemption; joint controllership for some pixels |
| sign-in providers | which fields they pass back; separate controller for the user's account there |
| hosting, CDN, storage | region; backups |
| support, CRM | support row; Art. 14 if contacts are imported |
| fonts, maps, videos, bot checks | recipients of the visitor's IP address as soon as the page loads |
| integrations the user connects | the user's own account there: not your sub-processor |

**Where data enters.** Search for form definitions, request models and validation schemas.

```bash
grep -rnE '<(input|textarea|select)[^>]*name=' --include='*.html' --include='*.tsx' --include='*.jsx' --include='*.vue' --include='*.svelte' --include='*.cshtml' --include='*.razor' --include='*.erb' --include='*.twig' . | head -100
grep -rnE 'z\.object\(|Joi\.object|yup\.object|class .*(Request|Dto|Form|Command)\b|BaseModel\)' --include='*.ts' --include='*.py' --include='*.cs' --include='*.java' --include='*.kt' . | head -100
```

For each form or endpoint record the fields, which are required, and whether a consent box exists and is unticked by default.

**What is stored.** Read the database schema or migrations: tables for users, sessions, consents, audit logs, invitations, uploads, messages. Look for columns such as `ip`, `user_agent`, `utm_*`, `referrer`, `birth_date`, `phone`, `notes`, `avatar`, `device_token`, `deleted_at`. A `deleted_at` column means soft delete: the policy must not say "deleted at once".

**How long.** Search for scheduled jobs and retention settings.

```bash
grep -rniE 'retention|purge|cleanup|expire|ttl|delete.*older|cron|schedule' --include='*.ts' --include='*.js' --include='*.py' --include='*.cs' --include='*.go' --include='*.rb' --include='*.yaml' --include='*.yml' --include='*.tf' . | head -60
```

Record what really runs. If nothing deletes old records, the honest retention is "until you ask or the account is deleted" and the missing job goes on the founder's task list, not into a made-up number.

**Logs and backups.** Find the logging configuration, the log sink and the backup policy (database provider settings, infrastructure code). You need the number of days for both. Deleted data survives in backups until the backup rotates.

**Cookies and browser storage.** Search for `document.cookie`, `Set-Cookie`, `cookies().set`, `localStorage`, `sessionStorage`, `indexedDB`. Give the list to the `cookie-consent` skill and keep the names for the policy's cookie pointer.

**AI features.** Find every call to a model provider. For each: what goes into the prompt (free text typed by the user, records from the database, files), whether personal data can be in it, whether outputs are stored, which plan and whether training is switched off. Run the cookbook tool `customer-data-in-ai` on the worst case.

**Mobile.** Read the app manifest and permission declarations (`AndroidManifest.xml`, `Info.plist`, `app.json`): camera, location, contacts, photos, notifications, tracking permission. Each permission is a situation or a line saying what it is not used for.

## 3. Inspecting a live site

When there is no code, or to confirm what the code suggests:

1. If the `legal-docs-audit` skill is installed next to this one, run its scanner on the home page and on each page with a form: `python3 ../legal-docs-audit/scripts/site_scan.py <url>`. It lists server-set cookies, third-party hosts, tracker signatures, forms and fields. It does not run JavaScript, so treat it as a first pass.
2. Do the browser check from the cookbook article on cookies: private window, developer tools, storage and network tabs, before and after each banner choice. Ask the founder to do it and paste the lists if you have no browser.
3. Walk each flow as a user: sign up, confirm email, reset password, invite a colleague, buy, cancel, delete the account, contact support, subscribe and unsubscribe. Each step that shows or asks for data is evidence.
4. Read the emails the product sends: sender domain, tracking pixels, unsubscribe link.

## 4. Asking the founder

Ask only what inspection cannot show, at most five questions in one message. Typical ones:

1. Which country is the company registered in, and which countries do you sell to or target? (authority, language, national rules)
2. Who are the people in the data: business customers' staff, consumers, children, patients, job applicants?
3. Does a business customer put data about its own people into the product? (controller or processor split)
4. Which tools hold personal data that are not in the code: mailbox, CRM, accounting, spreadsheets, AI assistants, meeting recorders?
5. Has anything been promised elsewhere: in the terms, a sales deck, a DPA, a security page? (the policy must match)

Everything else gets a marked gap the founder can fill later.

## 5. Situation catalogue

Use this as a checklist of places to look. It is not a list to copy: a row enters the policy only if the situation exists.

| Situation | Data usually involved | What usually goes wrong |
|---|---|---|
| Contact form, email, chat | name, email, phone, message, IP | no retention period; consent box used where none is needed; chat vendor not named |
| Demo or sales call booking | name, work email, company, calendar slot, call notes or recording | scheduling tool and call recorder missing from recipients; recording without telling the other side |
| Waitlist | email, name, source of signup, consent proof | waitlist reused as a newsletter without separate consent; no end date; no double opt-in record |
| Newsletter | email, consent proof, open and click tracking | tracking pixels not mentioned; soft opt-in assumed in a country that does not allow it |
| Account registration | email, password hash, name, phone, sign-in provider id, avatar, settings | sign-in provider's data not described; verification SMS vendor missing |
| Invited users (added by a customer) | name, email, role, set by someone else | Art. 14 duty forgotten: the person did not give the data, so the source must be stated |
| Customer content (processor role) | whatever the customer enters | written into the policy as if the company were controller; no pointer to the customer as controller |
| Payments and invoices | billing name, tax number, address, payment history | "we do not store card data" untrue when a token and last four digits are stored; merchant of record ignored |
| Product analytics | user id, events, device, approximate location | described as "anonymous" while tied to an account |
| Website analytics and ads | cookie ids, pages, referrer | fires before consent; retention setting unknown |
| Support | messages, screenshots, account data, sometimes remote access | ticketing vendor not named; screenshots hold other people's data |
| Security and logs | IP, user agent, timestamps, auth events | no retention; logs shipped to a US vendor without a transfer line |
| Fraud and abuse prevention | phone, IP, device signals, registry lookups | registry or lookup source not stated (Art. 14); automated blocking not described |
| AI features | prompts, outputs, usage log | provider not named; training setting not stated; special category data typed into free text |
| Mobile app | device token, permissions, crash data | permissions asked but not explained; SDKs added by a framework unnoticed |
| Integrations the user connects | OAuth tokens, synced fields | scope broader than described; the vendor's own platform rules (for example limited-use rules for API data) ignored |
| Recruitment | CV, notes | kept for ever; no row at all |
| Reviews, testimonials, referrals | name, text, friend's email | friend's email is Art. 14 data and a marketing message |
| Legal claims and acceptance records | terms version, timestamp, account | missing, so retention after deletion looks like a broken promise |
| Social media pages | visitor insights | joint controllership with the platform not mentioned; low priority for a first version, mark for the lawyer |

## 6. Roles

Decide the role per data set, never per company.

- **Controller:** decides why and how. Your own accounts, billing, marketing, support, security logs. The policy covers this.
- **Processor:** handles data on a customer's behalf and instructions. Customer content in a B2B product. The policy says so in one clear passage and points to the customer as the controller. The detailed duties live in the data processing agreement: use the `data-processing-agreement` skill.
- **Separate controller:** a recipient that decides its own purposes: a payment provider for fraud and regulatory duties, a sign-in provider for the user's account there, a merchant of record for the sale, a public registry. Name them and say they act under their own policy.
- **Joint controller:** two parties decide together (some advertising pixels and social plugins, shared products). GDPR Art. 26 needs an arrangement whose essence is made available to people. This is a lawyer question.

Two tests when unsure. Who would the person complain to? Who could decide to stop the processing tomorrow? If the answers differ per data set, the roles differ too.

A product with end users of business customers needs the split stated three times: in the policy, in the terms for business customers, and in the terms for end users. The three statements must agree.

## 7. Gaps

A gap is a fact the document needs and nobody has confirmed. Write it in the draft as `[GAP: what is missing, who can answer]`, and copy it to the gap list. Rules:

- Never fill a gap with a typical value. "12 months" is typical and may be false.
- A gap that changes the lawful basis, a transfer or a retention period blocks publication. Say so.
- A gap that is only a lookup (the address of the authority) does not block: look it up at the source.
- When the founder answers, record the answer, the date and who gave it in the inventory.
