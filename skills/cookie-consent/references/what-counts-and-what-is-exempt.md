# What counts, and what is exempt

The cookbook article this rests on has not yet been reviewed by a lawyer. Classification of a single entry is a legal judgement: the tables below give the usual view and the reason, not a ruling for the founder's site.

## Contents

1. The rule in one paragraph
2. When the rule applies: three tests
3. Techniques that are covered even though they are not cookies
4. The two exemptions
5. Classification table for common entries
6. Two layers of law: device and data
7. Worked example (made up)

## 1. The rule in one paragraph

Directive 2002/58/EC, Art. 5(3): storing information on a user's device, or reading information already stored there, is allowed only after the user has been given clear information about the purposes and has consented. Two cases need no consent: storage or access whose sole purpose is to carry out a transmission over a network, and storage or access that is strictly necessary to provide a service the user explicitly asked for. Each country wrote this into its own law, so the provision you cite is national (see `law-by-country.md`). What valid consent looks like comes from the GDPR: Art. 4(11) and Art. 7.

The legal basis for the storing or reading can never be "legitimate interest". The authorities' taskforce confirmed this (EDPB Cookie Banner Taskforce report, paragraph 24). It also noted that if consent was needed and was not validly obtained, the processing that follows cannot be lawful under the GDPR either.

## 2. When the rule applies: three tests

The European Data Protection Board set these out in [Guidelines 2/2023](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-22023-technical-scope-art-53-eprivacy-directive_en) (version 2.0). All three must be met.

| Test | Meaning | Note |
|---|---|---|
| A. Information | Any information, personal or not | The rule protects the device, so "we store nothing personal" does not take an entry out of scope |
| B. Terminal equipment on a public network | A phone, laptop, browser, smart device connected directly or through another device | An app on a phone counts as much as a website |
| C. Storage or gaining access | The site, or a script it loads, causes information to be written on the device or sent back from it | Short-lived storage counts too; so does a script instructing the browser to send an identifier |

That an operation is in scope does not mean consent is needed. It means one of the two exemptions has to apply, or consent has to be collected (Guidelines 2/2023, paragraph 56).

## 3. Techniques that are covered even though they are not cookies

From Guidelines 2/2023, section 3. Use this list when a founder or vendor says "we do not use cookies".

- **localStorage, sessionStorage, IndexedDB, cache identifiers.** Storage on the device. Same rule as a cookie.
- **Tracking pixels and tracking links, in pages and in emails.** A pixel or a tagged link makes the device send back an identifier. The guidelines treat that as gaining access (paragraphs 47 to 51). Open-tracking in a newsletter is covered.
- **Fingerprinting.** Reading device features to tell visitors apart is access to information on the device.
- **Scripts that process locally and report.** If client-side code computes something and sends it to a server, the sending is access (paragraphs 52 and 53).
- **IP address only.** In scope where the address originates from the user's device, which the guidelines say is the case for a static address from a home router and for IPv6. Unless the operator can make sure it does not, it has to treat the rule as applying (paragraphs 54 and 55). This is the passage vendors of "cookieless" analytics and their critics argue over. Do not settle it for the founder: mark it "unknown, lawyer to confirm" where a tool relies on IP and user agent.
- **Connected devices.** A device that caches readings and reports them later is covered (paragraphs 57 to 60).

Server logs that a web server keeps of the requests it receives anyway are the usual example of something outside this rule, because nothing is stored on or read from the device beyond the request itself. They are still personal data under the GDPR.

## 4. The two exemptions

**Transmission.** The sole purpose is carrying the communication. Example from the EU's own guidance for businesses (Your Europe): load balancing across servers.

**Strictly necessary for a service the user explicitly requested.** Two conditions, both strict:

1. The user asked for this function. Logging in, putting an item in a cart, choosing a language, filling a multi-page form, playing a video after clicking it.
2. The function cannot be provided without this storage or access, and the entry is used for nothing else.

Tests to apply, in this order:

- **Whose need is it?** If the benefit is the site owner's (knowing visitor numbers, measuring an ad, testing a headline), it fails, however sensible the purpose.
- **Does the entry outlive the need?** A session cookie for a cart passes. The same identifier kept for a year and read by an analytics script does not.
- **Is it used for a second purpose?** One identifier serving login and advertising needs consent for the advertising use.
- **Would the visitor be surprised?** The taskforce recalled that cookies which keep the preferences a user expressed about a service count as essential (report, paragraph 30). The consent choice itself falls here.

## 5. Classification table for common entries

"Usual view" means the position most authorities' guidance supports. It is not a decision on the founder's site. Where a country differs, `law-by-country.md` says how.

| Entry | Usual view | Reason, and what would change it |
|---|---|---|
| Login session cookie | Strictly necessary | The user asked to be logged in. Changes if the same cookie feeds analytics |
| "Remember me" cookie | Strictly necessary if the user ticked it | It is their request. Pre-ticked "remember me" weakens this |
| Shopping cart, multi-step form state | Strictly necessary | Explicit request, usually session length |
| CSRF token, bot and fraud protection for login | Strictly necessary where the sole purpose is to secure the service | CNIL: exempt when it only secures the site or the login; consent if the provider reuses the data for its own purposes |
| Load balancer cookie | Transmission | Session length |
| Language, currency, dark mode | Strictly necessary once the user has chosen | A guess from the browser stored for later is weaker than an explicit choice |
| Record of the consent choice | Strictly necessary | Keeps a preference the user expressed |
| First-party visitor statistics | Consent by default | Exempt only where a national rule says so and its conditions are met: fr, nl, uk have one; pl, de, ee do not |
| "Cookieless" statistics using a daily hash of IP and user agent | Unknown | Nothing is stored, but see the IP passage in section 3. Vendor claims it needs no banner. Test it and have a lawyer confirm for de and pl |
| A/B testing | Consent, unless it stores nothing and follows nobody | Serves the owner |
| Session recording and heatmaps | Consent | Serves the owner, and records behaviour in detail |
| Advertising pixels, remarketing, conversion tags | Consent | No exemption anywhere |
| Affiliate tracking | Consent | CNIL lists affiliate billing as not exempt |
| Embedded video, maps, social posts | Consent, or load on click | The third party sets its own entries on load. A click-to-load placeholder turns it into a user request for that embed |
| Web fonts and scripts from a third-party CDN | Not a storage question if nothing is stored | It still sends the IP address to the third party: a GDPR transfer point. Self-host to remove the question |
| Chat widget | Consent before it loads, or load when the user clicks "chat" | Once the user opens the chat, a session entry is their request |
| Payment provider on the checkout page | Strictly necessary on the checkout step | Not on every page of the site |
| CAPTCHA or bot check | Depends on the provider's role and use. Unclear: consent, or replace | Exempt only if it does nothing but secure the form the visitor uses and the provider acts as processor without purposes of its own. If the provider uses the data for itself, the "sole purpose" test fails. A processor role alone does not exempt it: the cookie still has to be necessary. Read the role on the provider's page ([reCAPTCHA FAQ](https://docs.cloud.google.com/recaptcha/docs/faq), or `data-map-and-vendors`), note page and day, load it only on the form page |
| Email open and click tracking | Consent | Tracking pixel and tracking link, see section 3 |
| Mobile app analytics and advertising SDKs | Same rules as the web | Device identifiers are information on the device |

## 6. Two layers of law: device and data

Every entry that also involves personal data has two questions, and the answers can differ.

| Layer | Law | Question | Who enforces |
|---|---|---|---|
| Device | National ePrivacy rule | May I store or read this at all? | Varies by country, and the GDPR one-stop-shop does not apply (taskforce report, paragraph 4) |
| Data | GDPR | What is my legal basis for what I then do with the data, have I told people (Art. 13), is there a transfer outside the EEA? | Data protection authority |

Consequences for the result:

- An exempt entry still belongs in the privacy policy if it involves personal data.
- Consent collected in the banner can serve both layers at once, but only for the purposes named in it.
- Because the one-stop-shop does not apply to the device layer, a site with visitors in five countries can face five authorities on cookies. This is why step 3 of the workflow designs for the strictest country.

## 7. Worked example (made up)

A booking site for dog groomers in Lyon and Gdańsk. The scan finds seven entries.

| Entry | Set by | Purpose | Category | Reason |
|---|---|---|---|---|
| `session` | the site | keeps the groomer logged in | strictly necessary | requested service: the account |
| `csrf` | the site | protects forms | strictly necessary | security of the requested service |
| `lang` | the site | remembers French or Polish | strictly necessary | set when the user picks a language |
| `_ga`, `_ga_XXXX` | Google Analytics | visitor statistics | consent | Poland has no exemption; in France this tool is unlikely to meet the CNIL conditions |
| `_fbp` | Meta pixel | ad measurement | consent | advertising |
| YouTube embed on the home page | Google | plays a demo video | consent or click-to-load | sets entries on load |
| localStorage `cookie_choice` | the site | stores the consent choice | strictly necessary | preference expressed by the user |

Decision reached with the founder: remove the Meta pixel until ads actually run, replace the embed with a thumbnail that loads the player on click, and choose between a banner for the statistics or a tool that stores nothing. Poland is the stricter market here, so the choice is made by Polish law. Every name and number in this example is invented.
