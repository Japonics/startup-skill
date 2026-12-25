# After the review: record, change, finish

A review counts for **one version**. If the text changes, the review ends. This file shows how to keep the two together.

## Contents

1. What counts as a review
2. Working through the answer
3. The record
4. `_status` and the final PDF
5. When a document has changed
6. When to review again

## 1. What counts as a review

Counts: a named person with the right admission checked this version for this purpose and said so in writing.

Does not count: a chat with an AI tool; a friend who studied law; "looks fine" on the phone about another version; a template that a lawyer once wrote; a lawyer of the other side; a review for another country; a review of the English text when the German one is used.

## 2. Working through the answer

1. Save the answer unchanged, with date.
2. Compare the returned file with yours, also for changes nobody marked: `python3 scripts/document.py compare <ours.html> <returned.docx>`.
3. Sort each comment: **must** (before use), **should**, **taste**. If the reviewer has not sorted them, ask.
4. For each: accept, or decline with a reason in one line. The founder decides, not the agent. A declined **must** goes into `startup/decisions.md` with the risk.
5. Put the change where it belongs: facts into the JSON file, wording into the copy of the template beside it, never into an installed skill. If a **must** concerns the template itself, tell the maintainers without company details.
6. Look for the same problem in the other documents.
7. Send the clean version back once: "Is this the text you approve?" Without this step nobody has approved the final version.

## 3. The record

```bash
python3 scripts/review_pack.py record startup startup/contracts/acme/nda.json \
  --reviewer "<name>" --role "<advocate>" --registration "<register, number>" --country "<country>" \
  --date 2027-01-20 --outcome approved-with-changes \
  --scope "whole text under Estonian law; not checked: tax" \
  --changes "liability limit, clause 14" --risk "penalty clause untested in court" \
  --next-review 2028-01-20 --pack startup/legal/reviews/pack-2027-01-04.json
```

It writes to `startup/legal/reviews/review-record.json`: who, role, register number, country, date, scope, outcome, changes, remaining risks, next date, and for each file two SHA-256 values. One covers the whole file. The other leaves out the status line and `_status`, so that finishing the document does not look like a change.

- Record only what a person really did. The script refuses future dates and names of AI tools. It cannot detect a lie.
- `--pack` compares with what you sent. If files differ, it wants to know what changed, because the reviewer must have seen the last version.
- `changes-needed` and `rejected` are outcomes too. Record them.
- An example file: `assets/review-record.example.json`. A page for people: `assets/review-record.md`.
- The record contains names and professional data of the reviewers. Keep it inside the company.

A fingerprint proves that a file is the same. It does not prove who made it or when. For a dispute the signed letter or email of the reviewer counts.

## 4. `_status` and the final PDF

Only the **founder** fills this in, after the reviewer has approved this version. An agent may prepare the line and must not enter it on its own.

**Contract from an HTML template.** In the JSON file:

```json
"_status": {"reviewed_by": "<name, profession>", "reviewed_on": "2027-01-20"}
```

Then:

```bash
python3 scripts/document.py check  <template.html> startup/contracts/acme/nda.json
python3 scripts/document.py render <template.html> startup/contracts/acme/nda.json --out startup/contracts/acme/nda --pdf --final
python3 scripts/review_pack.py scan startup --only acme
```

`--final` refuses while a gap or a decision is open or nobody is named. The mark DRAFT disappears. The last command must say **reviewed** and not **changed after review**. Note the SHA-256 of the final PDF in the record page: this is the file people sign.

If the document needs two specialists, do not fill in `_status` after the first one.

**Markdown document.** Replace the line that starts with "Status: draft" by `Reviewed by: <name, profession>, on <date>. Scope: <scope>`. The scan accepts that. Then render or publish. Remove the line from the public version if you like, and keep the internal copy with it.

**After signing.** Keep signed PDF, proof of signature, JSON, template copy and record in one folder.

## 5. When a document has changed

`scan` reports "changed after review". Then:

| Change | What to do |
|---|---|
| typing error, address | correct, write one line why no review is needed, record it with the reviewer's short confirmation by email |
| number that is a deal term (price, period) inside a range the reviewer approved | same |
| limit of liability, law, term, data, new party | send the changed clause back |
| new product function, new country, new kind of customer | new review of that part |
| new template version after an update of the skills | `document.py compare` old against new, then decide |

Take the document out of use until this is clear if it is in rank 1 of `priority-order.md`.

"Marked reviewed, no record" means that someone filled in a name and nobody can say which version was checked. Ask the person named. If they do not confirm, set the status back to draft.

## 6. When to review again

By date: consumer terms, privacy and AI documents at least once a year; standard contracts when used for a year or when a buyer's lawyer rejects the same clause twice. These intervals are a rule of thumb.

By event, whichever comes first: a new law starts to apply; a new country; consumers in addition to businesses; new investor; first employee in another country; the agent gets new actions; a dispute about the document; the reviewer named an event.

Put the date into the calendar of a person, not only into the file. `scan` shows "review due".
