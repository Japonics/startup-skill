# Release checklist: [app] [version]

One copy for each version. A box without a name and a date is open. Go or no go is decided by: [name].

## Weeks before (first release)

- [ ] Accounts in the company's name, identity checked, two people with access
- [ ] D-U-N-S number, name and address the same as in the register
- [ ] Paid-apps agreement, bank and tax details, if anything is sold
- [ ] EU trader status declared, public address decided
- [ ] Google test phase finished, if it applies. Feedback written down
- [ ] Lawyer: policy, privacy forms, consent and subscription screens. Name, date: [ ]
- [ ] Accountant: sale through the stores, sample report. Name, date: [ ]

## Each version, before submitting

- [ ] Current minimum levels read: target API [ ], system kit [ ], date [ ]
- [ ] `store_scan.py` run, no blockers, "likely" ones checked by hand
- [ ] New library, permission or data field? Map, policy, both forms and manifest changed too
- [ ] Purpose texts and subscription screen in every language
- [ ] Server serves the old version as well. Database change survives it
- [ ] New features have a switch on the server
- [ ] Real phones: old and new system, no network, permissions refused, largest text, screen reader
- [ ] Update from the previous version, data still there
- [ ] Purchase, restore, cancel, delete account
- [ ] Demo account works from a clean phone
- [ ] `listing_check.py` without errors, pictures show this version
- [ ] Review notes updated
- [ ] Debug symbols go to the crash tool

## Release

- [ ] Approved, not yet released. Not a Friday, two people reachable
- [ ] First version: start with [countries]
- [ ] Update: phased (Apple), [n] percent (Google)

| Step | Share | Hold until | Crash-free | Reviews and support | Decision, name |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

**Stop when:** crash-free sessions fall below [our number], log-in or payment fails for [n] people, data is seen by the wrong person. The last one is also a case for `incident-and-breach-response`.

**How to stop:** switch off on the server; pause or halt in the console; fixed build with a higher number. People who already have the version keep it.

## After

- [ ] Day 1, 3, 7: crashes, store vitals, reviews answered
- [ ] Mail from the stores read, dates in the calendar
- [ ] Decisions and lessons in `startup/decisions.md`
