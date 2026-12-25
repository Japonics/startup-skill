# Build and publish

Checked on 24 December 2026. Hosting prices are left out because they change: read them at the provider and say when.

## Contents

1. Using the starter
2. Building inside an existing stack
3. Performance
4. Accessibility basics
5. Open Graph and the share image
6. Forms
7. Nothing from third parties
8. Choosing where it runs
9. Before publishing: the checklist
10. After publishing

## 1. Using the starter

`assets/starter/` holds `index.html`, `styles.css`, `legal-notice.html` and `favicon.svg`. Plain HTML and CSS, no JavaScript, no build step, no external request.

1. Copy the folder to `startup/landing-page/site/`.
2. Replace every `[[placeholder]]` with the text from `copy.md`. The check fails while one is left.
3. Delete the sections the stage does not need. Renumber the margin numbers (01, 02, ...).
4. Set `lang` on `<html>` to the page's language and translate the fixed words ("Skip to content", "How it works", the navigation labels).
5. Change the six colour variables at the top of `styles.css` for light and for dark, and check contrast again (section 4).
6. Replace the wordmark and the favicon. A name set in type is a sound mark for a first page.
7. Add the product screen as WebP or AVIF with `width` and `height` set, and write an `alt` that says what the reader should notice.
8. Fill `legal-notice.html` from `legal-footer.md` and delete rows that do not apply.
9. If the action is a sign-up, paste the form from the `waitlist` skill into the closing section. The form styles are already in `styles.css`.

What the starter decides for you, and why:

- **A left-aligned column of type**, numbered sections, hairline rules. It reads like a document, loads at once and does not look like a template of cards and icons.
- **System fonts.** A serif stack for headings and the system sans for text. No font files to load or license, and no request to a font host. If the brand has a typeface, host its files on the same domain and check the licence allows web use.
- **Light and dark** from the visitor's system setting, with checked contrast in both.
- **No motion.** If any is added, the `prefers-reduced-motion` rule at the end of the stylesheet switches it off for people who asked for that.
- **No JavaScript.** The FAQ uses `<details>`, which works without it.

## 2. Building inside an existing stack

When the founder has a site or a framework, build the page there with its components, its styles and its conventions. Do not drop the starter's CSS into a project that has a design system. Read how existing pages are built first, then match it.

What must survive, whatever the stack:

| Requirement | Why |
|---|---|
| One `h1`, then `h2` for sections, in order | Screen readers and search engines read the outline |
| Landmarks: `header`, `main`, `footer`, labelled `nav` | Keyboard and screen reader users jump by them |
| The first screen is in the HTML the server sends | A page that renders only after scripts run is slow and may be empty to crawlers and link previews |
| The main image has dimensions and is not lazy-loaded | It is usually the largest element; see section 3 |
| A visible label on every form field, errors in text | WCAG 3.3.1, 3.3.2 |
| A visible focus ring on links, buttons and fields | WCAG 2.4.7 |
| `lang` on `<html>`, a real `<title>` and description per page | Section 8 of `copy.md` |
| No new third-party request | Section 7 |
| The footer with company details on every page, and the legal notice route | `legal-footer.md` |

Typical translations:

- **A component framework (React, Vue, Svelte and their site generators).** One page component, sections as plain markup; render it statically or on the server. Use the framework's image and metadata helpers. Do not add an animation library for one page.
- **A utility CSS framework.** Use its tokens for colour and spacing so the page matches the product. Keep the measure near 62 characters for body text.
- **A CMS or WordPress.** A page template with the same sections; the footer details in the global footer; no plugin that loads third-party scripts for a form or a font.
- **A no-code builder.** Write a build sheet: for each section, the block type, the text, the heading level, the alt text. Then check the published page with `page_check.py` after saving it locally, because builders add scripts and fonts by default. Turn off what can be turned off and list what cannot for `cookie-consent`.

## 3. Performance

Google's Core Web Vitals give three thresholds for a good page, each measured at the 75th percentile of visits, on phones and on desktops separately (web.dev; the thresholds are revised from time to time, so check the page):

| Measure | What it is | Good |
|---|---|---|
| Largest Contentful Paint | When the largest element of the first screen is shown | 2.5 seconds or less |
| Interaction to Next Paint | How fast the page answers a tap or a key | 200 milliseconds or less |
| Cumulative Layout Shift | How much the layout jumps while loading | 0.1 or less |

A static page with one image meets all three if a few things are right:

- The first-screen image: WebP or AVIF, no wider than it is shown at twice the pixel density, `width` and `height` set, `fetchpriority="high"`, not lazy-loaded. Images further down: `loading="lazy"`.
- No web font, or one self-hosted file with `font-display: swap`.
- One stylesheet, no script in the head.
- Nothing injected above existing content after load (banners, chat bubbles).
- Text is text, not an image of text.

A working budget for a first page: under 500 KB in total on a first visit. `page_check.py` adds up the local files and warns above that.

Measure the live page with PageSpeed Insights or the browser's Lighthouse panel on a throttled phone profile. Both send the URL to the measuring service: use them on the published page, not on a private draft.

## 4. Accessibility basics

This is the minimum for a landing page, not an audit. The `accessibility-check` skill does the full review and explains which companies the European Accessibility Act covers. The numbers below are from WCAG 2.2, level A and AA.

| Check | Criterion | How to check by hand |
|---|---|---|
| Text contrast at least 4.5:1; large text (about 24 px, or 19 px bold) at least 3:1 | 1.4.3 | A contrast checker on every text and background pair, in light and dark |
| Borders of fields, focus rings and meaningful icons at least 3:1 | 1.4.11 | Same |
| The page works at 320 CSS pixels wide without sideways scrolling | 1.4.10 | Narrow the window or use the device toolbar |
| Text can be zoomed to 200% without loss | 1.4.4 | Browser zoom |
| Everything works with the keyboard and focus is visible | 2.4.7 | Tab through the page from the top |
| Tap targets at least 24 by 24 CSS pixels, or spaced accordingly | 2.5.8 | Inspect buttons and footer links on a phone |
| Each field has a label; errors are named in text | 3.3.2, 3.3.1 | Submit the form empty |
| Email and name fields carry `autocomplete` | 1.3.5 | Read the markup |
| The page's language is set | 3.1.1 | `lang` on `<html>` |
| Images have a text alternative; decoration has `alt=""` | 1.1.1 | `page_check.py` |
| Nothing moves for more than five seconds without a way to stop it | 2.2.2 | Look |

Write `alt` text for what the image is for: "Week view with three free slots marked" rather than "screenshot".

## 5. Open Graph and the share image

When the link is pasted into a chat or a social network, these tags decide what is shown. The protocol (ogp.me) requires four:

```html
<meta property="og:title" content="...">
<meta property="og:type" content="website">
<meta property="og:image" content="https://yourcompany.eu/og.png">
<meta property="og:url" content="https://yourcompany.eu/">
```

Recommended as well: `og:description`, `og:site_name`, `og:locale` (in the form `de_DE`), `og:image:width`, `og:image:height` and `og:image:alt`.

The image: an absolute https address, commonly 1200 by 630 pixels, PNG or JPEG, with the headline in large type and the product name. Keep it on your own domain. Test by pasting the link into the messengers the customers use, after publishing; previews are cached, so a wrong first version sticks for a while.

## 6. Forms

- The sign-up form, its consent text and the handler come from the `waitlist` skill. Do not improvise them here.
- A contact form needs: a visible label per field, the fewest fields possible, a statement next to it of who receives the message and a link to the privacy policy, a confirmation page, and a real mailbox behind it.
- Prefer a plain `mailto:` link or a booking link over a form when the only goal is to start a conversation. Nothing to break, nothing stored.
- Form services and embedded schedulers are third parties: they receive the visitor's data and often load scripts. Note each one for the privacy policy and check its data processing terms.
- Send the form from a phone before publishing and every month after.

## 7. Nothing from third parties

The starter makes no request to any other host. Keep it that way unless the founder decides otherwise, because each of these sends the visitor's IP address to another company and several store something on the device, which needs consent under the ePrivacy rules:

| Often added without thinking | Do instead |
|---|---|
| Fonts loaded from a font service | System fonts, or the files hosted on your own domain |
| An embedded video player | A poster image that links to the video, or a self-hosted file |
| An analytics script with cookies | Decide in `web-analytics`; a cookieless tool or server logs are enough at the start |
| A chat widget | An email address a person answers |
| A social media pixel or share buttons | Plain links |
| A captcha from an advertising company | The trap field and time check from the `waitlist` skill |
| Icons or scripts from a public CDN | Copy the file into the site |
| A map embed | A link to the map |

`page_check.py` fails on any resource loaded from another host. If one is needed, record it in `publish.md` and hand it to `cookie-consent` and `privacy-policy` before the page goes live.

## 8. Choosing where it runs

The `hosting` tool asks two questions and names one option. Compare it with this table. No prices here on purpose: plans and limits change, so open the linked page, note what you read and on which day, and compare the total for a year.

| Tool | Choose it when | Look up on the provider's page |
|---|---|---|
| [Carrd](https://carrd.co/) | Testing an idea, a waitlist | Which plan allows your own domain and forms, and which one allows exporting the site |
| [Framer](https://www.framer.com/pricing) | A product site without a developer | The price per extra editor, and whether the free plan may be used for business |
| [Webflow](https://webflow.com/pricing) | Extensive marketing and a blog | The difference between the plan with and without the CMS, monthly against yearly |
| [WordPress.com](https://wordpress.com/pricing/) | A lot of content, several editors | Which plan restores backups. It is a service; self-hosted WordPress needs its own hosting, updates and backups |
| [Cloudflare Workers, static assets](https://developers.cloudflare.com/workers/static-assets/) | A static site run by a developer, such as the starter | How static files are billed against code that runs on the server. Its documentation advises starting new sites on Workers, not Pages |
| [Netlify](https://www.netlify.com/pricing/) | A small static site | What a deploy and traffic use up, and what happens to the site when the allowance is gone |
| [Vercel](https://vercel.com/pricing) | A Next.js application | Whether the free plan permits commercial use. A company page is commercial even if it sells nothing |

Compare the same five things everywhere: yearly total for the plan that allows your domain, price per editor, what happens at the limit, whether commercial use is allowed, and whether the site can be exported.

Also valid for the starter: any ordinary web hosting that serves static files, including the hosting many European registrars bundle with a domain. Ask where the servers are and for the data processing terms.

Points that apply everywhere:

- The account belongs to the company, at a role address, with two people who can get in. An agency is invited as a collaborator.
- Connect the company's own domain. Some tools allow it only on a paid plan.
- HTTPS on, and the address without `www` redirects to the one with it, or the reverse.
- The host processes visitors' IP addresses for the company: it goes into the privacy policy, and in France its name, address and telephone number go into the mentions légales.
- A builder usually does not give the site back. Keep the copy and images in the workspace too.
- Many prices are in dollars and exclude VAT: allow for conversion and ask the accountant how to treat VAT on a service bought from abroad.

When moving later, keep the page addresses or set up redirects, or links from search and from other sites lead nowhere.

Japonics builds custom sites and so has an interest here. While the idea is being tested, a site written from scratch almost never pays off.

## 9. Before publishing: the checklist

1. `page_check.py` reports no failure.
2. The cookbook checklist (`website` tool) has no unexplained gap.
3. The legal notice is complete and linked from every page; the privacy policy exists and is linked.
4. Every quote, logo and number has its permission or source on file.
5. Keyboard: tab from the top to the footer; the focus is always visible; the form can be sent.
6. 200% zoom and a 320-pixel-wide window: nothing cut off, no sideways scrolling.
7. Dark mode: text, links, button and image border all readable.
8. A real phone: the first screen shows headline and button without scrolling far; buttons can be hit with a thumb.
9. The form sent from a phone arrives in the company mailbox, not in spam.
10. The domain serves the page over HTTPS; the other variant redirects.
11. The share preview shows the headline and image.
12. The founder has read every sentence aloud and would say each one to a customer's face.

## 10. After publishing

- Run the five-person test (`copy.md`) and change the headline if two get it wrong.
- Post the page where the first readers are, in your own voice and within each community's rules, and write to the first people one by one. Kat Mañalac's advice for community posts: learn the rules, write like you talk, offer something useful. Paul Graham's: recruit the first users by hand.
- Watch four numbers and no more: visits, where they came from, clicks on the main button, forms sent. The `web-analytics` skill sets this up without building a consent problem.
- Put a monthly reminder in the calendar: send the form from a phone, check the footer details, reread the proof section for anything no longer true.
- Change one thing at a time. With little traffic, an A/B test proves nothing; five conversations do.
