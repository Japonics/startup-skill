# The rule country by country

The EU text is the same everywhere; what differs is the national provision, who enforces it, and whether simple statistics are let off. This is the home of the device rules: `web-analytics` and `privacy-policy` follow it. Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer.

## Contents

1. Summary table
2. Poland
3. Germany
4. France
5. The Netherlands
6. Estonia
7. United Kingdom
8. Any other country
9. Serving several countries
10. If somebody says the cookie rule has changed

## 1. Summary table

| Code | National provision | Statistics without consent? | Authority for the device rule | Points that differ |
|---|---|---|---|---|
| pl | [Electronic Communications Law](https://api.sejm.gov.pl/eli/acts/DU/2024/1221/text.pdf) (Prawo komunikacji elektronicznej), Art. 399 | No | President of UKE for the device rule (Art. 444 to 446); President of UODO for the personal data | Third condition: no change to the device's configuration (Art. 399(1)(3)). Consent may be given through settings (Art. 399(2)), to the data protection standard (Art. 400) |
| de | [TDDDG § 25](https://www.gesetze-im-internet.de/ttdsg/__25.html) | No. § 25(2) has two exemptions only and neither mentions statistics | Data protection authority of the federal state where the company sits | Warning letters from competitors and associations are a practical risk |
| fr | [Loi Informatique et Libertés](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000886460), Art. 82 | Yes, under CNIL's conditions | CNIL | CNIL publishes detailed recommendations and enforces them |
| nl | [Telecommunicatiewet, Art. 11.7a](https://wetten.overheid.nl/jci1.3:c:BWBR0009950&artikel=11.7a) | Yes, for information on the quality or effectiveness of the service, with little or no effect on privacy | Autoriteit Persoonsgegevens (AP) checks banners; ACM also publishes on cookies | Cookie walls do not give valid consent |
| ee | No express provision known to us; the regulator AKI applies the EU principle. Search the [Electronic Communications Act](https://www.riigiteataja.ee/akt/ESS) for "lõppseade" | Assume no | Andmekaitse Inspektsioon (AKI) | Position rests on regulator practice: confirm before relying on it |
| uk | PECR [regulation 6](https://www.legislation.gov.uk/uksi/2003/2426/regulation/6) and [Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1) | Yes, under Schedule A1 paragraph 5 | Information Commission (still called ICO, ico.org.uk) | Outside the EU: its own list of exceptions. Penalties follow the Data Protection Act 2018 |
| other | Search the authority's site | Assume no unless you find a clear rule | See section 8 | Design for the strictest market |

## 2. Poland (pl)

- **Provision.** Art. 399(1) of the Electronic Communications Law allows storing information on, or reading it from, an end user's device under three conditions together:
  1. the person was told beforehand, clearly and simply, about the purpose and about how to set the conditions in the software or the service (point 1);
  2. the person then consented (point 2);
  3. what is stored or read does not change the configuration of the device or its software (point 3). Consent does not repair a breach of this one: check scripts that install a service worker, change settings or add software. Installing software has its own rule in Art. 399(4).
- **Exceptions.** None of the three applies to what is necessary for transmission or for a service the user requested (Art. 399(3)).
- **Consent through settings.** Art. 399(2) lets a user consent through the settings of the browser or the service. Do not read that as "browser defaults are consent": Art. 400 applies the data protection standard for consent. Lawyer to confirm.
- **Statistics.** No separate exception. Treat visitor statistics as needing consent.
- **Email.** A separate consent (Art. 398): `consent-and-forms`.
- **Who enforces.** The act gives the device rule to the President of UKE, who imposes the penalty for a missing consent (Art. 444(1), Art. 446(1) to (3)): it is measured by revenue, read how. The President of UODO supervises the personal data that follows. One cookie can concern both.
- **Check.** Guidance on banners at uke.gov.pl and uodo.gov.pl.

## 3. Germany (de)

- **Provision.** § 25 TDDDG (Telekommunikation-Digitale-Dienste-Datenschutz-Gesetz). § 25(1): storing information on the end user's device, or accessing information stored there, needs consent based on clear and full information, and information and consent follow the GDPR. § 25(2): no consent where the sole purpose is transmitting a message over a public network, or where it is strictly necessary so that the provider of a digital service can provide a service the user expressly asked for.
- **Statistics.** Not mentioned. No exemption.
- **Authority.** Usually the data protection authority of the federal state where the company is based.
- **Practice.** German courts and authorities read "strictly necessary" narrowly. Tools that claim to need no consent because they set no cookie should be checked against the IP address passage in `what-counts-and-what-is-exempt.md`, section 3, with a German lawyer.
- **Email.** A separate consent (UWG § 7): `consent-and-forms`.

## 4. France (fr)

- **Provision.** Art. 82 of the Loi Informatique et Libertés, applied through CNIL's guidelines and recommendation.
- **Statistics: the exemption and its conditions** ([CNIL, "Solutions pour les outils de mesure d'audience"](https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies-solutions-pour-les-outils-de-mesure-daudience)). All of these must hold:
  - the trackers are strictly limited to measuring the audience of the site or app, for the publisher's own account only;
  - they produce anonymous statistical data only;
  - the data is not combined with other processing and no non-anonymous data goes to third parties;
  - there is no following of a person across different sites or apps, which rules out one identifier shared by several sites.
- **CNIL recommendations on top** (not strict conditions): tell users, for example in the privacy policy; limit the tracker's life to a period that allows comparison over time, with 13 months given as an example, not extended on each visit; keep the collected data 25 months at most; review these periods regularly.
- **Which tools.** CNIL runs a self-assessment for providers. A provider that passes may say its tool "can be implemented without requiring user consent if properly configured" and must hand over documentation. It may not say "certified" or "validated by the CNIL". The self-assessment does not bind CNIL, and both the publisher and the provider can be held liable. The publisher is responsible for the choice and the configuration.
- **Other exempt cases CNIL names** ([FAQ](https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies/FAQ)): trackers that only secure the site or the login; cashback tracking, after a decision of the Conseil d'État. Not exempt: affiliate billing, email retargeting.
- **Refusing.** CNIL recommends a "refuse all" button on the first screen, at the same level and in the same form as "accept all", and does not accept refusal offered only on a second screen. Continuing to browse counts as refusal.
- **How long to keep the choice.** No fixed legal period. CNIL calls about 6 months good practice for both consent and refusal, and says not to re-ask on every page.
- **Cookie walls.** Not banned outright. CNIL assesses case by case and looks hard at whether a real alternative exists.

## 5. The Netherlands (nl)

- **Provision.** Art. 11.7a Telecommunicatiewet. Paragraph 3 exempts transmission, what is strictly necessary for a service the user asked for, and, if it has no or little effect on the user's privacy, obtaining information about the quality or effectiveness of a service delivered. Paragraph 4 presumes that combining data on the use of several services to treat people differently is processing of personal data.
- **Statistics.** The government's guidance for businesses ([Ondernemersplein](https://ondernemersplein.overheid.nl/gebruik-van-cookies-op-uw-website)): functional cookies need no consent; analytical cookies need none when they have little effect on visitors' privacy; cookies that collect privacy-sensitive information, such as tracking cookies, always need consent. Even without consent the site must say that it places cookies.
- **What to tell people when asking.** Which information is collected, why, how long it is kept, which companies receive it and how to withdraw.
- **Cookie walls.** A wall that blocks access or normal use after refusal does not give valid consent. Pre-ticked boxes and "by continuing you agree" are invalid too.
- **Authority.** The AP checks banners. Open its cookie pages in a browser: autoriteitpersoonsgegevens.nl, theme "cookies".
- **Check.** What "little effect on privacy" requires of a specific tool. Analytics that pass data to an advertising company do not fit.

## 6. Estonia (ee)

- **Provision.** According to the cookbook article the cookie rule is not written expressly into Estonian law, and the regulator AKI applies the EU principle and orders companies to collect consent. Verify it: open the [Electronic Communications Act](https://www.riigiteataja.ee/akt/ESS), search for "lõppseade" (terminal equipment) and "nõusolek" (consent). If you find a provision, cite it. If not, say so and rely on AKI's guidance.
- **Statistics.** Assume consent is needed.
- **Check.** AKI's guidance at aki.ee. Until you have read it, mark the Estonian position "assumed" in the result.

## 7. United Kingdom (uk)

The UK is outside the EU. PECR regulation 6 sets the rule; [Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1) lists when it does not apply. "Website" in the Schedule includes mobile apps.

| Schedule A1 | Exception | Conditions |
|---|---|---|
| para 2 | Consent | Clear and full information about the purpose, and consent. Needed only at first use for the same purpose |
| para 3 | Transmission | Sole purpose is carrying the communication |
| para 4 | Strictly necessary for a requested service | Examples in the text: protecting information, security of the device, preventing or detecting fraud or technical faults, authenticating the user, remembering selections or information entered |
| para 5 | Statistics | Sole purpose is statistics on how the service or site is used, in order to improve it; not shared except to help make those improvements; clear information given; a simple, free way to object, and the user has not objected |
| para 6 | Appearance and functionality | Sole purpose is adapting or improving how the site looks or works for the user; clear information; a simple, free way to object |
| para 7 | Emergency assistance | Locating a user who has asked for emergency help |

- **Reading it right.** Paragraphs 5 and 6 are not a free pass. Each needs clear information and a working opt-out, and "sole purpose" excludes any tool that also feeds advertising. Advertising still needs consent.
- **Guidance.** The regulator explains the exceptions in its guidance on storage and access technologies: read it in a browser at ico.org.uk before relying on paragraph 5 or 6.
- **Regulator and penalties.** The regulator is the Information Commission; people and its own site still say ICO. It enforces PECR with the powers and penalties of the Data Protection Act 2018 ([PECR regulation 31](https://www.legislation.gov.uk/uksi/2003/2426/regulation/31) and Schedule 1). The ceiling is in section 157 of that Act.
- **Email.** A separate rule (PECR regulation 22): `consent-and-forms`.

## 8. Any other country (other)

1. Find the data protection authority through the European Data Protection Board's list of members. In some countries a telecoms regulator enforces the cookie rule instead: check both.
2. Search its site for "cookies", "analytics cookies" and "audience measurement" in the local language.
3. Look for three things: a statistics exemption and its conditions; a position on a reject button on the first layer; a position on cookie walls.
4. If there is no clear exemption, treat statistics as needing consent.
5. Norway, Iceland and Liechtenstein apply the ePrivacy rule through the EEA. Switzerland has its own law: ask locally.

## 9. Serving several countries

The device rule is enforced country by country, with no lead authority (EDPB Cookie Banner Taskforce report, paragraph 4). So:

- List the countries the site targets: language versions, currencies, delivery, ads bought there.
- Take the strictest position on each point across those countries. In practice: no statistics exemption, reject on the first layer, no wall.
- A site that serves only France, the Netherlands or the UK may use the national exemption for statistics, with its conditions documented.
- Geo-specific behaviour (banner in Germany, none in the UK) is possible but adds a way to get it wrong. Recommend it only when the founder has someone to maintain it.

## 10. If somebody says the cookie rule has changed

- The European Commission's "Digital Omnibus" (COM(2025) 837, procedure 2025/0360(COD)) proposes, among other things, to move the cookie rule into the GDPR. A proposal changes nothing for a site.
- Before you say anything about it, open the [procedure file](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)) and answer three questions: was an act adopted, was it published in the Official Journal, and from when does each part apply (its last articles)?
- **No act, or not applicable yet:** the rules above stand. Do not design a banner around a draft, and do not tell a founder that banners are "about to go away". Put the start date, if there is one, into the plan.
- **An act that applies:** follow its text, read Art. 5(3) of the ePrivacy Directive and the national provision again, and treat the country table here as history. The lawyer confirms what is left of the national rule.
