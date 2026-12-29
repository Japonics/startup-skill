# Tools and setup

Load this in workflow step 5. Tool facts come from the providers' own documentation and change without notice: open the page before you rely on one, and note the day. No prices or plan limits are given here.

## Which tool, in one table

| Situation | Tool | Why | Consent path |
|---|---|---|---|
| A site with a few visits a day | Search Console, a count of forms, asking people | a chart shows noise | none |
| A company site or blog with real traffic, no Google ads | a cookieless tool such as Plausible | one screen, EU data, two goals are enough | A, according to the provider |
| Google ads now or within three months | Google Analytics 4 with a consent banner | needed to judge which ad brings enquiries | B |
| An app people log in to, question is "where do they stop" | PostHog on its EU region | funnels and retention by user | A or B depending on configuration |
| Public sector, health or banking customers who ask about US transfers | a tool run by an EU company, or self-hosted Matomo | removes the transfer question | depends on configuration |

Other cookieless tools exist (Fathom, Simple Analytics, Umami, Cloudflare Web Analytics, Vercel Analytics). We opened documentation for Plausible, GA4 and PostHog only. For any other tool apply the same checks: what it stores on the device, what it does with the IP address, where data is kept, who the provider is, what the data processing agreement says.

Japonics has no commercial relationship with any of these tools.

**Comparing prices.** Look on the price page for: what is counted (page views, events, recordings, users), what happens above the limit (stops, or charges), whether custom events count, how long data is kept on that plan, the price with tax, and a spending cap. Compare for the founder's own number of visits. Say where and when you read it.

## What goes to whom

Fill this for the chosen tool before installing it, and copy it into the plan. The founder should be able to answer "who gets this" without opening the tool.

| Data | Company that receives it (legal entity) | Role: processor, or own purposes too | Country, and transfer basis outside the EEA | Its own suppliers (link) | Kept for | Needed for which event |
|---|---|---|---|---|---|---|
| page address, referring site | | | | | | |
| IP address, browser and device | | | | | | |
| identifier (cookie, account) | | | | | | |
| events and their properties | | | | | | |
| recordings | | | | | | |

Where to read it: the provider's data processing agreement and its list of sub-processors. Three answers decide a lot:

- **Does the provider use the data for itself** (its products, benchmarks, AI models, advertising)? Then it is more than your processor, no statistics exemption fits, and the policy has to say so.
- **Does the data leave the EEA**, also through a parent company or support? "Hosted in the EU" answers only half.
- **Is a second company fed by the same tag** (an ad account linked to analytics, a tag manager, a session recorder)? List it as its own row.

A row with nothing in the last column is data you do not need: switch it off. Many tools record every click, form field name and address by default. Start with automatic capture off and add the three to five events of the plan. Pass the finished table to `data-map-and-vendors`.

## Plausible

Facts from Plausible's [data policy](https://plausible.io/data-policy) and documentation. They are the provider's statements.

- No cookies and no persistent identifiers. The script stores nothing on the device. It reads one optional local storage flag, `plausible_ignore`, used to exclude your own visits.
- Unique visitors are counted with a daily identifier built from a salt, the site domain, the IP address and the user agent. The salt is rotated and deleted every 24 hours. Raw IP addresses and user agents are not stored.
- Data is processed and stored in the EU on infrastructure owned by European companies. The legal entity is in Estonia. The code is public.
- The provider says no banner and no consent are needed. That is its assessment. The daily identifier is still built from an IP address, so GDPR applies and the policy lines are needed.

Setup:

1. Create the account with a company address. Add a second owner.
2. Add the site, paste the script tag from the dashboard into the `<head>` of every page. In site builders this is the "custom code" or "head code" setting.
3. Goals. Either add a CSS class to the element, `plausible-event-name=Demo+Clicked` (a plus sign stands for a space; builders that strip `=` accept `plausible-event-name--Demo+Clicked`), or call `plausible('Demo Requested', {props: {source: 'linkedin'}})` from code when the thank-you state shows. Then in Site settings, Goals, add a custom event goal with exactly the same name, including capitals. Events do not show until the goal exists.
4. For links tagged with a class, Plausible stores the full link address in a `url` property. If links carry personal data, strip it with the documented `transformRequest` option.
5. Exclude yourself: set the `plausible_ignore` flag in your browser's local storage as the documentation describes, on every device you use.

## Google Analytics 4

Use it when Google ads must be judged. Otherwise it brings a banner for little gain.

1. Create the property with a company account, two administrators.
2. Admin, Data settings, Data retention: read the periods offered, choose the shortest that still answers the question, and write it in the privacy policy. A comparison with the same month last year needs more than twelve months.
3. Decide per region whether Google signals and granular location and device data are collected. Off is the cautious choice for the EU. Turning them off reduces modelled data.
4. Load the tag only after consent (basic consent mode), through the consent tool. The tag must not appear in the page source as a plain script. `scripts/tracker_scan.py` will show "LOADS BEFORE CONSENT" if it does.
5. Mark the two outcomes (button click, form sent) as key events.
6. Link Google Ads only when ads run.
7. Hand the banner and the consent record to `cookie-consent`.

## PostHog

Facts from PostHog's documentation ([data collection](https://posthog.com/docs/privacy/data-collection), [GDPR](https://posthog.com/docs/privacy/gdpr-compliance)).

- PostHog Cloud EU is hosted in Frankfurt. Choose the EU region at registration. A project cannot simply be moved later.
- On Cloud EU, IP data capture is disabled by default for new projects. The setting is under project settings, "IP data capture configuration".
- `cookieless_mode: "always"`: nothing is stored in cookies, local storage or session storage; events carry an anonymous identifier computed on PostHog's servers; session replay and surveys are off; opt-in and opt-out calls are ignored. Requires "Enable cookieless tracking" in the project's web analytics settings, otherwise events are discarded. The documentation recommends `person_profiles: 'never'` with it.
- `cookieless_mode: "on_reject"`: nothing is stored until the visitor answers. After acceptance a cookie with a persistent identifier is set and replay works. After refusal events stay anonymous and only the choice is stored.
- `opt_out_capturing_by_default: true` captures nothing until `opt_in_capturing()` is called.
- Autocapture can be switched off (`autocapture: false`) or limited with allow and ignore lists. Elements with the class `ph-no-capture` are skipped.
- Session replay: the documentation's "private by default" pattern sets `maskAllInputs: true` and `maskTextSelector: "*"`, then unmasks chosen elements.
- If cookies are used for logged-out visitors, the documentation itself says to use a banner.

Setup for a startup app:

1. EU region. Sign the data processing agreement offered in the account.
2. Marketing site: `cookieless_mode: "always"` and `person_profiles: 'never'` keep it on path A. Or keep the site on the simple tool and use PostHog in the app only.
3. App after login: decide whether events are tied to a user identifier. If yes, it is ordinary personal data: lawful basis, policy entry, retention.
   Set `autocapture: false` and send only the planned events.
4. Replay off until someone has watched a test recording of every screen with personal data and confirmed the masking.
5. Three events to start: sign-up completed, first core action, payment. One funnel.

## Matomo

CNIL's English sheet names open-source software such as Matomo as something a publisher can configure to meet the exemption conditions. We did not open Matomo's own documentation for this skill. If the founder wants it, read Matomo's guide on the CNIL exemption and on cookieless tracking, and remember that self-hosting moves security and updates to the founder.

## Search Console

Free, no script on the site, no visitor data from your pages. It shows which searches lead to impressions and clicks. It belongs in every setup, including "no analytics yet". Setup is in `seo-and-ai-search`.

## Conventions that save the data

**UTM tags.** Add them to every link you publish yourself. Lower case, no spaces, fixed vocabulary written in the plan.

```text
https://example.com/demo?utm_source=linkedin&utm_medium=social&utm_campaign=2027-01-launch
utm_source   where the link sits: linkedin, newsletter, partner-name
utm_medium   kind of channel: social, email, cpc, referral
utm_campaign what it belongs to: a date and a short name
```

Never put a person's name or email in a UTM value. Do not tag internal links: it overwrites the real source.

**Exclude the team.** With low traffic the team is half the chart. Use the tool's own exclusion (a browser flag, an internal traffic filter). Do it on phones too.

**No personal data in addresses.** Check the address shown after a form is sent, password reset links, search pages and invitation links. If an email or a token appears there, it reaches every analytics tool on the page and browser history. Fix the address, not the analytics.

**Single-page apps.** If the address changes without a page load, confirm that page views are counted on route changes. Most tools document a setting or a manual call.

**One source of truth.** Different tools count differently (bots, blocked scripts, consent refusals). Pick one number for the weekly review and stop comparing.

**Refusals are not zero.** With a consent banner, visitors who refuse are missing from path B tools. The dashboard undercounts by an unknown share. Read ratios (clicks per visit) with more trust than totals.

## Check before you call it done

- The tag is on every page, including the thank-you state and the blog.
- A test conversion shows up within minutes.
- Your own visit does not.
- The "what goes to whom" table is complete, and no data is collected that no event needs.
- `tracker_scan.py` shows nothing loading before consent that should wait.
- The provider's data processing agreement is signed or accepted and saved in `startup/legal/`.
- Two people can log in.
