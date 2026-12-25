# The European Accessibility Act and national law

Load this in workflow step 1. Written in December 2026: open the national act or the authority's page before you quote a fine, a deadline or an authority. The cookbook article behind the country notes is marked "not yet reviewed by a lawyer". Say so to the founder.

## The Act in ten lines

Directive (EU) 2019/882, the European Accessibility Act. A directive: each member state has its own implementing act, authority and fines. Article numbers below are the Directive's.

- **Applies to** products placed on the market and services provided to consumers after 28 June 2025 (Art. 2(1), 2(2)).
- **Services covered** (Art. 2(2)): electronic communications; access to audiovisual media; parts of air, bus, rail and waterborne passenger transport (websites, apps, e-tickets, travel information, terminals); consumer banking; e-books and their software; e-commerce services.
- **Products covered** (Art. 2(1)): consumer computers and operating systems, payment terminals, certain self-service terminals, consumer devices for electronic communications and for audiovisual media, e-readers.
- **E-commerce services** (Art. 3(30)): services provided at a distance, through websites and mobile apps, by electronic means and at the individual request of a consumer, with a view to concluding a consumer contract. That is wider than "a shop". A subscription sold to private individuals through a website fits the words.
- **Consumer** (Art. 3(22)): a natural person acting outside trade, business, craft or profession.
- **Micro-enterprise** (Art. 3(23)): fewer than 10 persons employed, and an annual turnover not exceeding 2 million euro or an annual balance sheet total not exceeding 2 million euro.
- **Exemption** (Art. 4(5)): micro-enterprises providing services are exempt from the accessibility requirements for services and the obligations tied to them. The exemption is for services. A micro-enterprise that makes or imports a covered product is not exempt from the product requirements, only from some paperwork (Art. 14(4)).
- **What a covered service provider must do** (Art. 13): design and provide the service to meet the requirements of Annex I; prepare the information in Annex V and make it public in written and oral form, accessibly, for as long as the service runs; keep procedures so the service stays conformant; correct non-conformity and inform the authorities.
- **Content left out for websites and apps** (Art. 2(4)): pre-recorded media and office files published before 28 June 2025; online maps where essential information is given accessibly; third-party content not funded, developed or controlled by the operator; archives not updated after 28 June 2025.
- **Escape routes** (Art. 14): a requirement does not apply where it would fundamentally alter the service or impose a disproportionate burden, assessed against Annex VI (cost of compliance against overall costs and turnover, against the benefit to persons with disabilities). The assessment is documented, kept five years, renewed when the service changes and at least every five years, and notified to the authorities. Micro-enterprises are exempt from the notification. A company that received outside funding to improve accessibility cannot rely on disproportionate burden.

What "accessible" means in practice: Annex I Section III asks that websites and mobile apps be perceivable, operable and understandable and work with assistive technology, the same four principles as WCAG. For e-commerce, Section IV adds accessible identification, security and payment functions and accessibility information about what is sold where the supplier provides it.

## Decision walk

Ask in this order and stop at the first clear answer.

1. Do you sell only to businesses? Then the consumer-service rules are unlikely to apply. Known risk that remains: a large customer or a public buyer can require accessibility in the contract. Go on with the check for that reason.
2. Do you make or import a physical device in the product list? Stop: this skill does not cover product conformity. Lawyer.
3. Is the service one of the listed kinds, e-commerce included, offered to consumers in an EU country? If no, outside the Act.
4. Is the company a micro-enterprise under Art. 3(23), counted the way the national act counts? If yes, services are exempt today. Write down the figures and the date, and put a yearly check in the calendar. If the company is near either limit, treat it as inside for planning.
5. Otherwise: inside. The service must meet the requirements now, there is no transitional period for services themselves. Contracts concluded before 28 June 2025 may run on unchanged until they expire, no later than 28 June 2030 (as the Estonian authority's page summarises the transitional rule).
6. Consumers in the United Kingdom: a separate question, see the UK section.

Uncertain points to mark as unknown rather than decide: whether a free service with a paid tier is "with a view to concluding a consumer contract" for the free users; how headcount is counted for part-time staff and contractors under the national act; whether a parent company's figures count.

## The standard

- The harmonised European standard is EN 301 549. Which version counts depends on its citation in the Official Journal of the EU, not on its publication date. Version V3.2.1 incorporates WCAG 2.1 level AA for web content.
- When this was written the Dutch authority named WCAG 2.1 level AA as the baseline, recommended starting with WCAG 2.2 and expected the baseline to move there. Check its page for the current position.
- Newer versions of EN 301 549 appear before they have legal effect. Before quoting a version to a customer, check on the Commission's harmonised standards pages which one is cited in the Official Journal for this Directive.
- Working rule for a startup: build and test to WCAG 2.2 level AA. It includes everything in 2.1 AA.

## Countries

| Code | Act and scope | Micro-enterprise services | Authority | Sanctions and duties | Source, read in December 2026 unless noted |
|---|---|---|---|---|---|
| pl | Act of 26 April 2024 on ensuring that economic operators meet accessibility requirements for certain products and services (Dz.U. 2024 poz. 731), applied from 28 June 2025. E-commerce includes services not named one by one, such as selling insurance, healthcare or clothing online | Exempt (Art. 4 pkt 1). The limit is counted under the Entrepreneurs' Law: meeting the conditions in one of the last two financial years is enough | Minister of Digital Affairs for e-commerce services; President of PFRON's Management Board for the rest | Fine up to ten times the average monthly salary, capped at 10% of yearly turnover (Art. 73) | gov.pl page on e-commerce services; article numbers and fine from the cookbook's reading of the act, not re-opened |
| de | Barrierefreiheitsstärkungsgesetz (BFSG). § 3(1): products and services must be findable, accessible and usable in the usual way without particular difficulty and in principle without help | Exempt: § 3(3) says § 3(1) does not apply to micro-enterprises that offer or provide services. The ministry publishes guidance for them | Not confirmed on the pages we opened: look up the market surveillance body for the BFSG | § 37: up to 100,000 euro for, among others, offering a non-conformant service; up to 10,000 euro for information and documentation failures | gesetze-im-internet.de §§ 3 and 37 |
| fr | Loi n° 2023-171 of 9 March 2023 transposing the Directive | Exempt: fewer than 10 employees and turnover or balance sheet total under 2 million euro | DGCCRF checks e-commerce (cookbook) | An online procedure exists to request an exemption (fundamental alteration, disproportionate burden) or to declare a non-conformity. Fine amounts were not on the page we opened | entreprendre.service-public.gouv.fr news item of 27 November 2025, marked by the site as possibly out of date |
| nl | Implemented in Dutch law; ACM supervises e-commerce and electronic communications services | Exempt: fewer than 10 employees and turnover not above 2 million euro | ACM | Inaccessible parts must be reported to ACM, also when relying on an exception: critical or serious problems within one week, moderate or minor within one month, with a plan. Lack of time or knowledge is not a disproportionate burden. An accessibility statement must be on the site and app, easy to find, and also available in spoken form | acm.nl |
| ee | Products and Services Accessibility Act | Does not apply to micro-enterprises providing services | TTJA (Consumer Protection and Technical Regulatory Authority) | When requirements cannot be met, notify TTJA with its form, signed, by email. Forms and guidance are in Estonian. An accessibility information document must be public in written and oral form | ttja.ee |
| uk | The EU Act does not apply, unless you sell to consumers in the EU. Equality Act 2010, s. 20: duty to make reasonable adjustments, including providing information in an accessible format (s. 20(6)); the disabled person cannot be charged for it (s. 20(7)). Northern Ireland: Disability Discrimination Act 1995 | No exemption for small companies | gov.uk names the Equality and Human Rights Commission (England, Scotland, Wales) and the Equality Commission for Northern Ireland | No fixed technical standard for private companies in the Act. The Public Sector Bodies Accessibility Regulations 2018 require WCAG 2.2 AA and a statement, for public bodies only | legislation.gov.uk; gov.uk guidance updated 30 September 2024 |
| other | Find the national act implementing Directive (EU) 2019/882 through its EUR-Lex page ("national transposition"). Check: how the micro-enterprise limit is counted, the authority for e-commerce, the duty to notify, the fine | Same definition across the EU | varies | varies | |

Selling to consumers in several EU countries: the customers' countries count as well as your own. Check each one where you actively sell.

Note on the Dutch page: it describes who must comply as companies with 10 or more employees or turnover above 2 million euro. The Directive's definition also allows the balance sheet total as the second limb. For a borderline company read the Dutch act itself or ask.

## What "inside the Act" adds to this skill's output

1. The findings list becomes a compliance backlog with dates, not a wish list.
2. The accessibility statement must also work as the Annex V information: a general description of the service in accessible formats, the explanations needed to understand how it works, and a description of how the relevant requirements are met. The Directive places this in the general terms and conditions or an equivalent document. Hand that to `terms-of-service`.
3. A procedure: who checks accessibility when the service changes, and how often.
4. A record of known non-conformities and what was told to the authority where the national act requires it (NL deadlines above).
5. If relying on disproportionate burden: a written assessment against Annex VI. This is lawyer work.

## Business customers and public buyers

Outside the Act, accessibility still arrives through contracts. Public bodies in the EU must keep their own websites and apps accessible under a separate directive, and W3C notes that they may have to publish statements. They pass requirements down to suppliers in tenders, usually by naming EN 301 549 or WCAG. If the founder sells to the public sector, universities or large companies, expect a questionnaire and keep `findings.md` current. This paragraph is an observation, not a legal duty we can cite an article for.
