# Technical basics

Load this in workflow steps 2 to 4. Written in December 2026. Source for every rule: Google Search Central documentation, opened on that date, unless marked otherwise. Other search engines follow the same basics; we did not open their documentation.

## What must be true before anything else

| Check | How to confirm | If it fails |
|---|---|---|
| The page answers HTTP 200 over HTTPS | `seo_check.py` | fix hosting or redirects |
| The page does not ask to be left out | no `noindex` in the robots meta tag or the `X-Robots-Tag` header | turn off the builder's "hide from search engines" switch |
| robots.txt does not block it | `seo_check.py`, or open `/robots.txt` | remove the `Disallow` |
| The text is in the HTML | the script's word count; or view source and search for a sentence | render on the server or pre-render |
| Google has it | search `site:yourdomain.com`; URL Inspection in Search Console | wait two weeks after launch, then look for the three causes above |

Two traps:

- **noindex plus robots.txt.** Google states that if a page is blocked by robots.txt the crawler never sees the `noindex` rule, and the page can still appear in results. To remove a page from search, allow crawling and set `noindex`. Google does not support `noindex` inside robots.txt.
- **A leftover draft switch.** Site builders have a setting that hides the site while it is being built. After launch, check it is off. The cookbook lists this as a common cause of "Google cannot see us".

## Titles and descriptions

- Every page has its own `<title>`: descriptive, concise, not "Home", no repeated boilerplate, the site name at the start or end. There is no length limit in the documentation; Google shortens what does not fit.
- Google builds the title link from the `<title>`, the main visible heading, `og:title` and other prominent text. Keep the visible main heading consistent with the title.
- The meta description is sometimes used for the snippet. Write one short, specific description per page.
- Google does not use the keywords meta tag.

## What Google says does not matter

From the SEO starter guide: there is no ideal word count; keywords in the domain or path have hardly any effect; heading order does not affect ranking (it matters for accessibility); duplicate content does not bring a penalty, though it wastes crawling; E-E-A-T is not a ranking factor; the choice of top-level domain matters only for targeting a country, and then little; subdomain or subfolder is a business choice. Repeating a word unnaturally is against the spam policies.

Use this list when a founder arrives with advice from a blog.

## Canonical

Several addresses often show the same page (with and without `www`, with tracking parameters, a print version). Tell search engines which one counts.

- Strongest signal: a redirect. Then `rel="canonical"` (in the HTML head or as an HTTP header). A sitemap entry is a weak signal. They can be combined.
- Each page carries a self-referencing canonical with an absolute `https` address.
- Link internally to the canonical address.
- Do not use robots.txt or `noindex` to choose a canonical. Do not name different canonicals in different places. Do not point a canonical at a fragment (`#section`).
- Put the canonical in the HTML source. If JavaScript changes it, Google may see the wrong one.
- In a multilingual site, each language version is canonical to itself, never to the English one.

## Sitemap

- Optional and only a hint, but cheap. Most builders generate one.
- Limits: 50,000 addresses or 50 MB uncompressed per file; UTF-8; absolute addresses; list the canonical addresses you want shown.
- Google ignores `<priority>` and `<changefreq>`. It uses `<lastmod>` only if it is consistently accurate, so do not stamp today's date on everything.
- Submit in Search Console, and add a `Sitemap:` line to robots.txt. The cookbook's checklist adds Bing Webmaster Tools.

## Several languages and countries (hreflang)

Most European startups meet this within a year. Decide the structure once.

**Structure.** One domain with a folder per language (`/pl/`, `/de/`) is the simplest to run. Separate country domains (`.pl`, `.de`) signal a country more clearly and cost more to maintain: Google says the top-level domain matters only for country targeting and usually little. Whatever you pick, each language version needs its own address. Do not switch language by cookie or by the visitor's IP address on the same URL: Google notes that its crawler generally comes from the United States and should see what users see.

**Annotations.** For each page that exists in several languages, list all versions:

```html
<link rel="alternate" hreflang="pl" href="https://example.com/pl/cennik" />
<link rel="alternate" hreflang="de" href="https://example.com/de/preise" />
<link rel="alternate" hreflang="en" href="https://example.com/en/pricing" />
<link rel="alternate" hreflang="x-default" href="https://example.com/en/pricing" />
```

Rules from Google's documentation:

- Three equivalent methods: link tags in the head, HTTP headers, or the sitemap. Use one.
- Every version lists itself and all the others. The block is identical on each version.
- Links must be returned: if the Polish page points to the German one, the German one must point back. Missing return links are the most common error, and Google may then ignore the annotations.
- Full addresses including `https://`.
- The code is a language (ISO 639-1), optionally followed by a region (ISO 3166-1 alpha-2): `de`, `de-AT`, `en-GB`. A region alone is invalid.
- `x-default` marks the fallback for everyone else.
- Google does not use hreflang or the `lang` attribute to work out a page's language. It reads the text. Hreflang only says which pages are versions of each other.

Mistakes specific to Europe:

| Mistake | Why it is wrong | Write |
|---|---|---|
| `en-UK` | UK is not an ISO region code; Google ignores it | `en-GB` |
| `uk` for British English | `uk` is the language code for Ukrainian | `en-GB` |
| `be` for Belgium | `be` is Belarusian | `nl-BE`, `fr-BE` |
| `eu` or `en-EU` | not a region code | `en`, plus `x-default` |
| `de-DE` only, with customers in Austria and Switzerland | they fall to the default | `de` for all German speakers unless prices or law differ, then `de-AT`, `de-CH` as well |
| the same English text on `/de/` | not a German version | translate or do not publish |
| canonical of every version pointing to English | removes the other versions from search | self-canonical |

Region variants are worth it only when the content differs: price, currency, legal terms, delivery. Estonian and Dutch startups that publish only in English need no hreflang at all.

`seo_check.py --check-alternates` fetches each alternate and checks the return link.

**Translation quality.** A machine translation nobody read produces pages that rank for nothing and embarrass the company in front of the customers it wanted. Have a native speaker review at least the home, price and sign-up pages. The set also needs translated titles, descriptions and addresses, not only body text.

## Structured data

- JSON-LD in a script tag is the format Google recommends as easiest to maintain.
- It must describe content visible on the page. Do not mark up what the visitor cannot see.
- It can make a page eligible for richer results. It guarantees nothing, and Google states it is not required for AI features.
- Test with the Rich Results Test; check with URL Inspection that Google found it.
- Worth it for a startup: `Organization` on the home page (name, address, logo, links to official profiles), and the type that matches what the page is about where Google documents one. We did not open the per-type guides: read the guide for the type before adding it, including whether its rich result is still shown.

Minimal example to adapt:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Company",
  "url": "https://example.com/",
  "logo": "https://example.com/icon-512.png",
  "sameAs": ["https://www.linkedin.com/company/example-company"]
}
</script>
```

## Speed and Core Web Vitals

Google's targets: Largest Contentful Paint within 2.5 seconds, Interaction to Next Paint under 200 milliseconds, Cumulative Layout Shift under 0.1 (as documented when this was written: confirm at https://developers.google.com/search/docs/appearance/core-web-vitals, metrics and targets have changed before). Google describes them as aligned with what its ranking systems reward, not as a guarantee. A new site usually has too little traffic for field data in Search Console's report: measure with PageSpeed Insights and fix the obvious (huge images, many third-party scripts, layout that jumps when a banner loads). Do not spend the first quarter chasing a score.

## Favicon in results

Square, at least 8 by 8 pixels, Google recommends larger than 48 by 48, at an address that does not change, crawlable. One per hostname. Details in `brand-and-interface-copy`.

## After a rebuild or a domain change

Keep a list of old and new addresses and set permanent redirects from each old page to its new equivalent. Update internal links, canonicals, hreflang and the sitemap. Request a recrawl of the important pages in URL Inspection: Google says this can take from days to weeks and guarantees nothing.
