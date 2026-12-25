Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Exit plan: from [vendor and service] to [target]

Role: [we leave a vendor | a customer leaves us]. Leader: [name], stand-in: [name]. Contact on the other side: [name]. Approved by: [name, date].

## 1. Why and what counts as success

- Reason: [price, risk, features, law]
- Success: [for example all invoices of the current year open in the new system, 0 lost contacts, support inbox works, one full billing run]. Confirmed in writing by: [name]
- We stop and go back if: [condition]

## 2. Calendar

From `scripts/switch_dates.py`:

| Date | Event |
|---|---|
| | request sent and received, proof: [ ] |
| | last day for the provider to say that 30 days are not feasible |
| | end of notice, transition starts |
| | rehearsal finished |
| | freeze, final export |
| | end of the transition |
| | last day to fetch data |
| | erasure, confirmation |

## 3. What moves

| Category | Counter in the old system on [date] | Format | Target, mapping | Lost or changed on the way | Checked by |
|---|---|---|---|---|---|
| | | | | | |

Also: users and rights, automations, templates, integrations, webhooks, keys, DNS and email records, saved links, scheduled reports, retention rules, consents.

## 4. What stays behind

| Item | Why | What we do instead |
|---|---|---|
| | | |

## 5. Steps

| No. | Step | Who | Needs | Done |
|---|---|---|---|---|
| 1 | trial import with a small sample | | | |
| 2 | full export for the rehearsal, check with export_check.py | | | |
| 3 | import, compare counters, open 20 records by hand | | | |
| 4 | tell users what changes and when | | | |
| 5 | freeze the old system or record changes made after the export | | | |
| 6 | final export, check, import | | | |
| 7 | switch integrations, DNS, sign-in | | | |
| 8 | watch for [days], way back open | | | |
| 9 | confirm success in writing | | | |
| 10 | revoke keys and access, update the vendor list and privacy policy | | | |
| 11 | get confirmation of erasure | | | |

## 6. Risks

| Risk | Sign | Answer |
|---|---|---|
| export misses a category | counter differs | ask before the freeze, do not confirm success |
| two systems write at once | duplicates | freeze |
| personal data goes to a new processor without a contract | no agreement signed | `data-processing-agreement` first |
| service gets worse during the transition | errors, slow support | written notice, Art. 25(2)(a)(ii) |

## 7. Money

Normal fees until: [date]. Early termination penalty: [none | amount, where it was disclosed]. Double running cost: [amount]. Help from outside: [amount].
