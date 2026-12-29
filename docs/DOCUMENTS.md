# Contracts and other documents

Contracts are HTML templates. The facts of a deal sit in a JSON file. `scripts/document.py` puts them together and writes Markdown, and HTML, PDF or Word when somebody asks.

Why this way:

- **HTML** holds the template: it is text, an agent can change one clause and see the difference in git, and it carries what Markdown cannot: variants, clause numbers, references, drafting notes.
- **Markdown** is what the founder gets first, to read and correct. Without a data file the same command gives the blank template with every option marked.
- **PDF** is what people sign, made when the text is settled. It cannot shift between computers.
- **Word** only if the other side's lawyer wants to mark changes in it.
- **JSON** keeps the deal apart from the wording. The same data fills the order form, the agreement and its annexes, and a reviewer checks facts and wording separately.

`build.py` copies the script into every skill with `"documents": true` in `catalog/skills.json`.

## Commands

```bash
python3 scripts/document.py fields  assets/nda.html                       # what the template needs
python3 scripts/document.py start   assets/nda.html startup/contracts/acme/nda.json
python3 scripts/document.py check   assets/nda.html startup/contracts/acme/nda.json
python3 scripts/document.py render  assets/nda.html startup/contracts/acme/nda.json --out startup/contracts/acme/nda --md
python3 scripts/document.py render  assets/nda.html --out nda-blank --md   # the blank template
python3 scripts/document.py render  assets/nda.html startup/contracts/acme/nda.json --out startup/contracts/acme/nda --pdf   # when asked; --docx for Word
python3 scripts/document.py compare startup/contracts/acme/nda.html returned.docx
```

- `render` without `--final` always works and marks what is missing. The page says DRAFT until `_status.reviewed_by` and `_status.reviewed_on` name who checked it and when. Never fill these in for the founder.
- `--final` refuses while a field is empty, a decision is open or nobody is named as the reviewer.
- `--notes` keeps the drafting notes for the founder and their lawyer. Without it they are left out, so they cannot reach the other side by accident.
- `compare` reads Word files with tracked changes and also finds changes made without tracking.
- `render` takes Markdown too. Every document a skill writes as `.md` becomes a PDF with the same command; `[text in square brackets]` counts as a missing field. Use `--review none` for a document no specialist has to check.

If a clause has to be reworded for one deal, copy the template next to the JSON file and change the copy. Never edit the template inside an installed skill.

## Writing a template

`skills/b2b-contracts/assets/nda.html` is the example. A template is a plain HTML page: no styles, scripts or external files, the script refuses them.

| You write | You get |
|---|---|
| `<html lang="en">` | labels in that language: `en pl de fr nl et` |
| `<meta name="review" content="lawyer">` | who must check it: `lawyer`, `accountant`, `both`, `none`. Required, it also makes the validator look at the file |
| `{{customer.name\|full company name}}` | the value from JSON, or a marked gap with the hint |
| `<p data-if="penalty" data-label="contractual penalty">` | the element only if the value is true. Also `!key`, `key=a\|b`, `key!=a`, joined with `&` |
| `<tr data-each="vendors"><td>{{.name}}</td></tr>` | one row for each entry of a list. An empty list counts as a missing field: put a `data-if` around an optional table |
| `<section class="clause" id="fees"><h2>Fees</h2><p>...</p>` | clause 4, paragraphs 4.1, 4.2. `<p class="plain">` stays without a number |
| `<ol><li>` in a clause | (a), (b), and (i), (ii) one level down. `<ol class="plain">` gives 1., 2. for steps |
| `<section class="annex" id="sla"><h2>` | "Annex 1." on a new page |
| `clause <a data-ref="fees"></a>` | the current number of that clause, paragraph (`id` on the `<p>`) or annex. A reference to a clause that was left out is an error |
| `<aside class="note">` | a drafting note, printed only with `--notes`: why the clause is there, what the other side will say, what to fall back to |
| `<table class="signatures">`, `<span class="blank"></span>` | signature block and a line to sign on |

Rules for the content:

1. Plain sentences, one duty in each, a named party as the subject. The founder must understand the contract they sign.
2. Our own wording. No clause copied from a public template, a law firm or another company's terms.
3. A choice the founder has to make is a `data-if` with a `data-label`, never a hidden default. Explain it in a note.
4. A number that is a deal term is a field, not text. Put a usual range into the note only as a rule of thumb, and say so.
5. Mandatory law that differs between countries goes into a note or a condition such as `law=pl`, with the article.
6. Each template `x.html` has `x.example.json` beside it, with invented companies and every field filled. The validator renders it. Leave `_status` empty in it.
7. A version for another legal system is a separate file, `x.pl.html` with `x.pl.example.json`, drafted under that law and not translated. It keeps the same keys, so that one data file serves both. A key only one country needs (`pesel`, `krs`, the consent of a spouse) may exist in that version alone: put it in that version's example, and never give the same key two meanings.
8. Look at the PDF once with your own eyes before you finish.

## Signing

What a signature needs depends on the document and the country. The eIDAS regulation (EU) 910/2014, Art. 25, gives a qualified electronic signature the effect of a handwritten one and says no signature may be refused as evidence only because it is electronic. National law decides when a stricter form is needed: a transfer of copyright or of company shares often needs more than a click. The skill names the form for each document and the founder asks the lawyer. Keep the signed PDF, the record of the signing service and the JSON file together. `render` prints the SHA-256 of the PDF, so that you can show later which file was signed.

## Slides

A pitch deck is not a contract template. It is a Markdown outline in `skills/pitch-deck/assets/`; `references/deck-to-slides.md` there says how to make slides from it when the founder asks.
