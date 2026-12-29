# EU trader status, age, accessibility and country points

Load this for step 7. General information for a lawyer to check. The rules are in the present tense with their article. Before you fill a form, open the linked act and the page for each launch country, read it as it applies today, and note page and day.

## 1. Trader status: your address becomes public

Under Art. 30 and 31 of the [Digital Services Act](https://eur-lex.europa.eu/eli/reg/2022/2065/oj) marketplaces must know the traders who sell to people in the EU and show who they are. Both stores ask.

- **Apple:** everybody declares, also outside the EU. Traders show **address, phone and email** on the product page in the EU. A person enters an address or a P.O. box. For an organisation Apple shows the address linked to its D-U-N-S number by itself, and another address needs proof: correct the D-U-N-S record before enrolling. Without a status the app is not offered in the EU ([page](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements)).
- **Google:** takes the data from the verified account.
- **Who is a trader?** Whoever acts for business purposes: income, ads, subscriptions, an app that serves a company. A startup is one, also with a free app. A hobby app without income may not be. Saying "not a trader" to hide an address tells users that consumer law does not protect them. If that is wrong, it is misleading.
- **A founder who works from home:** decide before enrolment. Options: business address of the company, a service address that can receive official post, for a person's Apple account a P.O. box, a separate phone number and mailbox. Do not put a false address. In Germany the address in the Impressum has its own rules: ask a lawyer whether a service address is enough.
- The same data stands in the app: provider details in the settings. National rules: the local rules in `launch-compliance-check`.

## 2. Age

**Rating.** Both stores calculate it from a questionnaire. Answer for the worst that can appear, not the average: messages between people, posts, open web access, AI answers on any topic, ads, chance games. Apple asks about age checks and parental controls too ([values](https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions)). Google: [content rating](https://support.google.com/googleplay/android-developer/answer/9859655) and the target audience. A wrong answer can remove the app. Repeat it when features change.

**Four different ages, often mixed up:**

| Question | Rule | Where |
|---|---|---|
| Who may see this content | store rating, youth protection law | this file |
| From when can a person consent to data use alone | Art. 8 GDPR: 16, countries may go down to 13 | table in `consent-and-forms`, law by country, section 4 |
| From when can a person buy | civil law on minors, different in each country | lawyer |
| What the store tells you about age | store's age signals | below |

**Age signals.** Apple's Declared Age Range and Google's Play Age Signals give a range, mostly because of laws in some US states and other countries ([Apple](https://developer.apple.com/support/age-assurance/), [Google](https://developer.android.com/google/play/age-signals/overview)). Rules: only for age-suitable functions, never for ads or statistics; the duty by law stays with you; knowing that a person is a child has consequences. If the app is offered in the US, ask a lawyer which state laws apply, or leave the US out at first.

**EU.** Online platforms open to minors must give them a high level of privacy and safety and may not show them ads based on profiling (Art. 28 DSA), micro and small enterprises are exempt (Art. 19). The article does not oblige anyone to collect more data to find out age (Art. 28(3)). The Commission [recommends](https://digital-strategy.ec.europa.eu/en/news/commission-urges-member-states-rollout-eu-age-verification-app) an EU app for proof of age. Country laws on minimum ages for social networks are moving: look at the state in each target country.

**Rule of thumb.** Not made for children, not attractive to them: say 16 or 18 in the terms where that is true, ask the year of birth neutrally if it matters, and act on what you learn. Made for children: no advertising libraries, no social parts without safeguards, parental consent, and a lawyer from the start.

## 3. Accessibility

Selling to consumers through an app is an e-commerce service under Art. 2(2)(f) of the [European Accessibility Act](https://eur-lex.europa.eu/eli/dir/2019/882/oj). Micro-enterprises that provide **services** are exempt (Art. 4(5)). Test, statement and country acts: `accessibility-check`.

Apple shows [accessibility labels](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels) on the store page: screen reader, voice control, large text, contrast and more. Whether they are voluntary or required is on that page. Claim a feature only if **all** main tasks work with it. A label nobody tested is a false statement.

## 4. Products with digital elements

An app sold or offered in the course of business is software, so the Cyber Resilience Act can apply, together with the server part it needs to work. Reporting duties, support period, declaration: `cyber-resilience-act`. Do not guess dates here.

## 5. Country points

Load only the countries of the company and of the first users.

| Country | Points for an app beyond the EU rules |
|---|---|
| pl | Data consent age: no lower age than 16 in the Polish act. Apple's different tracking question is the only one. Consent for marketing by push and other channels: `consent-and-forms`, law by country. Consumer texts in Polish |
| de | Provider details (§ 5 DDG) reachable in the app, not only on the website. Competitors send warnings for missing ones. Reading the phone: § 25 TDDDG, see `cookie-consent`. Cancellation button for contracts made online. Apple's different tracking question is the only one |
| fr | Declaration of encryption for some apps. The CNIL has recommendations for makers of apps, libraries and stores, and checks apps. Below 15, child and parent consent together. Apple's different tracking question is the only one |
| nl | Consent age 16. Rules on reading the phone in the Telecommunicatiewet: `cookie-consent` |
| ee | Consent age 13. Language and consumer rules: `launch-compliance-check` |
| **uk** | Own law, not the EU's. UK GDPR, consent age 13. DSA trader status does not apply, but the seller's identity is still due under consumer law. Services likely to be used by children: the Children's Code of the ICO. User content: Online Safety Act with Ofcom (open [ico.org.uk](https://ico.org.uk/) and [ofcom.org.uk](https://www.ofcom.org.uk/) and read whether the app is in scope). Subscription rules in Part 4, Chapter 2 of the [Digital Markets, Competition and Consumers Act 2024](https://www.legislation.gov.uk/ukpga/2024/13/part/4/chapter/2) with details in [SI 2026/1275](https://www.legislation.gov.uk/uksi/2026/1275/made): look at the commencement note, whether it has started and for which contracts |
| other | Say that this skill has no layer for it. Give the EU rule if it is a member state and name the authority to ask: data protection, consumer, telecoms |

The pages of the neighbours carry the sources for these points. This table only says what to open.

## 6. What the lawyer sees

Always: privacy forms next to the policy, consent screens, terms and subscription screen, trader decision, account deletion with exceptions. Extra for: children, health, money, gambling, user content, encryption beyond the system's, sale outside the store.
