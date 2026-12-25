# AI search: what is known and what is speculation

Load this in workflow step 7. Written in December 2026 from the vendors' own pages. Vendors rename crawlers, add new ones and change what each is for, so treat every name and rule below as an example of what to look for and open the page before repeating it:

- Google: https://developers.google.com/search/docs/appearance/ai-features and https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers
- OpenAI: https://developers.openai.com/api/docs/bots
- Anthropic: https://support.claude.com/en/articles/8896518
- Perplexity: https://docs.perplexity.ai/guides/bots

In the table, "known" means documented when this was written.

## Labels

- **Known**: the vendor documents it. The page is named.
- **Observed**: seen in the founder's own monthly check. True for those questions on that day.
- **Speculative**: repeated in the industry, plausible, not documented by a vendor we opened. May be right. Do not spend money on it and do not present it as fact.

## Claims table

| Claim | Label | Basis |
|---|---|---|
| To appear in Google's AI Overviews and AI Mode a page must be indexed and eligible to be shown in Search with a snippet | Known | Google, "AI features and your website" |
| Google needs no special files, markup or schema for its AI features | Known | same page |
| Google Search does not use llms.txt | Known | same page |
| Content does not need to be cut into small chunks, and there is no ideal length, for Google's AI features | Known | same page |
| Google's AI features issue several related searches for one question ("query fan-out"), so pages answering narrower sub-questions can be picked up | Known as a mechanism; its effect on your pages is speculative | same page |
| Meeting the requirements guarantees nothing | Known | same page |
| Search Console reports how often Google's AI responses linked to your site | Known | same page |
| A page set to `nosnippet` cannot appear in Google's AI features | Assumed: follows from the snippet requirement; the page we opened points to a separate guide on controls that we did not open | check that guide before using it |
| Blocking `OAI-SearchBot` removes the site from ChatGPT search answers | Known | OpenAI crawler page |
| Blocking `GPTBot` signals that content should not be used to train OpenAI's models, and does not affect search | Known | OpenAI crawler page ("each setting is independent") |
| If both OpenAI bots are allowed, one crawl may serve both purposes | Known | OpenAI crawler page |
| `ChatGPT-User` and `Perplexity-User` fetch a page because a user asked, and robots.txt may not apply to them | Known | OpenAI and Perplexity pages |
| A robots.txt change takes effect only after the vendor has read the file again | Known; the delay is on each vendor's page | OpenAI and Perplexity pages |
| Anthropic runs `ClaudeBot` (training), `Claude-SearchBot` (search quality) and `Claude-User` (fetch on a user's request), all honouring robots.txt, including `Crawl-delay` | Known | Anthropic help page |
| Blocking `Claude-SearchBot` or `Claude-User` may reduce visibility in Claude's answers | Known, in the vendor's own cautious wording ("may") | Anthropic help page |
| Blocking Anthropic's bots by IP address may not work reliably; use robots.txt | Known | Anthropic help page |
| Anthropic recognises a machine-readable "no AI training" preference signal; a robots.txt rule naming ClaudeBot takes priority over it | Known | Anthropic help page |
| `PerplexityBot` builds Perplexity's search results and is not used for training foundation models | Known | Perplexity crawler page |
| `Google-Extended` is a robots.txt control token with no crawler of its own | Known | Google's crawler list |
| Google has announced support for a shared machine-readable training preference signal | Known as a stated intention; check whether it is live | Google's crawler list |
| llms.txt is a proposal (Jeremy Howard, 3 September 2024), not a standard; its page names no AI vendor that has committed to reading it | Known | llmstxt.org |
| Adding llms.txt improves how assistants answer about you | Speculative | no vendor page says so; harmless to add, do not start with it |
| A consistent company description across your site and profiles gives models a stable picture | Speculative but cheap and sensible | the cookbook's advice; no vendor documents it |
| Being named on sources the assistants cite (industry portals, comparisons, directories) raises the chance of being named | Observed, when the founder's log shows the same sources recurring | the monthly check; not documented as a rule |
| Structured data, FAQ blocks, "answer first" formatting or statistics in the text raise the chance of being cited | Speculative. Answer-first writing helps human readers, so do it for them | no vendor page we opened |
| A fixed share of traffic now comes from AI assistants | Unknown for this founder until measured | their own analytics referrers |
| A tool or agency can show your "AI ranking" | Speculative. Answers vary run to run; a rank is a sample | ask how it is measured |

## The crawlers, in one table

Examples from four vendors, not a complete list. New crawlers appear without notice: the server log and the vendors' pages are the current list.

| Token | Company | Purpose | Honours robots.txt | If blocked |
|---|---|---|---|---|
| `Googlebot` | Google | Search, which includes AI Overviews and AI Mode | yes | out of Google Search |
| `Google-Extended` | Google | control token for AI training use; no separate crawler | it is a robots.txt token | read Google's page on its effect before using it; we did not open that page |
| `OAI-SearchBot` | OpenAI | ChatGPT search | yes | not shown in ChatGPT search answers |
| `GPTBot` | OpenAI | model training | yes | content should not be used for training |
| `ChatGPT-User` | OpenAI | fetch when a user asks | may not apply | |
| `OAI-AdsBot` | OpenAI | checks pages submitted as ads in ChatGPT | not stated | relevant only if you advertise there |
| `Claude-SearchBot` | Anthropic | search in Claude | yes | may reduce visibility and accuracy |
| `ClaudeBot` | Anthropic | model training | yes | future content left out of training |
| `Claude-User` | Anthropic | fetch when a user asks | yes | Claude cannot open the page for the user |
| `PerplexityBot` | Perplexity | search index | yes | may disappear from results |
| `Perplexity-User` | Perplexity | fetch when a user asks | generally not | |

Microsoft's Copilot and other assistants exist. We could not open their crawler documentation, so they are not in the table. Look up the vendor's own page before adding a name from a blog list.

## The robots.txt decision

Two separate questions.

**Search crawlers.** For a small company that wants to be found: let them in. Blocking them removes the company from the answers where customers now ask.

**Training crawlers.** A business decision, not a technical one:

| Situation | Stance | Reason |
|---|---|---|
| Marketing site, public documentation, a blog that exists to be found | allow | you want models to know the name and what the product does |
| Content is the product: paid courses, a knowledge base behind a subscription, original reporting | block training crawlers on the paid or valuable sections, allow search crawlers | protecting what you sell |
| User-generated content or customers' data on public pages | block, and ask whether those pages should be public at all | not yours to offer |
| Unsure | allow search, block training, revisit in six months | reversible either way |

Blocking a training crawler signals a preference for the future. It does not remove what was collected before, and robots.txt is a convention that only cooperative crawlers follow.

Ready-made variants are in `assets/robots-txt-examples.txt`.

**Bot protection.** The cookbook's warning: protection at the host, CDN or DNS provider can block AI crawlers without anyone deciding it, whatever robots.txt says. Perplexity's page notes that with one large provider a general bot-blocking mode cannot be bypassed with custom allow rules. Check the provider's bot settings and logs before improving any copy. `seo_check.py` cannot see this.

Copyright and text-and-data-mining reservations under EU law are a separate legal subject. This skill does not cover it: `ip-and-open-source` and a lawyer do.

## Be readable, understandable, confirmed

The cookbook's three conditions.

**Readable.** Indexed, text in the HTML without logging in or running scripts, price and scope as text, not in an image.

**Understandable.** One description, the same everywhere. Fill `assets/company-description.md`: category, reader, place, what it helps with, since when, who leads it, price, who it suits, who it is not for, site and contact. The "not for" sentence helps detailed questions match ("software for a one-person practice").

**Confirmed elsewhere.** The same name and description on LinkedIn, in directories, on partner pages. When the monthly log shows assistants leaning on one portal's comparison, write to its author with something worth adding. That is ordinary PR.

## The monthly check

1. Write ten questions a customer would ask, without the company's name, in the customer's language.
2. Ask them in ChatGPT, Claude, Perplexity and Google, with web search on, logged out or in a fresh chat so history does not colour the answer.
3. Note who is named and which sources are cited. The sources are the valuable part.
4. Improve one place: a page of your own, or a source the answers rely on.
5. Ask about your own company too. Correct a wrong price or address at the source it came from.

Answers vary from run to run. One result means nothing. Watch the direction over several months, and write "observed", with the date, next to anything you conclude.

Do not paste customers' personal data or confidential plans into the assistants while testing.

## Do not

- Hide instructions for models in white text or metadata. It is deception and easy to detect, and hidden text is against Google's spam policies.
- Invent reviews, forum posts or "independent" comparisons.
- Build a separate version of the site for bots (showing crawlers something different from visitors is cloaking under Google's policies).
- Pay for an "AI ranking" package that cannot say what will be done and how it is measured.
- Forget the human reader. Assistants quote what helps people.
