# The knowledge base: structure, pages, assistants, upkeep

Written in December 2026. Load this in workflow steps 7 to 10.

## 1. The test that sets the table of contents

Ask the founder: if you vanished for two weeks, which five questions would the team ask on the first day? Those are the first pages. The rest can wait. A knowledge base is finished when the team can work without asking the founder the same thing twice, not when it is complete.

## 2. Where to keep it

| | Text files in a repository | Shared documents (a document suite or a wiki tool) |
|---|---|---|
| For | You can see who changed each sentence and when; AI assistants read them without extra tools; easy to move elsewhere | Everyone can use them at once; easy to comment and add a picture; permissions take minutes |
| Against | Non-technical people need a little practice | History and export are weaker: check that you can export everything before choosing |
| Choose when | Most of the team already works in a repository, or assistants will read it | Most of the team does not use a repository |

Pick one. Two places with the same instructions mean one of them is out of date. Whatever you pick, the account belongs to the company and at least two people can administer it (`launch-readiness`). A private account leaves with the person.

GitLab's handbook shows what a company that writes everything down looks like, and it is public. Learn the principle from it (write it down first, then announce; one source of truth; anyone can propose a change, the owner approves) and do not copy its content or its size: it is the work of thousands of people over years, and GitLab itself says a handbook is never finished and costs real effort to keep.

## 3. The skeleton

Created by `python3 scripts/kb.py init <folder>`; for shared documents, make the same structure by hand.

```text
knowledge-base/
  README.md                      home page: lists every other page, and the rules of the folder
  AGENTS.md                      instructions for AI assistants that read the folder
  how-we-work.md                 the two-page document
  decisions.md                   decision log, newest first
  not-now.md                     what we are not doing this quarter, with review dates
  company/
    what-we-do.md                what, for whom, what we refuse, this quarter's goal
    accounts-and-services.md     purpose, who pays, who has access; no passwords
    first-week.md                for the next person who joins
    what-stays-out.md            what never goes in this folder and where it lives
  customers/
    offer-and-prices.md          with valid-from dates
    common-questions.md          the five most common, with answers
  how-to/
    _template.md                 the shape of an instruction page
  updates/                       one file per week
  archive/                       outdated pages; assistants do not read it
```

Ten to fifteen pages. If the script's check reports more than forty, the base is growing faster than it is being read.

## 4. What a good page looks like

- **The title is a question or an action:** "How to refund a customer", not "Refunds".
- **Owner and checked date in the first lines.** The checker looks for `Owner:` and `Checked: YYYY-MM-DD`.
- **Steps someone can follow without asking.**
- **What the reader may decide alone,** and the exception.
- **Tested by** someone other than the author, with a date.

Made-up example:

> **How to refund a customer**
> Owner: Mateo. Checked: 2027-01-10.
> 1. Check in the payment panel that the payment arrived.
> 2. Up to €50 you refund without asking. Above that, write to Mateo.
> 3. Click "Refund" and enter the reason.
> 4. Send the customer the "Refund accepted" template.
> 5. Give the accountant the invoice number to correct.
> Exception: a customer on a yearly contract. Mateo always decides then.

Pages are quickest to write as you go. When someone asks the same thing twice, answer with a link to a new page.

## 5. Facts that expire

A price, a limit, a deadline, a legal threshold: write the value, where it comes from and the date it was checked, on the same line. "Refund limit €50 (decided 2027-01-12, decision log)". An undated fact is how an assistant, or a new colleague, repeats last year's price with full confidence.

## 6. When an AI assistant reads the knowledge base

Garry Tan, who runs Y Combinator, described at Startup School 2026 how he keeps his knowledge as a large folder of plain text files, with a page per person and project, a source on every fact, checks for contradictions, and a split between what is in active use and what is filed away. He promotes his own open-source tools in the same talk, so take it as an opinion with an interest. Three of his rules are useful to anyone and are in the `AGENTS.md` the script writes:

1. **A fact has a source and a date,** so the assistant does not repeat an old value.
2. **Contradictions are flagged, and a person settles them.** The assistant does not pick a side.
3. **Outdated pages go to an archive the assistant does not read.**

Add a fourth and fifth for a company:

4. **The assistant drafts; a person checks.** A generated instruction for a process that does not work that way in this company is worse than no page. A how-to page counts as checked only after someone has followed it step by step.
5. **The assistant sees only what it may see.** Connect it to the knowledge base folder, not to the whole drive.

`AGENTS.md` is an open convention: a Markdown file at the root of a repository that many coding assistants read for instructions, with the nearest file in the folder tree taking precedence. If the project already has one at its root, add a short section pointing to the knowledge base and its rules instead of creating a competing file. Tools that use another file name can be pointed at the same text.

**Personal data.** Pages about customers and employees are personal data under the GDPR. A page per person, as in Tan's private system, is not a pattern to copy for customers or staff. Keep to data needed for the purpose (Art. 5(1)(c)) and do not keep it longer than needed (Art. 5(1)(e)). Before any assistant is connected to such pages, or to the CRM or the support inbox, read `ai-for-founders` and check the provider's terms, where the data is processed, and whether a data processing agreement is in place (`data-processing-agreement`).

## 7. What stays out

| Never in the knowledge base | Where it lives |
|---|---|
| Passwords, API keys, recovery codes | A password manager |
| Customers' personal data, exports, support transcripts with names | The product and the CRM |
| Employment contracts, pay, performance and feedback notes, sick notes, ID scans | A restricted HR location that one or two people can open |
| Candidates' CVs and interview notes | The restricted recruitment folder, until their deletion date (`first-hire`) |
| Bank details and signed contracts | The accountant's and the legal folder |

Not everyone sees everything: pay, contracts and performance conversations need separate access. If a secret is found in the folder, deleting it is not enough. In a repository it stays in the history; change the secret and treat it as exposed.

## 8. Onboarding from it

The first-week page is the test of the whole base. A new person:

1. reads how we work and what we do;
2. gets access from the accounts page (the owner grants it; no shared passwords);
3. does one recurring job using only its how-to page, and notes every point where they had to ask;
4. fixes those points in the page, which is their first contribution.

Each question a new person asks twice becomes a page. After their first month, ask what was missing.

## 9. Upkeep

- **Run the checker** before each quarterly review: `python3 scripts/kb.py check <folder>`.
- **Quarterly review:** each owner re-reads their pages, follows one how-to, updates the checked date or moves the page to the archive. Thirty minutes.
- **Changes:** anyone may propose one; the owner approves. In a repository that is a pull request; in documents, a comment.
- **Contradictions:** flag at the top of both pages ("Disagrees with <page> on <point>"); the owner of the area settles it and logs the decision.

Track progress with the cookbook checklist:

```bash
python3 scripts/cookbook_tool.py run company-knowledge-base done=1,2,3
```

## 10. Common mistakes

- **Fifty pages in a weekend.** Nobody reads or updates them. Start with ten.
- **Generated text nobody checked.**
- **A page without an owner.** When things change, nobody fixes it.
- **Everyone sees everything.**
- **Two places.**
- **The knowledge base on a founder's private account.**
- **Writing the base instead of fixing the product.** If customers ask the same question every week, the first fix is in the product, the second is a page.
