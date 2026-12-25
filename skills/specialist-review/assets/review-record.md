# Review record

One entry for each review. The machine-readable twin is `startup/legal/reviews/review-record.json`. Nobody fills in a reviewer who did not review.

## [Document], version [number]

| | |
|---|---|
| Reviewed by | [name, profession] |
| Register and number, checked on | [register, number, date] |
| Law checked | [country] |
| Date | [YYYY-MM-DD] |
| Scope | [what was checked] |
| Not checked | [tax, other countries, annex 2] |
| File and SHA-256 of the version approved | [file], [hash] |
| Written confirmation kept at | [path] |
| Outcome | [approved / approved with changes / changes needed / rejected] |

### Comments

| # | Clause | Comment in short | Must, should, taste | Done or declined | Reason |
|---|---|---|---|---|---|
| 1 | | | | | |

### What remains

| Risk | How likely, how bad | Who accepted it, when | What would make us act |
|---|---|---|---|
| | | | |

### Finish

- [ ] the reviewer confirmed the clean final version
- [ ] a second specialist is not needed, or has answered: [name]
- [ ] the founder filled in `_status` or the line "Reviewed by"
- [ ] final PDF rendered, SHA-256: [hash]
- [ ] `review_pack.py scan` says "reviewed"
- [ ] same correction made in related documents: [list]
- [ ] next review on [date], or when [event], in the calendar of [name]
