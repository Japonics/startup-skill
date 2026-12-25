# Domain and email plan: [company or project name]

Written on [date] with the `domain-and-email` skill. General information, not legal advice. Every statement is marked known (K), assumed (A) or unknown (U).

## 1. Name check

| Where searched | Term | Territory or register | Date | Hits |
|---|---|---|---|---|
| TMview | | | | |
| Company register | | | | |
| Web, app stores | | | | |
| Other endings (.com, .eu, national) | | | | |

Verdict: [clear so far / needs an attorney / pick another name]. Reason: [one sentence].

## 2. Domain

| | Main domain | Second domain (redirect) |
|---|---|---|
| Name | | |
| Why this ending | | |
| May this company register it (rule, source) | | |
| Registrar | | |
| Registrant (legal owner) | [company name, register number] | |
| If registered by a person for now: passes to the company by | [date, where this is written down] | |
| Registrar account email | [role address, who receives it] | |
| Two people with access | | |
| Two-step verification | [app / key / not yet] | |
| Automatic renewal | [on / off] | |
| Expires on | | |
| First year, each later year (excl. VAT, source, date) | | |
| DNS hosted at | | |

Five-year cost from the `domain` tool: [total]. Inputs that were defaults: [list].

## 3. Email

Service and plan: [name], [price per person a month, source, date]. Why: [one sentence].
Cost from the `email-on-your-domain` tool: [per month], [per year].
Administrators: [two names]. Two-step verification required for all users: [yes / not yet].
Data processing terms accepted on [date], stored at [where]. Data location: [K/A/U].

| Address | Type (mailbox, alias, group) | Delivered to |
|---|---|---|
| | | |

## 4. Everything that sends as this domain

| Sender | What it sends | From address | SPF entry | DKIM selector | Signs with our domain |
|---|---|---|---|---|---|
| | | | | | [yes / no / unknown] |

## 5. DNS records to publish

| # | Type | Name | Value | Published on |
|---|---|---|---|---|
| 1 | TXT | @ | v=spf1 ... ~all | |
| 2 | TXT or CNAME | [selector]._domainkey | | |
| 3 | TXT | _dmarc | v=DMARC1; p=none; rua=mailto:... | |

Records for the redirect-only domain: `v=spf1 -all`, `v=DMARC1; p=reject`, null MX. Published on: [date].

## 6. Checks

- `dns_check.py` run on [date]: [no failures / list]. Output saved as `dns-check-[date].txt`.
- Test message to Gmail on [date]: SPF [ ], DKIM [ ], DMARC [ ].
- Test message to Outlook.com on [date]: [inbox / junk].
- Test message to [local provider] on [date]: [inbox / spam].
- Website form sent from a phone reaches [address]: [yes / no].

## 7. DMARC steps

| Step | Policy | Planned date | Condition to move on | Done on |
|---|---|---|---|---|
| 1 | p=none | | A month of reports with only known, aligned senders | |
| 2 | p=quarantine | | A further clean month | |
| 3 | p=reject | | End state; reports read monthly | |

Reports are read by: [name], every [week].

## 8. Open points and who does them

- [ ] [what, who, by when]

## 9. What this does not do

These records prove who sent a message. They do not guarantee the inbox: content, complaints and sending history decide that.
