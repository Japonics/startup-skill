# A banner that holds up, and Consent Mode

Not yet reviewed by a lawyer. Google changes its signals and settings: read the linked page before you write a set-up.

## Contents

1. What makes consent valid
2. Design rules, each with its source
3. What the first layer says
4. The settings layer
5. Behaviour behind the banner
6. The consent record and how long a choice lasts
7. Cookie walls and "accept or pay"
8. Google Consent Mode v2
9. Tools that claim to need no consent
10. Mistakes seen most often

## 1. What makes consent valid

GDPR Art. 4(11): freely given, specific, informed and unambiguous, by a statement or a clear affirmative action. Art. 7: the site must be able to show that consent was given (7(1)), and withdrawing must be as easy as giving (7(3)). Recital 32: silence, pre-ticked boxes and inactivity are not consent.

Translate each word into a test the founder can run:

| Word | Test |
|---|---|
| Freely given | Can I use the site after refusing? Is refusing as easy as accepting? |
| Specific | Can I say yes to statistics and no to advertising? |
| Informed | Before choosing, do I see who sets what, for what purpose, and for how long? |
| Unambiguous | Did I have to click something that clearly means yes? Scrolling or closing the banner is not that |
| Provable | Can the site show what I was shown and what I chose? |
| Withdrawable | Is there a link on every page that brings the choice back? |

## 2. Design rules, each with its source

| Rule | Source |
|---|---|
| Nothing that needs consent is set before the choice | Taskforce report, paragraph 7 |
| A refuse option on every layer that has a consent button | Taskforce report, paragraph 8: a vast majority of authorities see its absence as an infringement. A few did not, because Art. 5(3) does not name a reject option. Design for the majority |
| No pre-ticked boxes, also on the settings layer | Taskforce report, paragraph 10; GDPR recital 32; CJEU C-673/17 (Planet49) |
| Refusal is not hidden in a text link inside a paragraph, or outside the banner | Taskforce report, paragraph 14 |
| The banner does not suggest that consent is needed to reach the content | Taskforce report, paragraph 13 |
| Colours and contrast do not mislead; the refuse button's label must be readable | Taskforce report, paragraphs 17 and 18. The authorities refused to set one colour standard and assess case by case |
| No "legitimate interest" toggles for storing or reading, and no second refusal needed deeper in the banner | Taskforce report, paragraphs 22 to 24 |
| "Essential" covers only what is strictly necessary, and the owner can show why | Taskforce report, paragraphs 26 to 28 |
| An easy way to withdraw on every page: an icon or a link in a visible, fixed place | Taskforce report, paragraphs 32 to 35. No specific form can be imposed, the test is "as easy as giving" |
| Access to the service does not depend on consent to trackers | EDPB Guidelines 05/2020 on consent, paragraphs 39 to 41 |
| Scrolling or swiping is never consent | Same guidelines, paragraph 86 |

Equal prominence in practice: two buttons of the same size, shape and visual weight, side by side or stacked, with labels of the same kind ("Accept all", "Reject all"). A filled button next to an outlined one is the most common grey area. The safe choice is identical styling.

## 3. What the first layer says

Four things, in under 60 words where the language allows:

1. Who is asking (the company name).
2. What for, by purpose: "to count visits" and "to show and measure our ads on other sites", not "to improve your experience".
3. That refusing changes nothing about using the site.
4. Where the detail is: the cookie policy and the settings.

Buttons: Accept all, Reject all, Settings. In that or any order, with equal weight. The copy patterns are in `assets/banner-copy.md`.

Avoid: "We value your privacy" as an opening line; "By continuing to browse you agree"; an X that closes the banner and is treated as acceptance; a countdown; a banner that covers the reject button on a small screen.

## 4. The settings layer

- One switch per purpose, all off by default. "Necessary" is shown as always on, with a short explanation, and has no switch.
- Under each purpose: the providers, by name, and what each does. Link to the cookie policy for the full table.
- "Save my choices" and "Reject all" on this layer too.
- If a purpose has one provider only, name it in the switch label: "Statistics (Google Analytics)".

## 5. Behaviour behind the banner

The banner is an interface. What matters is what loads.

- **Block by default.** Scripts in the consent category are not in the page until the matching switch is on. Three working patterns: load them from the consent tool's callback; give the script tag a type the browser ignores (for example `type="text/plain"`) and let the consent tool switch it; or put them all in a tag manager whose triggers depend on the consent state.
- **Embeds.** Replace the iframe with a still image and a line such as "Play video: this loads content from YouTube, which may set cookies". Load on click.
- **After refusal.** Remove entries the site itself set for that purpose earlier, and stop loading the scripts. Third-party cookies on other domains cannot be deleted by the site: stop the requests instead (CNIL says the publisher must stop the reads and writes from its site).
- **After withdrawal.** Same as refusal, from that moment.
- **Site builders.** On hosted builders the founder often cannot control load order. Then the options are the builder's own consent feature, tested, or not using the tracker.

## 6. The consent record and how long a choice lasts

Record for each choice: a random identifier stored in the visitor's browser (not their name or email), the date and time, the choices per purpose, the version of the banner text and of the vendor list, and the site and language. Keep the banner texts by version so the record can be matched to what was shown.

Retention of the record: no period is set by EU law. Keep it as long as you rely on the consent plus a reasonable time to answer a complaint, and write the period in the privacy policy. Lawyer to confirm the period for the founder's country.

Lifetime of the choice: no EU-wide figure. CNIL calls about 6 months good practice for remembering both consent and refusal. Use 6 months when France is on the list, and otherwise between 6 and 12 months, stated in the policy. A refusal is remembered as long as an acceptance. Ask again early only when the purposes or the vendors change.

## 7. Cookie walls and "accept or pay"

- **Plain wall** (accept or leave): treated as invalid consent by the EDPB's consent guidelines (paragraphs 39 to 41), and by Dutch government guidance. CNIL assesses case by case.
- **Accept or pay**: authorities and courts have taken different positions, and the answer depends on the price, the alternative offered and the market position of the site. A startup should not launch with it. If the founder insists, this goes to a lawyer before any design work.

## 8. Google Consent Mode v2

Consent Mode is a way for Google's tags to react to a choice. Google says of it: "Consent mode does not provide a consent banner or widget." It does not decide whether what the tags do is lawful.

**The four signals** ([Google tag platform documentation](https://developers.google.com/tag-platform/security/guides/consent)), each `granted` or `denied`:

| Signal | Controls |
|---|---|
| `ad_storage` | Advertising cookies |
| `analytics_storage` | Analytics cookies |
| `ad_user_data` | Sending user data to Google for advertising |
| `ad_personalization` | Personalised advertising |

**Order on the page.** First the default command, with all four set to `denied`, on every page and before any Google tag. Then the Google tag. Then the consent tool, which sends an update command when the visitor chooses. Consent Mode stores nothing itself: the consent tool keeps the choice and repeats the update on later pages. `wait_for_update` (in milliseconds) holds the tags briefly while an asynchronous consent tool loads. Defaults can be set per region with ISO codes.

**Two implementations** ([Google Analytics help](https://support.google.com/analytics/answer/9976101?hl=en)):

| | Basic | Advanced |
|---|---|---|
| Before a choice | Google tags do not load | Google tags load |
| After refusal | Nothing is sent | "Cookieless pings" are sent: timestamp, user agent, referrer, consent state, a random number per page load, whether an ad-click parameter was present. The request carries the IP address |
| Modelling | No behavioural modelling in Analytics for those who refuse; Ads falls back to a general model | Behavioural and conversion modelling |

**Its limits, to say to the founder plainly:**

- In the advanced form, requests go to Google before consent and after refusal. Whether that is compatible with the national cookie rule and the GDPR is not settled by Google's documentation. Guidelines 2/2023 treat a script that instructs the browser to send information as gaining access. Recommend the basic form, and send the advanced form to a lawyer.
- `url_passthrough` moves ad-click identifiers into URLs when cookies are denied. That is tracking by another route. Leave it off unless a lawyer approves.
- `ads_data_redaction` removes ad-click identifiers from requests when `ad_storage` is denied. Turn it on.
- Consent Mode covers Google's tags only. The Meta pixel, LinkedIn tag, session recorder and chat widget need the same blocking by other means.
- Setting the defaults to `granted` "for now" switches the protection off.

## 9. Tools that claim to need no consent

A typical claim reads like this: the script sets no cookies and writes nothing to the device. It counts unique visitors with an identifier made by hashing a daily salt, the site's domain, the IP address and the user agent. The salt is deleted every day and the raw IP address is not stored. Therefore, says the vendor, no banner is needed. Look for what the claim leaves out, for example a flag the script reads from localStorage.

How to treat any such claim:

1. It is the supplier's statement about its own product. Record it as "claimed by vendor".
2. Test it with the three-state check in `audit-method.md`. Keep the recording.
3. Check the country. France, the Netherlands and the UK have a statistics exemption with conditions. Poland, Germany and Estonia do not, so the question there is whether the tool touches the device at all, which turns on the IP passage of Guidelines 2/2023 (paragraphs 54 and 55). Mark it "unknown, lawyer to confirm" for those countries.
4. Whatever the answer on the device layer, the tool processes personal data for a moment (the IP address). It goes in the privacy policy and needs a processing agreement with the vendor.

## 10. Mistakes seen most often

- The banner appears, and the analytics cookie is already there. The tag was pasted into the page head and the consent tool was added later.
- "Reject" is on the second layer only.
- A tag manager fires everything on "All pages", ignoring consent state.
- The consent tool's default template lists 40 vendors the site does not use. The policy then describes a different site.
- One language only, on a site with three language versions.
- The settings link is missing, so there is no way to withdraw.
- A plugin update adds a new tracker and nobody rescans.
- A cookie consent is treated as permission to send newsletters. It is not.
