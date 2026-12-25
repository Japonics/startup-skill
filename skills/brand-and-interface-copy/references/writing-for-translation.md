# Writing for translation

Load this in workflow step 10. Written in December 2026. A European product meets its second language early. These rules cost nothing if followed from the first screen and a rewrite if not.

## Length

Translated text is usually longer than English, and short strings grow the most. The W3C internationalisation article "Text size in translation" reproduces IBM's guideline for average growth from English:

| English length in characters | Average growth |
|---|---|
| up to 10 | 200 to 300% |
| 11 to 20 | 180 to 200% |
| 21 to 30 | 160 to 180% |
| 31 to 50 | 140 to 160% |
| 51 to 70 | 151 to 170% |
| over 70 | 130% |

These are averages across languages, not a promise for one. The cookbook's observation is that German, Finnish and Polish labels come out longer than English ones. The article's advice: design flexible layouts, let text reflow, avoid fixed-width boxes and text fitted tightly inside graphics.

For the copy deck:

- Give every button and tab label a character budget and test the layout at twice the English length.
- Do not shorten by abbreviation: abbreviations do not translate.
- Never put text inside images.
- Check on a phone, in the longest language you support.

`scripts/copy_lint.py` estimates the translated length of button labels from this table.

## Plurals

"1 files" gives away the hurry, and the fix differs by language. The Unicode CLDR plural rules define which forms a language has. Cardinal forms for the cookbook's countries and some neighbours:

| Language | Forms | Examples of numbers per form |
|---|---|---|
| English, German, Dutch, Estonian | one, other | one: 1; other: 0, 2, 16, 100 |
| French | one, many, other | one: 0 and 1; other: 2, 17, 100; many: 1,000,000 |
| Spanish, Italian | one, many, other | one: 1; other: 0, 2, 16; many: 1,000,000 |
| Polish | one, few, many (and other for fractions) | one: 1; few: 2, 3, 4, 22, 102; many: 0, 5, 19, 100 |
| Czech | one, few, many (fractions), other | one: 1; few: 2, 3, 4; other: 0, 5, 19, 100 |
| Lithuanian | one, few, many (fractions), other | one: 1, 21, 31; few: 2 to 9, 22; other: 0, 10 to 20, 30 |
| Romanian | one, few, other | one: 1; few: 0, 2 to 19, 101; other: 20, 35, 100 |
| Slovenian | one, two, few, other | one: 1, 101; two: 2, 102; few: 3, 4, 103; other: 0, 5, 100 |
| Irish | one, two, few, many, other | one: 1; two: 2; few: 3 to 6; many: 7 to 10; other: 0, 11 and up |

Things to notice: in French zero takes the singular form. Polish "22 pliki" and "25 plików" differ. Slovenian has a form for two.

Rules:

1. Never build plurals with "(s)" or by adding a letter in code.
2. Use the plural mechanism of your i18n library (ICU MessageFormat or plural keys). One message per string, with all forms the language needs:

```text
{count, plural, one {# file selected} other {# files selected}}                       en
{count, plural, one {Wybrano # plik} few {Wybrano # pliki} many {Wybrano # plików} other {Wybrano # pliku}}   pl
```

3. Write a separate text for zero when zero is a real state: "No files selected".
4. Avoid counts where a sentence without one works: "Files selected: 3" sidesteps agreement in every language.

## Whole sentences, never pieces

Word order, case and gender change between languages. A sentence assembled from fragments breaks.

| Do not | Do |
|---|---|
| "Deleted by " + name | "Deleted by {name}" as one string |
| "You have " + n + " new " + thing | one message with placeholders and plural forms |
| the same string "Open" for a verb and an adjective | two keys: `action.open`, `status.open` |
| placeholders named `{0}`, `{1}` | named placeholders: `{customerName}`, `{date}` |

Inflection: in Polish, Czech, German or Estonian a name or noun dropped into a sentence may need a different case ending. Prefer patterns that keep the inserted word in its basic form: "Customer: {name}" over "Sent to {name}".

## Formal or informal address

English "you" hides a choice that German, French, Polish, Dutch and Estonian make visible. Decide once per language, write it in the voice sheet, and never mix.

| Language | Informal | Formal | Notes for a product |
|---|---|---|---|
| German | du | Sie | Consumer apps and startups often use du; banks, insurers, public bodies and many B2B tools use Sie. The choice signals who you think the user is |
| French | tu | vous | vous is the safe default for a product addressing adults it does not know |
| Polish | Ty | Pan / Pani | Pan/Pani is gendered and makes forms heavy. Many products use Ty, or impersonal constructions ("Zapisano zmiany") that avoid the choice |
| Dutch | je / jij | u | je is common in consumer products; u in formal sectors |
| Estonian | sina | teie | teie is the polite form for strangers |

These are observations about usage, not rules from a source we opened. The right choice depends on the customers: look at how they write to you and what the products they already use say, and ask five of them. If interview notes exist in `startup/interviews/`, read how customers address the founder.

Consequences to plan for:

- The choice affects verb forms throughout. Changing later touches every string.
- Marketing site, app, emails and support replies must agree.
- Formal address in some languages needs the person's gender or title. Do not collect gender for this purpose alone: choose wording that does not need it.
- Capitalisation conventions differ (German Sie, Polish Ty and Pan in letters). Leave them to the native reviewer.

## Gendered forms

In many European languages past tenses, adjectives and job titles reveal gender: Polish "zapisałeś" and "zapisałaś", French "connecté" and "connectée". Impersonal wording suits everyone and needs no data: "Changes saved", "Zapisano zmiany", "Modifications enregistrées".

## Dates, numbers, money

Do not write them into strings. Format with the locale: 24.12.2026 or 24/12/2026, 1 234,50 or 1.234,50 or 1,234.50, the currency before or after the amount. Say the time zone when it matters. Week starts on Monday across most of Europe.

## Context for the translator

A string alone is often ambiguous. "Book" is a verb or a noun. For each string that could be misread, add a note: where it appears, what it does, the maximum length, what the placeholder holds. Give the translator screenshots. Give them the glossary and the voice sheet.

Machine translation is a draft. Before release, a native speaker reads the sign-up path, the errors, the payment screen and the emails, on a phone.

## Checklist for the deck

- Every string with a count has plural forms noted for each target language.
- No string is built from pieces.
- Every short label has a length budget.
- Form of address per language is written at the top.
- Ambiguous strings have a context note.
- Legal texts (order button) use the national wording, not a translation of the English.
