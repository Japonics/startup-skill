---
name: honest-marketing
description: Produces a claims register for a startup's website and ads (every claim, number, logo, review, badge, comparison and discount with its proof, date, owner and a keep, fix or remove decision) and the corrected wording, plus a testimonial permission form and a review policy text. Use when a founder asks "check the claims on our site", "can we write number one or GDPR certified", "how do we get testimonials", "can we use customer logos", "write some reviews for the launch", "is our Black Friday discount legal", "can we compare ourselves with a competitor", "is a countdown timer allowed", "how do we label influencer posts", or before a site or campaign goes live. Covers reviews, promises, AI claims, statistics, price reductions, free trials, urgency, dark patterns, ad labels, green and health claims in the EU and UK. Not for writing the page (use `landing-page`), planning a fake-door test (use `idea-validation`), consent boxes (use `consent-and-forms`) or a full launch check (use `launch-compliance-check`).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Honest marketing

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with one register of everything the company claims in public, the proof behind each line, and new wording for whatever cannot be proved. This skill does not write reviews, testimonials, customer names, numbers or urgency that are not real, and it does not certify a page as lawful.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read `startup/brief.md`, `startup/positioning/`, `startup/landing-page/`, `startup/validation/` and `startup/legal/claims/` if they exist. Company name, countries, stage and permitted quotes may already be there.

Ask only what is missing, five questions at most:

1. Where are the claims: site address or files, app store texts, ads, social profiles, sales deck?
2. Who buys, consumers, companies or both, and in which countries?
3. How many paying customers and active users are there today, and where is that counted?
4. Which reviews, quotes and logos are shown, who gave them, what did they get in return, and is there a written permission?
5. Is anything on sale, on trial, or limited in time or number?

If the founder asks for invented reviews, users or logos, go to step 3 and say no before doing anything else.

## Workflow

### 1. Collect every claim

Run the scanner on the files or on the founder's own public page (see Tools). It lists what matches known patterns in English, Polish, German, French, Dutch and Estonian. Then read every page yourself, because the scanner does not see text in images, videos, PDFs and ads, and does not notice a false statement written in plain words.

A claim is anything a reader could rely on: words, numbers, stars, logos, badges, screenshots, "as seen in", a crossed-out price, a timer, a founder's job title, an office address. Include the structured data sent to search engines and the text of ads and app stores.

Copy each into `startup/legal/claims/claims-register.md` (from `assets/claims-register.md`), word for word, with the place. One row per claim.

Done when: every page and channel from question 1 is listed as read, and every scanner line is either a row or ruled out with a reason.

### 2. Ask for the proof

Load `references/claims-and-proof.md`. For each row write what would prove it, what the founder actually has, the date of that proof, and who keeps it true. A regulator or a court can ask the company to produce evidence and may treat the claim as inaccurate if it cannot (Directive 2005/29/EC Art. 12 for consumers, Directive 2006/114/EC Art. 7 between companies). So the proof has to exist before the claim is published.

Then decide:

- **Keep:** true, proved, dated, and understood by the reader the way the proof supports it.
- **Fix:** there is a true version. Write it now, using `assets/wording-swaps.md`.
- **Remove:** no proof, or the true version says nothing useful.

Mark each as known, assumed or unknown. "The founder says so" is assumed until you have seen the record.

Done when: no row is without a decision, and every "keep" has a proof someone could open.

### 3. Reviews, testimonials and logos

Load `references/reviews-and-testimonials.md`. Check each against four questions: is it a real person or company, did they use the product, are these their words, and did they agree to this use? If one answer is no, it comes down today.

Never write a review or testimonial for a customer to sign, never translate silently, never let an AI model produce one, and never let founders, staff, friends or investors pose as customers. If the founder asks for that, refuse in the first sentence, say that false consumer reviews are on the EU list of practices that are always unfair (Directive 2005/29/EC Annex I no. 23c; in the UK, Digital Markets, Competition and Consumers Act 2024, Schedule 20 paragraph 13), and offer the honest route: the message asking real users for a quote, the permission form, and a page that states the stage instead.

If the site shows consumer reviews, write the review policy from `assets/review-policy.md` and link it next to the reviews. It must describe what the company really does.

Done when: every quote and logo has a permission on file or is off the page, and the review policy matches the practice.

### 4. Prices, urgency and design

Load `references/prices-urgency-and-design.md`. Check crossed-out prices and percentages, "free" and trials, timers and stock messages, fees that appear late, and the paths for refusing, cancelling and unsubscribing. Walk through sign-up and cancellation yourself or ask the founder for screenshots of both.

If the page has a fake door, users must not be deceived: the next screen says at once that the product is not available yet, and no card data is taken. `idea-validation` owns the rules and the texts.

Done when: every price reduction has its reference price and its history, every time limit really ends, and leaving is as easy as joining.

### 5. Ads, images, green and health claims

Load `references/ads-images-and-special-claims.md` if there are paid posts, affiliates, founder posts about the product, AI-generated pictures or voices, environmental words, or anything about health. A health claim stops here: send it to `regulated-product-check` before rewriting it.

Done when: every paid or interested message is labelled, every generated realistic person or scene is disclosed or replaced, and every green or health claim is backed, sent to a specialist or removed.

### 6. Check who is behind the site

The company details on the site have to be true and complete: registered name, address, email, register number, VAT number where it applies (Directive 2000/31/EC Art. 5(1), plus national additions). No "offices in Berlin and London" for a mail address, no "team of 20" with two founders, no invented team members. The country lists are in the `landing-page` skill.

Done when: each detail matches the register extract, or is a marked gap.

### 7. Apply the country layer

Load `references/law-by-country.md` for each country of question 2. Open each article a keep, fix or remove decision depends on, there or through `references/official-sources.md`, and note page and day in the register. Note the authority, how it can act, who else can (competitors, associations, consumers), the self-regulation body, and what differs, such as how far the price reduction rule reaches. For companies as customers read its section on B2B: fewer rules, not none.

Done when: the register names the countries checked and lists what a lawyer has to confirm for each.

### 8. Correct, hand over and keep it true

Write `corrections.md`: old text, new text, place, who changes it. If you can edit the files, make the changes the founder approves and run the scanner again. Sort by risk: invented or unproved reviews and approvals first, then prices and urgency, then health and green claims, then superlatives and numbers.

Tell the founder plainly: what must come down today, what changed, what is still unproved, and that a lawyer in the target country has to review the register and the new texts before they are published. Give each "keep" row a review date: a number of users, a comparison or a "number one" goes stale fastest.

Done when: both files are saved, the decision is in `startup/decisions.md`, and the founder knows who updates the register when the site changes.

## Tools

Run from this skill's folder.

```bash
# Lists sentences and elements to check. Offline for files; --url makes one GET request per page.
python3 scripts/claims_scan.py --help
python3 scripts/claims_scan.py /path/to/site
python3 scripts/claims_scan.py /path/to/index.html /path/to/ads.txt --lang de
python3 scripts/claims_scan.py --url https://example.eu --url https://example.eu/pricing --format json
python3 scripts/claims_scan.py /path/to/site --kind review --kind rating --kind price-reduction

# Cookbook builder: what a competitor's page shows as proof, and what you take from it
python3 scripts/cookbook_tool.py run startup-websites-taken-apart site="..." date="..." headline="..." reader="..." button="..." proof="..." missing="..." take="..."
```

Permission to publish a quote, photo or logo, one file for each person, in their language:

```bash
python3 scripts/document.py start assets/testimonial-permission.html startup/legal/claims/permissions/<person>.json     # empty data file with every field
python3 scripts/document.py check assets/testimonial-permission.html startup/legal/claims/permissions/<person>.json     # what is missing
python3 scripts/document.py render assets/testimonial-permission.html startup/legal/claims/permissions/<person>.json --out startup/legal/claims/permissions/<person> --md
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

For a person in Poland, use the Polish form `assets/testimonial-permission.pl.html` in all three commands: `python3 scripts/document.py render assets/testimonial-permission.pl.html startup/legal/claims/permissions/<person>.json --out startup/legal/claims/permissions/<person> --md`. It adds `image` (photo, video or voice, with a separate signature) and the data protection notice. Dates are written out (`20 grudnia 2026 roku`), so that a sentence does not end with two full stops.

Decisions: is there a reward, is a company name or logo shown. The filled example next to the template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side. Never write or improve the quote: the person's own words go in.

The scanner says "check this" and never "illegal" or "fine". A page with no findings can still be dishonest, and most findings on an honest page end as "keep". Use `--url` only for the founder's own pages. The `selling-to-consumers` calculator also ships with this skill; refunds belong to `returns-and-refunds`.

If Python is not available, go through the kinds of claims in `references/claims-and-proof.md` page by page and read `tools/<id>.json` by hand.

## Output

Write to `startup/legal/claims/`:

| File | What it holds |
|---|---|
| `claims-register.md` | Every claim: exact text, place, kind, proof, date of proof, owner, known / assumed / unknown, keep / fix / remove, review date. Countries checked, questions for the lawyer |
| `corrections.md` | Old and new wording, place, who changes it, done or not |
| `permissions/<person>.json`, `.html`, `.pdf` | One filled permission form per person or company quoted or shown, from `assets/testimonial-permission.html`. Personal data: keep it out of public repositories |
| `review-policy.md` | The text for the site on how reviews are collected and checked. Only if reviews are shown |

Append to `startup/decisions.md`: what was removed, what stays on whose responsibility.

## Quality bar

- Is every number, logo, quote, badge, comparison and crossed-out price on the site and in the ads a row in the register?
- Does every "keep" row name proof that exists, its date and an owner?
- Is every review and testimonial from a real person who used the product, in their own words, with permission, and with any reward stated next to it?
- Did you refuse to write or improve invented reviews, and give the honest route in the same reply?
- Does each corrected sentence say something the founder can prove, without a new claim slipping in?
- Do price reductions, free offers and time limits match what really happens?
- Is there a country line for each market, with the UK treated separately from the EU?
- Does each legal point in the register carry the page and the day it was read, or the word "unchecked"?
- Is a B2B-only company told which rules still apply?
- Did you say that a lawyer has to review the result, and avoid calling the page compliant?

## When to bring in a specialist

**A lawyer for advertising or unfair competition law in the target country**, before publishing:

- a comparison that names or shows a competitor, or "number one", "the best", "the only";
- a price reduction campaign in several countries;
- an environmental claim, a sustainability label, or any claim about safety, certification or legal compliance;
- a contest, a prize draw, an ambassador or affiliate programme;
- advertising to children, or in health, finance, gambling or alcohol;
- at once, when a warning letter, a request for evidence or a question from an authority arrives. Do not sign a declaration or reply before the lawyer has read it.

Bring: the claims register, screenshots with dates, the proof files, the list of countries, and any letter received.

**A regulatory specialist** for health, medical, food supplement or financial claims: start with `regulated-product-check`.

## Related skills

- `launch-compliance-check`: the go or no-go over the whole site, which uses this register.
- `landing-page`, `brand-and-interface-copy`: writing the page and the interface text.
- `positioning`: finding a true difference worth claiming.
- `idea-validation`: fake doors and pre-orders as fair tests.
- `consent-and-forms`: consent wording for forms, including a form that collects quotes.
- `returns-and-refunds`, `terms-of-service`: what a "money back" or "cancel any time" promise has to match.
- `marketing-channel`: labelling and email rules during a campaign.
- `ai-act-check`: duties for AI features and generated content.
- `regulated-product-check`: health, finance and other regulated claims.
- `legal-docs-audit`: whether the documents and the site say the same.
- `app-store-launch`: store listing, screenshots and rating prompts.
- `security-questionnaire`: claims about security, with evidence.
- `ai-agent-liability`: who answers for what an AI agent does or says.

## Sources

Built on two articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook): [Selling to consumers](https://japonics.io/startups/cookbook/selling-to-consumers) and [Startup websites taken apart](https://japonics.io/startups/cookbook/startup-websites-taken-apart).

Law read on EUR-Lex and in national collections: Directive 2005/29/EC as amended up to Directive (EU) 2024/825, Directive 2006/114/EC, Directive 98/6/EC, Directive 2000/31/EC, Regulation (EU) 2022/2065, Regulation (EU) 2024/1689, the Commission's guidance on unfair practices and on price reductions, the German UWG and PAngV, the Polish acts on unfair practices and unfair competition, the UK's Digital Markets, Competition and Consumers Act 2024, and pages of UOKiK, ACM, TTJA, CMA and ASA. The full list with notes is in `references/sources.md`.
