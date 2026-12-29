---
name: seo-and-ai-search
description: Produces a 90-day search plan for a new startup site and a plan for being found in AI answers (ChatGPT, Claude, Perplexity, Google AI Overviews). Covers technical basics (indexability, robots.txt, sitemap, canonical, hreflang for multilingual European sites, structured data, Core Web Vitals), search intent and the first ten pages, honest links, a monthly Search Console review, and for AI search a table of what vendors document versus speculation, a robots.txt decision for the named AI crawlers and a monthly answer check. Ships a script that checks a URL's robots.txt, sitemap, title, canonical, hreflang and structured data. Use when a founder asks "how do I get on Google", "why is my site not indexed", "do I need llms.txt", "how do I show up in ChatGPT", "should I block GPTBot", "hreflang for Polish and German", or "is an SEO agency worth it". Not for choosing the marketing channel, use `marketing-channel`. Not for the headline, use `landing-page`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# SEO and AI search

The founder leaves with a verdict on whether search is worth their time this quarter, a site that search engines and AI crawlers can read, a list of the first ten pages to write taken from real customer questions, a 90-day plan with a monthly review, and a short, honest account of what is known about AI answers. This skill does not promise rankings or citations, does not sell tricks, and marks every AI search claim as known or speculative.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/search/`, `startup/positioning/`, `startup/interviews/` (customer questions in their own words are the raw material), `startup/landing-page/`, `startup/marketing/` and `startup/analytics/`.

You need these facts. Ask only for the missing ones:

1. **The site.** Its address, how it is built, and whether it is live. Languages and countries it serves now and within a year.
2. **What customers ask.** Do people already search for what the company does, in words the founder can name? Any list of real questions from emails, calls or interviews.
3. **How customers arrive today.** Conversations, referrals, ads, nothing yet.
4. **Time.** Hours per week the founder can give to writing for the next three months.
5. **Content as product.** Does the company sell content itself (courses, a paid knowledge base, a publication)? This decides the stance on AI training crawlers.

Crawler names and rules change. Open the vendors' crawler pages listed in `references/ai-search-known-and-speculative.md` before you repeat a name or write one into robots.txt, and say which page you read and when. No list of AI crawlers is complete.

## Workflow

1. **Decide whether search belongs in this quarter.** Search fits when people already look for the thing by a name and the founder will stay with the subject. It does not fit when nobody has a word for the product yet, or when the founder has no customers and no hours: then direct contact brings the first customers sooner, as the cookbook says and as Paul Graham argues in "Do Things that Don't Scale". Say which case this is, first. If search does not fit, do steps 2 and 3 anyway (they take an afternoon and prevent self-inflicted damage), skip the content plan, and hand over to `first-customers`. Done when the verdict and its reason are written.

2. **Check that the site can be read.** Run `scripts/seo_check.py` on the home page and one inner page. Load `references/technical-basics.md` to interpret each finding: a `noindex` left on from the builder, a robots.txt that blocks everything, text that exists only after JavaScript runs, a missing or wrong canonical, broken hreflang. Read the script's "did NOT check" list to the founder: indexing itself is confirmed with a `site:` search and in Search Console. Done when every problem has a fix and an owner.

3. **Set up measurement.** Search Console verified with a company account, sitemap submitted there and in Bing Webmaster Tools, two people with access. Nothing else is needed to measure search. Done when the founder confirms the property shows data or "processing".

4. **Multilingual and multi-country structure, if it applies.** Load the hreflang section of `references/technical-basics.md`. Decide the URL structure for languages, write the hreflang set for one page as a model, and check it with `seo_check.py --check-alternates`. The mistakes that matter in Europe: `en-UK` for `en-GB`, `uk` used for the United Kingdom when it means Ukrainian, a region without a language, missing return links, and machine-translated pages nobody reviewed. Done when one page's annotations pass and the pattern is written down.

5. **Build the question list and pick the first ten pages.** Load `references/intent-and-first-pages.md`. Collect twenty questions customers really asked. Sort them by closeness to a purchase. For each candidate, look at what the search results show today to learn what kind of page is wanted. Choose ten pages at most: what it is and for whom, the price, then answers to buying questions, comparisons and problems. Reject general-knowledge topics however many searches they have. For each page write the question, the intent, the working title, the one thing only this company can add, and the next step it ends with. Done when the list is in the plan and the founder agrees with the order.

6. **Plan honest links.** Load `references/links-and-measurement.md`. List five real places that could link to the site for a real reason: a partner, a customer, a chamber or association, a startup programme, an industry directory. Write the one-line ask for each. State what is off the table and why: bought links, link exchanges and mass-produced pages fall under Google's spam policies. Done when five named targets exist.

7. **AI search: readable, understandable, confirmed elsewhere.** Load `references/ai-search-known-and-speculative.md`.
   - Run the cookbook scorecard on the page with the product description or price.
   - Decide the robots.txt stance for each named crawler with the founder: search crawlers in, training crawlers a separate business decision. Use `assets/robots-txt-examples.txt`. Warn that bot protection at the host or CDN can block crawlers without touching robots.txt.
   - Write the company description from `assets/company-description.md`, including the "not for" sentence, and list every profile where it must match.
   - Set up the monthly answer check in `assets/ai-visibility-log.md`: ten customer questions without the company's name, four assistants, who is named, which sources are cited.
   - Every claim you pass on carries its label from the reference: known (the vendor documents it), observed (seen in the founder's own checks), speculative. If the founder asks about a tactic that is not in the reference, say it is unverified and that this skill will not recommend it as fact.
   Done when the stance, the description and the first log entry exist.

8. **Write the 90-day plan.** Fill `assets/search-plan.md`: weeks 1, 2 to 6, 7 to 13, as in the cookbook checklist, with the founder's pages and dates. Run the checklist tool to show where they stand today. Set the monthly review: impressions without clicks mean the title needs work; a query with no page of its own is the next page. End with the written decision due in week 13: will search be the main channel next quarter, yes or no, judged on enquiries, not on impressions.

9. **Record.** Append to `startup/decisions.md`: the verdict on search, the crawler stance and why, the review date. Tell the founder what to expect: Google says changes show up in anything from hours to months and that some changes do nothing.

### Stop and say so

Tell the founder plainly, before doing more work, when one of these is true:

- **Nobody searches for this yet.** A new category needs conversations, not articles. Do the basics and hand over.
- **No customers and no hours.** Search pays back in months. This quarter belongs to direct contact.
- **The content exists only after JavaScript runs.** Writing more pages is wasted until the text is in the HTML.
- **An agency offer rests on guarantees, link packages or an "AI ranking".** Say what the documentation supports and what it does not.
- **The plan is mass-produced pages or hidden text.** Refuse, name the spam policy, offer the ten pages.
- **The founder asks for a number.** No honest forecast of traffic or citations exists for a new site.

## Tools

Run from this skill's folder.

```bash
# Technical check of one URL. Requests go only to the site named.
python3 scripts/seo_check.py https://founder-site.example/
python3 scripts/seo_check.py https://founder-site.example/pl/cennik --check-alternates
python3 scripts/seo_check.py https://founder-site.example/ --json > search-check.json
# Add a crawler name the vendor documents today and the built-in examples lack
python3 scripts/seo_check.py https://founder-site.example/ --crawler ExampleBot

# Cookbook checklist: the 90-day plan (tool id: seo-first-90-days). Pass the numbers of finished items.
python3 scripts/cookbook_tool.py show seo-first-90-days
python3 scripts/cookbook_tool.py run seo-first-90-days done=1,2,4

# Cookbook scorecard: can AI quote you (tool id: visibility-in-ai-search). Eight answers: y, p or n.
python3 scripts/cookbook_tool.py show visibility-in-ai-search
python3 scripts/cookbook_tool.py run visibility-in-ai-search answers=y,p,n,y,n,p,y,n
```

`seo_check.py` reads raw HTML. It does not run JavaScript, measure speed, or see rankings. If Python is not available, read `tools/seo-first-90-days.json` and `tools/visibility-in-ai-search.json` and go through them by hand, and check the page source, `/robots.txt` and `/sitemap.xml` in a browser.

## Output

Write to `startup/search/`:

- `search-plan.md` from `assets/search-plan.md`: verdict; technical findings and fixes; language structure; question list; the first ten pages; link targets; AI search stance; the 90-day calendar; review routine; the week-13 decision.
- `technical-check.md`: the script's findings per URL with fixes and owners.
- `company-description.md` from `assets/company-description.md`, with the list of profiles to update.
- `robots.txt` draft, if a change is needed, with a comment line for each choice.
- `ai-visibility-log.md` from `assets/ai-visibility-log.md`.

## Quality bar

- Does the plan open with a verdict on whether search is worth the founder's time now?
- Is every topic on the page list traceable to a question a customer asked?
- Are there ten pages or fewer, with the price page and the "what it is" page among them?
- Is each AI search statement labelled known, observed or speculative, with the vendor page for the known ones?
- Are crawler names taken from the reference and dated?
- Is there no promise of a position, a traffic number or a citation?
- Is nothing recommended that Google's spam policies forbid?
- For a multilingual site: does one page have a complete, reciprocal hreflang set with valid codes?
- Is there a dated decision point in week 13?

## When to bring in a specialist

- **A one-off technical review by an SEO professional** when the site is a JavaScript application whose content does not appear in raw HTML, when a redesign or domain move will change many addresses, or when traffic fell sharply after a change. Pay for a review and a list of fixes, not a yearly contract. Bring: Search Console access, the script's output, the list of old and new addresses.
- **A translator or native reviewer** before publishing pages in a language nobody on the team writes well.
- **A lawyer** before relying on robots.txt as a reservation of rights against text and data mining, and if the founder wants to publish comparisons naming competitors, customer reviews or testimonials: comparative advertising and consumer review rules apply and differ by country. This skill does not cover them.
- Walk away from anyone who guarantees first place, sells link packages or an "AI ranking" package without saying what they will do and how the result is measured.

Japonics builds software for startups and so has an interest in founders rebuilding sites. Nothing in this skill requires a rebuild unless the content cannot be read without JavaScript.

## Related skills

- `marketing-channel`: whether search or something else gets the quarter.
- `first-customers`: direct contact, which usually comes before search.
- `landing-page`: the page's promise, headline and structure.
- `positioning`: the category and the words the description is built from.
- `customer-interviews`: where the question list comes from.
- `web-analytics`: what happens after the click.
- `honest-marketing`: comparisons, reviews and claims on the pages you write.
- `accessibility-check`: titles, headings, alt text and language help both.
- `domain-and-email`: domain choices for several countries.

## Sources

Built on two Japonics Startup Cookbook articles: [SEO for the first 90 days](https://japonics.io/startups/cookbook/seo-first-90-days) and [Visibility in AI search](https://japonics.io/startups/cookbook/visibility-in-ai-search). The human versions have the same checklist and scorecard in the browser.

Search: Google Search Central documentation (starter guide, title links, canonicals, localized versions, sitemaps, noindex, structured data, Core Web Vitals, spam policies, AI features). AI crawlers: the crawler pages of OpenAI, Anthropic and Perplexity, and Google's crawler list. Method on when not to do SEO: Paul Graham, "Do Things that Don't Scale". Y Combinator's library has growth talks that mention search; their pages did not load their text for us, so they are not used.

The full list is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing, with dates).
