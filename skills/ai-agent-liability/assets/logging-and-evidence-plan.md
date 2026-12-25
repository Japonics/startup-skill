Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Logging and evidence plan: [product]

Owner: [name]. Date: [date]. Next test: [date].

## 1. What we record for each action

| Field | Recorded | Where | Full content or hash | Kept for |
|---|---|---|---|---|
| time with zone | [yes / no] | [system] | full | [period] |
| customer and user ID | | | full | |
| instruction | | | [full / hash after N days] | |
| model, version; prompt, rule and tool versions | | | full | |
| source that led to the action | | | [link] | |
| result of the policy check | | | full | |
| preview shown | | | | |
| approval: who, when, or standing rule | | | full | |
| content sent, recipient | | | | |
| answer of the other system | | | | |
| undo or repair | | | full | |

## 2. How we keep it trustworthy

- [ ] The agent can add entries and cannot change or delete them
- [ ] Protection against later change: [write-once store / daily hash, kept at ...]
- [ ] Clock: [source]
- [ ] Readers: [roles]. Reading is logged
- [ ] No passwords, keys, card data. Checked on [date]
- [ ] Export tested on [date], readable by a person who does not program

## 3. Periods and reasons

| Data | Period | Reason | Agreed with the lawyer |
|---|---|---|---|
| full content | [days] | [support, disputes] | [no / date] |
| facts of the action | [months or years] | [limitation of claims under [law]] | [no / date] |
| security events | [months] | [investigation] | [no / date] |

Named in: [ ] record of processing [ ] privacy notice [ ] processing agreement [ ] deletion job

## 4. Records beside the log

| Record | Where | Last updated |
|---|---|---|
| action map, each version with date | [path] | [date] |
| test report per release | [path] | [date] |
| model and prompt change list | [path] | [date] |
| supplier terms as read, with date | [path] | [date] |
| complaints and their outcome | [path] | [date] |
| decision to accept a risk, who and why | `startup/decisions.md` | [date] |

## 5. If a claim or a serious error arrives

1. [name] freezes entries of [customer, period] and stops their deletion.
2. [name] exports them, stores the SHA-256 of the export, notes date and place.
3. Lawyer [name] and insurer [policy number, reporting address, deadline in the policy] are told before anyone writes about guilt.
4. The freeze ends when [name] says so in writing.

## 6. Drill

On [date] we took one action from last month and tried to explain it to an outsider from the records alone. Result: [worked / missing: ...].
