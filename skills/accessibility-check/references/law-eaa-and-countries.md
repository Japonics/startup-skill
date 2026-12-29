# The European Accessibility Act and national law

Load this in workflow step 1. Open the national act or the authority's page before you quote a limit, a fine, a deadline or an authority, and note page and day in `legal-position.md`. More places: `official-sources.md`. The cookbook article behind the country notes is marked "not yet reviewed by a lawyer". Say so to the founder.

## The Act in ten lines

[Directive (EU) 2019/882](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0882), the European Accessibility Act. A directive: each member state has its own implementing act, authority and fines. Article numbers below are the Directive's.

- **Applies to** products placed on the market and services provided to consumers after the day named in Art. 2(1) and 2(2).
- **Services covered** (Art. 2(2)): electronic communications; access to audiovisual media; parts of air, bus, rail and waterborne passenger transport (websites, apps, e-tickets, travel information, terminals); consumer banking; e-books and their software; e-commerce services.
- **Products covered** (Art. 2(1)): consumer computers and operating systems, payment terminals, certain self-service terminals, consumer devices for electronic communications and for audiovisual media, e-readers.
- **E-commerce services** (Art. 3(30)): services provided at a distance, through websites and mobile apps, by electronic means and at the individual request of a consumer, with a view to concluding a consumer contract. That is wider than "a shop". A subscription sold to private individuals through a website fits the words.
- **Consumer** (Art. 3(22)): a natural person acting outside trade, business, craft or profession.
- **Micro-enterprise** (Art. 3(23)): a limit on persons employed, and with it a limit on either annual turnover or annual balance sheet total. Read the figures in Art. 3(23) and in the national act, and compare them with the company's own.
- **Exemption** (Art. 4(5)): micro-enterprises providing services are exempt from the accessibility requirements for services and the obligations tied to them. The exemption is for services. A micro-enterprise that makes or imports a covered product is not exempt from the product requirements, only from some paperwork (Art. 14(4)).
- **What a covered service provider must do** (Art. 13): design and provide the service to meet the requirements of Annex I; prepare the information in Annex V and make it public in written and oral form, accessibly, for as long as the service runs; keep procedures so the service stays conformant; correct non-conformity and inform the authorities.
- **Content left out for websites and apps** (Art. 2(4)): pre-recorded media and office files published before the day named there; online maps where essential information is given accessibly; third-party content not funded, developed or controlled by the operator; archives that are no longer updated.
- **Escape routes** (Art. 14): a requirement does not apply where it would fundamentally alter the service or impose a disproportionate burden, assessed against Annex VI (cost of compliance against overall costs and turnover, against the benefit to persons with disabilities). The assessment is documented, kept five years, renewed when the service changes and at least every five years, and notified to the authorities. Micro-enterprises are exempt from the notification. A company that received outside funding to improve accessibility cannot rely on disproportionate burden.

What "accessible" means in practice: Annex I Section III asks that websites and mobile apps be perceivable, operable and understandable and work with assistive technology, the same four principles as WCAG. For e-commerce, Section IV adds accessible identification, security and payment functions and accessibility information about what is sold where the supplier provides it.

## Decision walk

Ask in this order and stop at the first clear answer.

1. Do you sell only to businesses? Then the consumer-service rules are unlikely to apply. Known risk that remains: a large customer or a public buyer can require accessibility in the contract. Go on with the check for that reason.
2. Do you make or import a physical device in the product list? Stop: this skill does not cover product conformity. Lawyer.
3. Is the service one of the listed kinds, e-commerce included, offered to consumers in an EU country? If no, outside the Act.
4. Is the company a micro-enterprise under Art. 3(23), counted the way the national act counts? If yes, services are exempt for as long as that holds. Write down the figures and the date, and put a yearly check in the calendar. If the company is near either limit, treat it as inside for planning.
5. Otherwise: inside. The service itself has no transitional period: treat the requirements as a present duty. Art. 32 has two narrow exceptions, for older contracts that run on unchanged and for products that were already in use to provide the service. Both end: read the dates in Art. 32 and in the national act.
6. Consumers in the United Kingdom: a separate question, see the UK section.

Uncertain points to mark as unknown rather than decide: whether a free service with a paid tier is "with a view to concluding a consumer contract" for the free users; how headcount is counted for part-time staff and contractors under the national act; whether a parent company's figures count.

## The standard

- The harmonised European standard is EN 301 549. Which version counts depends on its citation in the Official Journal of the EU, not on its publication date. Versions differ in the WCAG version they take over.
- A newer version of EN 301 549 can be published before it has legal effect. Before you name a version to a customer or in a statement, look at the Commission's [harmonised standards pages](https://single-market-economy.ec.europa.eu/single-market/goods/european-standards/harmonised-standards_en) for the reference cited in the Official Journal under Directive (EU) 2019/882. Cited: name that version and the decision. A newer one published but not cited: mention it as what comes next. None cited for this Directive: say that no version gives a presumption of conformity under it, and measure against WCAG.
- Authorities name their own baseline: the [Dutch one](https://www.acm.nl/en/accessibility/accessibility-e-commerce-services-and-electronic-communications-services) does on its page.
- Working rule for a startup: build and test to WCAG 2.2 level AA. It includes everything in 2.1 AA.

## Countries

Sanctions are national and their amounts change. The table names the article: read the amount there on the day, and only if the founder needs it.

| Code | Act and scope | Micro-enterprise services | Authority | Sanctions and duties |
|---|---|---|---|---|
| pl | [Act on ensuring that economic operators meet accessibility requirements for certain products and services](https://api.sejm.gov.pl/eli/acts/DU/2024/731/text.pdf) (Dz.U. 2024 poz. 731). E-commerce includes services not named one by one, such as selling insurance, healthcare or clothing online ([gov.pl](https://www.gov.pl/web/dostepnosc-cyfrowa/polski-akt-o-dostepnosci--uslugi-handlu-elektronicznego)) | Exempt (Art. 4 pkt 1). The limit is counted under the Entrepreneurs' Law, which looks at the last two financial years | Split by sector, see below the table (Art. 38(3)) | Administrative fine, tied to average pay and capped by turnover (Art. 73). A consumer can complain to the company first (Art. 35 to 37) |
| de | [Barrierefreiheitsstärkungsgesetz (BFSG)](https://www.gesetze-im-internet.de/bfsg/). [§ 3(1)](https://www.gesetze-im-internet.de/bfsg/__3.html): products and services must be findable, accessible and usable in the usual way without particular difficulty and in principle without help | Exempt: § 3(3) | The Länder ([§ 20](https://www.gesetze-im-internet.de/bfsg/__20.html)), through one common body in Magdeburg: [Marktüberwachungsstelle der Länder für die Barrierefreiheit von Produkten und Dienstleistungen (MLBF)](https://www.mlbf-barrierefrei.de/) | Fines in two tiers: the higher one for a service that does not conform, the lower one for missing information and documents ([§ 37](https://www.gesetze-im-internet.de/bfsg/__37.html)). Service information: § 14 and annex 3 |
| fr | Loi n° 2023-171 and the Code de la consommation, Art. L. 412-13 with the decree articles that follow D. 412-49: open them on [Légifrance](https://www.legifrance.gouv.fr/) | Exempt | DGCCRF for e-commerce. Other sectors have their own: look for Arcom (audiovisual), Arcep (telecoms), Banque de France, ACPR and AMF (banking and finance) in the article | [Online procedure](https://entreprendre.service-public.gouv.fr/actualites/A18669) to rely on an exception (fundamental alteration, disproportionate burden) or to declare a non-conformity |
| nl | Implemented in several Dutch acts; [ACM](https://www.acm.nl/en/accessibility/accessibility-e-commerce-services-and-electronic-communications-services) supervises e-commerce and electronic communications services and links the texts | Exempt | ACM for e-commerce and telecoms | Inaccessible parts must be reported to ACM, also when relying on an exception. The deadline depends on how serious the problem is and is short: read it on the page, and send a plan with the report. Lack of time or knowledge is not a disproportionate burden. An accessibility statement must be on the site and app, easy to find, and also available in spoken form |
| ee | Products and Services Accessibility Act (toodete ja teenuste ligipääsetavuse seadus), on [Riigi Teataja](https://www.riigiteataja.ee/) | Does not apply to micro-enterprises providing services | [TTJA](https://ttja.ee/en/business-client/entrepreneurship/digital-accessibility/digital-accessibility-services) (Consumer Protection and Technical Regulatory Authority) | When requirements cannot be met, notify TTJA with its form, signed, by email. Forms and guidance are in Estonian. An accessibility information document must be public in written and oral form |
| uk | The EU Act does not apply, unless you sell to consumers in the EU. [Equality Act 2010, s. 20](https://www.legislation.gov.uk/ukpga/2010/15/section/20): duty to make reasonable adjustments, including providing information in an accessible format (s. 20(6)); the disabled person cannot be charged for it (s. 20(7)). Northern Ireland: Disability Discrimination Act 1995 | No exemption for small companies | Equality and Human Rights Commission (England, Scotland, Wales); Equality Commission for Northern Ireland | No fixed technical standard for private companies in the Act. The Public Sector Bodies Accessibility Regulations 2018 ask for WCAG and a statement, from public bodies only ([gov.uk](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps)) |
| other | Find the national act implementing Directive (EU) 2019/882 through its EUR-Lex page ("national transposition"). Check: how the micro-enterprise limit is counted, the authority for e-commerce, the duty to notify, the fine | Same definition across the EU | varies | varies |

**Poland, who supervises what (Art. 38(3)):**

| Service or product | Authority |
|---|---|
| e-commerce services | the minister responsible for informatisation (Minister of Digital Affairs) |
| telecommunications, access to audiovisual media, computers and operating systems, terminals, e-readers, e-books | President of UKE |
| retail banking | Rzecznik Finansowy |
| bus and coach transport | regional road transport inspectors |
| rail; air | President of UTK; President of ULC |
| water transport | maritime offices and the inland navigation office |

The President of the Management Board of PFRON coordinates the system (Art. 38(2) and 39) and is not the authority for "everything else".

Selling to consumers in several EU countries: the customers' countries count as well as your own. Check each one where you actively sell.

Note on the Dutch page: it describes who must comply by employees or turnover. The Directive's definition also allows the balance sheet total as the second limb. For a borderline company read the Dutch act itself or ask.

## What "inside the Act" adds to this skill's output

1. The findings list becomes a compliance backlog with dates, not a wish list.
2. The accessibility statement must also work as the Annex V information: a general description of the service in accessible formats, the explanations needed to understand how it works, and a description of how the relevant requirements are met. The Directive places this in the general terms and conditions or an equivalent document. Hand that to `terms-of-service`.
3. A procedure: who checks accessibility when the service changes, and how often.
4. A record of known non-conformities and what was told to the authority where the national act requires it (for the Netherlands see the table).
5. If relying on disproportionate burden: a written assessment against Annex VI. This is lawyer work.

## Business customers and public buyers

Outside the Act, accessibility still arrives through contracts. Public bodies in the EU must keep their own websites and apps accessible under a separate directive, and W3C notes that they may have to publish statements. They pass requirements down to suppliers in tenders, usually by naming EN 301 549 or WCAG. If the founder sells to the public sector, universities or large companies, expect a questionnaire and keep `findings.md` current. This paragraph is an observation, not a legal duty we can cite an article for.
