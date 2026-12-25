# Security review: [skill name]

| | |
|---|---|
| Skill, version or commit | |
| Where it came from (address) | |
| Author, and how the identity was confirmed outside the download page | |
| Licence, and whether it allows business use | |
| Reviewed by, date | |
| Where it would run, and what the agent can reach there | [conversation only / sandbox with network / my computer / email, drive, CRM] |
| Data it would see | [none / company documents / customers' personal data] |

## Scan

Command: `python3 scripts/vet_skill.py <folder>` on [date].

| | |
|---|---|
| Format | [valid / errors: ...] |
| Files | [n text, n scripts, n other] |
| Hosts named | [list] |
| Lines to read first | [n] |
| Lines to review | [n] |

## Lines to read first

| File and line | What it says | Expected for this skill's purpose | Why |
|---|---|---|---|
| | | yes / no | |

## Files read by a person

| File | Read by | What it does, in one sentence |
|---|---|---|
| SKILL.md | | |
| | | |

Scripts nobody could read: [none / list]. A script nobody could read means "do not install".

## Scorecard

Tool `using-cookbook-skills`, answers y, p or n. "Not checked" is n.

| No | Question | Answer |
|---|---|---|
| 1 | I know who the author is and can confirm it outside the download page | |
| 2 | I have read SKILL.md from beginning to end | |
| 3 | I understand what every script in the folder does | |
| 4 | The skill does not connect to addresses I do not recognise | |
| 5 | It does not ask for passwords, keys or full access to my disk or email | |
| 6 | The permissions match the task | |
| 7 | The licence allows business use | |
| 8 | The first trial will use made-up data | |

Tool result: [paste].

## Verdict

[Install / install with limits / do not install], because [one or two sentences].

Limits, if any: [where it may run, which data it may see, approvals that stay on].

Review again: [at every update, and on date].

This review is a reading of the files by the people named above. It is not a security audit and not a guarantee.
