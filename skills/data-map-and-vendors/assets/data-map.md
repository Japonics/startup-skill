# Data map: [company], [product]

Internal working paper, not for publication. Made on [date] by [who]. Looked at: [repository at commit, recording of date, settings of vendors, answers of founder]. A lawyer reviews it before documents are built on it.

One row per field, or per group with the same answers. Evidence: `code` (file:line), `network`, `setting`, `contract`, `founder`, `assumed`. Unknown: `[GAP: question, who can answer]`. The first two rows are examples: replace them.

## 1. Fields

| # | Field | About whom | Comes from (form, import, device, worked out) | Why: the action it serves | Needed? Verdict | Special category or child? | Who sees it: roles, other users | Stored in: system, region | Goes to: register rows | How long, and what removes it | Our role | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | work email | user of a customer | sign-up form | login; service messages | needed: keep | no | workspace admins; support | main database, [region] | V1, V2 | until account deletion, then [n] days; job `[name]` | controller | code `[file:line]` |
| E2 | phone | user | sign-up form, required | none found | stop | no | support | main database | V1, V5 | nobody deletes it | controller | code, founder |
| | | | | | | | | | | | | |

## 2. Logs and copies

| Log or copy | Personal data in it | Where | Who can read it | Period and setting | Change needed | Evidence |
|---|---|---|---|---|---|---|
| web server and CDN | | | | | | |
| application log | | | | | | |
| error tracking | | | | | | |
| AI traces, embeddings | | | | | | |
| email service history | | | | | | |
| backups | | | | overwritten after [n] days | | |
| exports, staging, laptops | | | | | | |

## 3. Defaults

| Setting | Now | Should be | Done |
|---|---|---|---|
| visibility of a new profile, workspace, file | | private | [ ] |
| role of a new member | | lowest | [ ] |
| optional tracking, personalisation, model improvement | | off | [ ] |
| indexing of user pages by search engines | | off until published | [ ] |

## 4. Deletion paths

| Kind of person | Started by | Steps in order: system, who or what | What stays, ground, how long | Complete after | Tested on, result |
|---|---|---|---|---|---|
| newsletter or waitlist contact | | | proof of consent | | |
| user in a customer's workspace | | | | | |
| owner; whole workspace | | | invoices | | |
| private customer | | | invoices | | |
| contact in the CRM | | | | | |
| person in someone else's content | request passed to the customer | | | | |

## 5. Gaps and fixes, most harmful first

| # | Gap or fix | Harm if left | Who | By |
|---|---|---|---|---|
| 1 | | | | |
