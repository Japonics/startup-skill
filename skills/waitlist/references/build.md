# Building the waitlist

Checked on 24 December 2026.

## Contents

1. Which route
2. The flow
3. Routes and what each returns
4. Data model
5. Tokens
6. Sending the emails
7. Rate limits and abuse
8. The daily job
9. Adapting the reference handlers
10. Testing
11. The no-code route
12. Requests from people
13. Go-live checklist

## 1. Which route

| Situation | Route |
|---|---|
| A developer, an existing backend or serverless functions | The reference handler in the stack's language (`assets/node/` or `assets/python/`), adapted |
| No developer, a site builder | The no-code route, section 11 |
| Ten people expected, all known by name | No form. Write to them. A list of ten is a spreadsheet and ten emails, and the consent is their reply |

Do not build a custom system to test an idea if a checked tool does the same in an evening. Do not use a tool that cannot do double opt-in or cannot show when and how each person consented.

## 2. The flow

```text
1. Person fills the form, ticks consent        POST /waitlist/subscribe
2. Server stores a pending entry, logs consent "requested" (version, time, IP),
   sends ONE confirmation email
3. Person sees "Check your inbox"              (same page whatever happened)
4. Person opens the link                       GET /waitlist/confirm?t=...
   Server only checks the token and shows a page with a button
5. Person presses the button                   POST /waitlist/confirm
   Server marks the entry confirmed, logs "confirmed", sends the welcome email
6. Founder writes personally within days
7. Any email: person follows the link          GET /waitlist/unsubscribe?t=...  (page with buttons)
   and presses a button, or their mail program POST /waitlist/unsubscribe       (takes effect)
   uses the one-click header
8. Daily job deletes unconfirmed entries after 7 days and entries past the retention limit
```

Two points that are easy to get wrong:

- **Step 3 is identical for a new address, a pending one and one already on the list.** Otherwise the form tells anyone whether a given person signed up.
- **Step 4 changes nothing.** Mail servers and security tools open the links in incoming mail. If opening confirmed, a scanner would consent on the person's behalf. Only the POST in step 5 counts. The same holds for unsubscribing.

## 3. Routes and what each returns

| Route | Calls | Response |
|---|---|---|
| `POST /waitlist/subscribe` | `subscribe(form, ip, referrer, own_host)` | `accepted`: redirect (303) to the "check your inbox" page, and send the returned email if there is one. `invalid_email`, `consent_required`: show the form again with the message and the fields kept. `rate_limited`: status 429 with a plain message |
| `GET /waitlist/confirm?t=` | `check_confirm_token(t)` | Valid: the page with the confirm button. Invalid: the "link no longer works" page |
| `POST /waitlist/confirm` | `confirm(t, ip)` | `confirmed` or `already_confirmed`: the "you are on the list" page; send the welcome email only for `confirmed`. Otherwise the "link no longer works" page |
| `GET /waitlist/unsubscribe?t=` | nothing | The page with the two buttons |
| `POST /waitlist/unsubscribe` | `unsubscribe(t, purpose)`; with a body of `List-Unsubscribe=One-Click` and no purpose, use `all` | A short confirmation page, status 200, no redirect |

For every route: HTTPS only; `Cache-Control: no-store`; `Referrer-Policy: no-referrer` on pages whose address contains a token, so the token is not passed on to other sites; no token in logs or analytics.

The IP address: behind a proxy or a hosting platform, take it from the header that platform documents, not from a header a client can set freely.

Cross-site request forgery: the subscribe form needs no login and creates no risk beyond what the rate limit and double opt-in already cover. The confirm and unsubscribe POSTs are authorised by the signed token itself.

## 4. Data model

Two tables hold personal data; a third holds rate counters. The Python flavour creates them in SQLite as an example; use the same shape in any database.

```sql
CREATE TABLE signups (
  id            BIGINT PRIMARY KEY,        -- or serial / identity
  email         TEXT NOT NULL,             -- as typed
  email_key     TEXT NOT NULL UNIQUE,      -- lower-cased, for lookups
  answer        TEXT,                      -- the one question
  status        TEXT NOT NULL,             -- pending | confirmed
  waitlist      BOOLEAN NOT NULL DEFAULT TRUE,
  newsletter    BOOLEAN NOT NULL DEFAULT FALSE,
  locale        TEXT,
  utm_source    TEXT, utm_medium TEXT, utm_campaign TEXT,
  referrer_host TEXT, landing_path TEXT,
  nonce_hash    TEXT,                      -- hash of the confirmation nonce
  created_at    TIMESTAMPTZ NOT NULL,
  confirm_sent_at TIMESTAMPTZ,
  confirmed_at  TIMESTAMPTZ
);

CREATE TABLE consent_log (                 -- the proof; append only
  id       BIGINT PRIMARY KEY,
  email    TEXT NOT NULL,
  event    TEXT NOT NULL,                  -- requested | confirmed | withdrawn
  purpose  TEXT NOT NULL,                  -- waitlist | newsletter
  version  TEXT NOT NULL,                  -- version of the consent text shown
  at       TIMESTAMPTZ NOT NULL,
  ip       TEXT
);
```

Why two tables: the entry is deleted when the person leaves or the list ends; the proof stays for its own, longer period and then goes too. Keeping them apart makes both deletions simple and makes it hard to email someone from the proof table by mistake.

Founder's working notes (who was called, what they said) belong in the CRM or the interview files, under `customer-interviews`, not in new columns here.

Access: the database is reachable only by the handler and by named people. An export to a spreadsheet is a copy of personal data: note where it is and delete it when done.

## 5. Tokens

Format: `purpose.id.expiry.nonce.signature`, the signature being HMAC-SHA256 over the first four parts with a server-side secret, base64url encoded.

| Property | Confirmation token | Unsubscribe token |
|---|---|---|
| Signed | Yes | Yes |
| Expires | After 7 days | Never: links in old emails must work |
| Single use | Yes: a random nonce is in the token and its hash in the entry; confirming clears it; a newer email replaces it | No: unsubscribing twice is harmless |
| Purpose bound | `confirm` | `unsub`; one cannot be used as the other |

The secret: at least 32 random bytes, from the platform's secret store or an environment variable, never in the repository, different per environment. Generate with `python3 -c "import secrets; print(secrets.token_hex(32))"`. Rotating it invalidates every outstanding link, including unsubscribe links in sent emails; if rotation is needed, accept the old secret for unsubscribe tokens for a transition period.

Compare signatures in constant time (the handlers do). Do not put the email address in the token: the token ends up in browser history and mail logs.

## 6. Sending the emails

The handler returns what to send; the route sends it through the mail provider's API.

- The sending domain has SPF, DKIM and DMARC in place first: `domain-and-email`. A confirmation email that lands in spam looks like a waitlist nobody confirms.
- Use a transactional mail service or the company's mail system. For a few dozen a week either works. Check its data processing agreement and where it stores data.
- Turn off click tracking and open tracking for these emails. Tracking rewrites the confirmation link through the provider's domain, which breaks trust and can break the token, and tracking who opened an email is extra processing of personal data that the consent given on the form did not cover.
- Plain text, or a simple HTML version with a text alternative. The confirmation link is written out in full.
- "From" is a person at an address that receives replies. No noreply.
- After confirmation, each email carries the `List-Unsubscribe` and `List-Unsubscribe-Post` headers.
- If sending fails, the sign-up stays pending and the person can try again after ten minutes. Log the failure without the token.

## 7. Rate limits and abuse

Implemented in the reference: five sign-up attempts per IP address per hour; one confirmation email per address per ten minutes; the trap field. Add at the edge (hosting platform or reverse proxy) a general request limit per IP address for the three POST routes.

Signs of abuse to look at weekly: many pending entries that never confirm from one network; bounces from the mail provider; complaints. If confirmation emails bounce in numbers, stop and look before the sending domain's reputation suffers.

Addresses that hard-bounce are removed. Do not re-send confirmations in bulk "as a reminder": an unconfirmed address has not consented to a second email.

## 8. The daily job

`purge()` once a day, from the platform's scheduler:

1. Deletes pending entries older than 7 days.
2. Ends confirmed entries older than the retention limit (12 months in the reference), logging the end.
3. Deletes proof whose own retention has passed.

Log the counts, not the addresses. When the product launches: send the launch email, then end the waitlist purpose for everyone, keeping only people with newsletter consent on the newsletter.

Backups: an entry deleted today is still in last week's backup. Decide and write down how long backups live, and do not restore deleted people into the live list.

## 9. Adapting the reference handlers

Both flavours expose the same five operations and pass the same tests.

**Python (`assets/python/waitlist.py`).** Standard library only. `Waitlist(db, secret, base_url, consent_version)` takes an `sqlite3` connection; for PostgreSQL or MySQL keep the logic and replace the SQL calls with the project's database layer (placeholders and the upsert differ). In Flask, FastAPI or Django, each route reads the form, calls one method and maps the result code to a response as in section 3.

**Node and TypeScript (`assets/node/waitlist.ts`).** `createWaitlist({ store, secret, baseUrl, consentVersion })`. Implement the `Store` interface (ten small methods) for the project's database; `MemoryStore` is for tests only. Works in a serverless function, an Express or Hono route or a Next.js route handler. On an edge runtime without `node:crypto`, replace the four crypto calls with Web Crypto.

In either:

- Set `consent_version` from the same place the form's text comes from, so they cannot drift apart.
- Keep the constants at the top in line with the privacy policy. If the policy says 7 days and 12 months, the code says 7 days and 12 months.
- Keep the tests and add one for each change.
- Have a second person read the adapted code. This handles personal data and sends email in the company's name.

## 10. Testing

Automated, before every deploy:

```bash
cd assets/python && python3 -m unittest -v
cd assets/node && node --test waitlist.test.ts        # Node 23.6 or later
# Node 22.6 to 23.5: node --experimental-strip-types --test waitlist.test.ts
```

By hand, on the live system, with addresses at three different mailbox providers:

1. Sign up. One email arrives, in the inbox, within a minute. It contains no marketing.
2. Sign up again with the same address at once. No second email. The page shown is the same.
3. Open the link. The entry is still pending. Press the button. Confirmed; the welcome email arrives.
4. Press the link again. A friendly page, no error, no second welcome email.
5. Sign up with an address already confirmed. Same page as in step 1, no email.
6. Tick only the waitlist box and check that the newsletter flag is off.
7. Send the form with the consent box unticked. The form returns with a message and the fields kept.
8. Use the unsubscribe link from the welcome email: newsletter only, then everything. Check that the entry is gone and the proof remains.
9. In Gmail, use the "Unsubscribe" button next to the sender's name (it appears once the one-click headers are in place and the provider trusts the sender).
10. Fill the hidden trap field with a script or the browser's tools. Nothing is stored.
11. Use the whole form with the keyboard only, and with the page zoomed to 200%.
12. Run the daily job against a test entry dated eight days back.
13. Ask for your own data by email and time how long the answer takes.

## 11. The no-code route

A form tool and a mailing tool, or one tool that does both. Named products change their features and terms too often to list here with confidence: check any candidate against this table on its own documentation, on the day.

| Must have | How to check |
|---|---|
| Double opt-in that can be switched on for the list or form | Its documentation; then test it |
| A confirmation email you can edit down to the bare request | Edit it; remove logos, banners and promotional text |
| A record per subscriber of sign-up and confirmation time and IP address, and of the form or text version | Export one test subscriber and look |
| Separate consent fields (waitlist, newsletter) stored separately | Create both, sign up with one, export |
| An unsubscribe link in every email and one-click headers | Send a test and view the source |
| Automatic deletion of unconfirmed subscribers, or an easy way to do it weekly | Documentation; otherwise a calendar reminder |
| Export and deletion of one person's data | Try it |
| Sending from your own domain with your own DKIM | Its domain verification page; `domain-and-email` |
| No tracking forced on: open and click tracking can be switched off | Settings |
| A form you can embed without third-party cookies, or a hosted form page on the tool's domain that you link to | Load the page with the browser's network panel open |

And in its data processing agreement (GDPR Art. 28) and terms:

1. Is there a DPA, and is it accepted by signing up or must it be requested? Save a copy with the date.
2. Where is the data stored? If outside the EEA: on what transfer basis, and which sub-processors, with a list you can read?
3. Does the tool use subscribers' data for its own purposes (advertising, "improving services", training models)? If so, look elsewhere.
4. What happens to the data when the account is closed, and how fast?
5. Does it notify you of a breach, and how soon?
6. Does the free plan put the tool's branding or advertising into your emails? An advertisement in a confirmation email is a problem.

If the form tool and the mailing tool are separate, the address passes through two processors: both go into the privacy policy, and the consent record must exist in at least one of them in exportable form.

Keep your own copy of the consent texts and their versions in the workspace. The tool's record shows that a box was ticked, not what the box said last March.

## 12. Requests from people

- **"Remove me."** The unsubscribe link does it. If they write instead, do it by hand the same day and reply.
- **"What do you have about me?"** `export_person()` in the Python flavour, or the tool's export. Answer within one month (GDPR Art. 12(3)).
- **"I never signed up."** Look at the consent log. If the entry is pending, it will be deleted; apologise and remove it now. If it is confirmed, tell them when and from where it was confirmed, and remove them.
- **A reply that is a complaint.** Answer as a person. If it mentions a lawyer or an authority, stop and get advice.

## 13. Go-live checklist

- [ ] Privacy policy has the waitlist section and is linked next to the form.
- [ ] Company details are on the page (`landing-page`).
- [ ] Consent texts are final, versioned and saved with a screenshot of the form.
- [ ] SPF, DKIM and DMARC pass for the sending address.
- [ ] Automated tests pass; the manual run of section 10 is recorded.
- [ ] The daily job is scheduled and its first run was checked.
- [ ] DPAs with the mail provider, form tool and host are saved.
- [ ] Tracking in emails is off.
- [ ] The founder has blocked time in the calendar to write to each person within days.
- [ ] The end date and the "build, change, stop" results are in `plan.md`.
