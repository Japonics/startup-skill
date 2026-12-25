Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Export specification: [service]

Working file for the contract annex (Art. 25(2)(e), (f)) and the public register (Art. 26(b)). Version [1], [date], owner [name].

## 1. How a customer gets the export

- In the product: [menu, who may do it, how long it takes, size limits]
- By interface: [endpoints, documentation, limits]
- On request: [address], answer within [2] working days
- Package: UTF-8, one folder per category, README with date, version and counters, SHA-256 list. Transfer: [encrypted link, expires after n days]
- Can be repeated: [yes, how often]

## 2. Every category

Go through the database and file storage, table by table. "Not exported" needs a reason from section 3.

| Category | Contains (tables, fields) | Exported | Format | Keys that connect it | Counter in the product | Since version |
|---|---|---|---|---|---|---|
| Account and users | [names, roles, status, no passwords] | yes | JSON | user_id | | |
| [main records] | | | CSV or JSON | | | |
| Comments and history | | | | | | |
| Uploaded files | original files with names | yes | as uploaded | file path in the record | | |
| Custom fields, tags | | | | | | |
| Settings, templates, automations | | | JSON | | | |
| API and webhook settings | [no secrets] | | JSON | | | |
| Audit log | | | | | | |
| Consents and opt-outs | with date and text version | | | | | |
| [AI: prompts, outputs, evaluation sets] | | | | | | |

For each field: name, meaning, type, unit, time zone, allowed values. Keep it as `schema.json` or a table in the README.

## 3. Not exported, complete list

| Category | Why it shows the inner working of the service | Which trade secret is at risk | Why the switch works without it |
|---|---|---|---|
| [ranking weights of the search] | | | |

"Hard to build" is not a reason. "Never asked for" is not a reason.

## 4. Known limits

- [for example automations are exported as a description, the new system must rebuild them]
- [order of import: users, then records, then files]

## 5. Test

| Date | Test customer | Result of export_check.py | Imported into | Problems | Fixed |
|---|---|---|---|---|---|
| | | | | | |

Repeat after each change of the data model and at least [twice a year].
