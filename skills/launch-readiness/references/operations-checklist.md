# Accounts, backups, rollback and watching

Everything around the code that decides whether a bad day is an hour or a month. Load this for steps 5 and 6.

Provider facts here describe how a service works, not what its plans include or cost. Plans change: read the provider's own page for the founder's plan and note in the report what you read and when.

## Accounts the company must own

An account is the company's when three things are true at once:

- **Address.** Registered to a company email, ideally a shared one such as `accounts@yourcompany.com`.
- **Payment.** A company card is attached and invoices carry the company's details. An expired private card can switch the product off.
- **Two administrators.** Each with their own sign-in and second factor. A founder working alone keeps recovery codes and instructions in a safe place known to someone they trust.

Also check who is the party to the contract. For a domain that is the registrant recorded at the registrar: a domain bought by a private person belongs to that person, even if the company paid.

Order of work, because recovery of everything else depends on the first two:

1. Domain and DNS.
2. Company email.
3. Code repository: an organisation the company owns. People join with their own logins.
4. Cloud, hosting and database.
5. Payment provider. Changing the owner takes longest, because the provider verifies the company again.
6. App store developer accounts, organisation type. For an organisation account Apple and Google ask for a D-U-N-S number and a registered legal entity; a personal account does without them but shows your own name in the store. Apply weeks before launch. The rest is in the skill `app-store-launch`.
7. Social media, analytics and advertising accounts, design files, keys and accounts at AI services.

Run the checklist and write the register:

```bash
python3 scripts/cookbook_tool.py run accounts done=1,2,3
```

Fill `assets/accounts-register-template.md` from the card statement and the invoice mailbox, where forgotten services show up. The column "what stops without it" tells you where to start. Passwords never go in the register.

Things that go wrong:

- One shared password. Nobody's access can be removed without changing everyone's.
- An agency or freelancer as the only administrator. That includes Japonics, the publisher of this skill.
- A repository moved to the organisation while the builder still points at the old owner. Reconnect and test.
- A company social profile tied to one private profile.
- The day someone leaves is the day their access ends. Work from the register, that same day.

Access is not ownership of the code. `ip-and-open-source` covers the rights.

## Sign-in to the services themselves

Start with email. Almost every service has a "forgot my password" link that goes to the mailbox, so whoever holds the mailbox holds the registrar, the cloud and the repository.

1. A new, long email password created in a password manager.
2. A second factor. CISA's ranking: a security key first, then an authenticator app with number matching, then an app with one-time codes, with codes by text message or email as the weakest option, to be used only when nothing stronger is available. Start with administrator accounts.
3. Recovery codes printed and kept away from the office.
4. Forwarding rules and connected apps reviewed. Remove what nobody recognises.
5. Repeat at the registrar, the cloud, the repository, the bank and the payment provider.

The rest of one afternoon's list is in the tool:

```bash
python3 scripts/cookbook_tool.py run security done=1,2
```

It covers a password manager, two administrators, automatic updates and disk encryption, keys out of code and AI chats, a test environment without real customer data, a leavers list, and before the first customer: the two-account test, a limit on sign-in attempts, an error log somebody reads, a cloud cost alert, a restored backup and an agreed responder.

Do not force monthly password changes. The UK's NCSC advises against it, because people then pick weaker passwords (as cited in the cookbook). Change a password when a leak is suspected.

## Backups

A backup answers two questions: how much work can be lost, and how long the product can be down.

What usually goes wrong is ordinary: someone deletes the wrong table, an update quietly damages data, a card expires and the provider closes the project, or someone takes over the account and deletes everything together with the backups. So one copy at the same provider is not enough.

The 3-2-1 rule, translated for a startup in the cloud:

1. Production data.
2. An automatic copy at the provider, daily, kept for at least a couple of weeks.
3. A copy on a separate account with another company, whose password is not held by anyone who uses the first account every day.

### What the plan really covers

Ask every provider, and keep the reply:

- Does my plan make backups at all, and for how many days are they kept?
- Do they cover files, user accounts and settings, or only the database?
- Can I download a copy?
- What happens to the backups if I delete the project or miss an invoice?

Supabase, as the common example. Whether a plan makes daily backups, how many days it keeps them and what point-in-time recovery costs depends on the plan: read [Database backups](https://supabase.com/docs/guides/platform/backups) and the price page for the plan the founder is on, and write the three answers into the report. What holds across plans:

- If the plan makes no backups, export with `supabase db dump` on a schedule and keep the copies elsewhere. The production checklist also says when an idle project is paused.
- Point-in-time recovery is a paid add-on. Switching it on replaces the daily backups.
- Backups do not contain files in Storage, only their metadata. Files need their own copy.
- Deleting a project permanently deletes its backups.
- A restore makes the project unavailable while it runs.

In Lovable's built-in backend, removing a database deletes its backups, user accounts and stored files, and going back to an earlier version restores code, not data.

### Work out the cost of the worst day

```bash
python3 scripts/cookbook_tool.py run backups interval=24 records=40 minutes=5 restore=6 standstill=40 work=25 notice=3 retention=7
```

Inputs: hours between backups, new records a day, minutes to recreate one by hand, hours to get running again, cost of an hour of downtime, cost of an hour of work, days until damaged data is noticed, days backups are kept. The last two matter most: if an error is noticed after ten days, seven days of backups do not help. The calculator leaves out customers who leave and contractual penalties.

### The restore drill

1. Choose a backup from three days ago. The newest one succeeds too easily.
2. Start a stopwatch. The real time includes the search for passwords.
3. Restore into a new, empty project. Never onto the live product.
4. Sign in as a customer. Check one order, one file and one password reset.
5. Write the steps down as you go, so that someone else can do it.
6. Delete the test environment. It holds real customer data.
7. Put the next drill in the calendar, three months on.

Record it in `assets/restore-drill-log-template.md`. Restoring personal data in a drill is processing personal data: keep the copy private and short-lived.

Also:

- Syncing is not a backup. A cloud drive or a repository copies a deletion too.
- Backups contain personal data. Encrypt them, limit access, decide when they are deleted. The ability to restore availability and access in a timely manner is one of the measures GDPR Art. 32(1)(c) names.
- An alert for a failed backup job. A job that has failed for a month looks like a working one if nobody is told.
- Copy what lives outside the database: uploaded files, DNS settings, the list of services, customer contacts.

## Rollback and the off switch

Write these in the report, in the founder's own stack's terms.

- **Go back one version.** Where is the previous build, who can deploy it, how long does it take? Hosting platforms usually keep earlier deployments. In a builder, bookmark the last version that worked.
- **Database changes.** A code rollback does not undo a change to the data. Take a backup before every change to tables, and prefer changes that add over changes that remove or rename.
- **The off switch.** How to put up a maintenance page, pause payments and stop background jobs. Who decides, and whom they tell.
- **Try it once** on staging before launch.

## Watching

| What | Minimum for launch |
|---|---|
| Errors | an error tracker or the platform's log alerts, sending to an address or channel somebody reads daily |
| Availability | an outside monitor that requests the home page and one signed-in health address every few minutes |
| Payments | the provider's emails for failed payments and disputes go to a shared address |
| Cost | a budget alert on the cloud account and on every paid API |
| Security events | sign-in failures and permission refusals are logged; a spike notifies someone |
| Provider status | subscribed to the status pages of hosting, database, payments and the AI model |
| Model retirement | the provider's deprecation notices go to an address somebody reads |

A status note for customers: one sentence on where they will hear about outages (a status page, an email, a pinned post) and how to reach a person. Decide it before the first outage.

## Before every release

Keep this list short enough to be used.

1. Two-account test on the changed parts.
2. Repository scan clean of blockers.
3. Backup taken if the database changes.
4. Previous version known and deployable.
5. Somebody watching errors for the first hour.

## Worked example (made up)

Three people in Helsinki are a week from launch. The domain is on Lina's private account, the repository on Mikael's, payments on Sofia's free email address. The database is on a free plan with no backups. Findings: three blockers on accounts with one administrator each, one blocker on backups. Tidying takes two afternoons and one domain transfer. Changing the owner of the payment account takes longest, because the provider checks the company again, so the launch moves by a week.
