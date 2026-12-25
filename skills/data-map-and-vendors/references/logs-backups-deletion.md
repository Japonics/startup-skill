# Logs, backups and deletion paths

Load in step 6. Policies promise deletion; products often only hide a row. This step finds what really happens.

## 1. Logs

| Log | Personal data in it | Default to question |
|---|---|---|
| Web server, CDN, firewall | IP address, address requested with parameters, browser | kept as long as the disk allows |
| Application log | user id, email in messages, sometimes whole objects | `log(user)` prints everything |
| Authentication | attempts, IP address, device | useful for security: give it its own period |
| Error tracking | see the plug-in reference | the plan's period, not yours |
| AI traces | full prompts and answers | text on by default |
| Email service | recipient, subject, sometimes body | the vendor's period |
| Admin actions | who opened which record | keep longer than the rest, restrict who reads |

Rules that work: no names, tokens, bodies or prompts in logs; ids instead; parameters that carry an address or token removed before logging; one period per log with a reason, set in the tool; security logs separate. The CNIL's guide for developers asks for minimised logs with their own retention period, automatic purging, and a log of the deletions, which can serve as proof.

## 2. Backups

- Write down: what is in them, where, encrypted with whose key, how many days until overwritten, who can restore.
- Nobody edits single people out of a backup. The workable pattern: delete in the live system now, let the backup expire on a short fixed rotation, and keep a list of deleted ids to apply again after a restore. Tell people the total time in the policy.
- Forgotten copies: manual dumps, a snapshot before a migration, the staging database, a developer's laptop, a vendor's own backup. List or delete them.
- Test a restore, then run the deletion list against it.

## 3. One deletion path per kind of person

Fill the table in `assets/data-map.md` for each: visitor, waitlist or newsletter contact, trial user, user in a customer's workspace, owner of a workspace, private customer, contact in the CRM, person who appears in someone else's content, applicant.

For each: what starts it (request, end of contract, period over), who or what does it, systems in order, what stays and on which ground, how long until complete, how it is proved.

Order that avoids surprises:

1. stop collection: sessions, API keys, connected accounts revoked at the provider
2. copy out what the law requires (invoices) into its own place, without the rest
3. delete the main record and files; check foreign keys and "soft delete" flags
4. delete at vendors: email lists, CRM, support, analytics person profile, AI traces, vector store, payment customer where allowed
5. put the id on the list for restores; keep the address on a suppression list only if the person must not be contacted again
6. confirm to the person

What the law says: erasure without undue delay where a ground in Art. 17(1) applies, for example the data is no longer necessary or consent is withdrawn; exceptions in 17(3), among them a legal obligation and legal claims. A processor deletes or returns the data at the end of the service, at the customer's choice (Art. 28(3)(g)). If data was passed on, recipients must be told of the erasure unless impossible or disproportionate (Art. 19).

## 4. Prove it

Create an invented person in a test or production account. Use every function. Delete them by the normal path. Then search for the id and address in the database, storage, logs, email service, CRM, analytics, error tracking, AI tools. Record where they were still found and until when that is expected. Repeat after each new vendor.

Checks in code: every table with a user id is either in the deletion routine or on the list of exceptions; a test fails when a new one is on neither; each retention period has a scheduled job, and the job reports when it last ran and how many rows it removed.

## 5. What to write when there is no answer yet

"Nobody deletes it" goes on the map as it is, with an owner and a date for the fix. The policy must not promise a period until the job runs. If the policy is already published with a promise the product breaks, fix the product first or correct the policy now: tell the founder this plainly.
