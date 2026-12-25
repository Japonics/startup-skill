# Screen: products, cybersecurity, accessibility, networks, things that move

Checked on 24 December 2026. Not yet reviewed by a lawyer. "Read" means we read the text on that day; "pointer" means the law is named for the specialist and was not reopened.

## Contents

1. Cyber Resilience Act (products with digital elements)
2. Product safety and CE marking
3. NIS2 (cybersecurity of the company)
4. European Accessibility Act
5. Telecoms
6. Online platforms and marketplaces
7. Mobility and transport
8. Drones
9. Energy

## 1. Cyber Resilience Act

**Trigger.** The company places on the EU market a product with digital elements: hardware with a data connection, or software supplied as a product (an app, a desktop program, firmware, a library sold commercially), including its remote data processing.

**Regime.** Regulation (EU) 2024/2847 (Commission page, read). In force, and applied in stages: reporting of actively exploited vulnerabilities and severe incidents already applies, the main obligations follow. Read the date in Art. 71 of the current text and the guidance on the Commission's page.

**What it asks of a manufacturer, in outline.** Security by design and by default, a risk assessment, no known exploitable vulnerabilities at release, vulnerability handling and security updates for a support period, a software bill of materials, technical documentation, a declaration of conformity and CE marking. Products in listed "important" and "critical" categories need stricter assessment.

**What decides it.** Is the offering a product placed on the market, or a pure service? Software as a service by itself is generally a matter for NIS2 instead, but a cloud part counts as part of the product when the product could not perform one of its functions without it and the manufacturer developed it or had it developed (Art. 3(2)). Use the skill `cyber-resilience-act` for the full check. Is the company the manufacturer, an importer or a distributor? Is the software free and open source and not supplied in the course of commercial activity?

**Who is closest.** IoT hardware startups; companies selling installable software or SDKs; importers of white-label devices, who take on importer duties and, when selling under their own brand, the manufacturer's.

**Routes.** Plan the support period and update mechanism now; keep an SBOM (`ip-and-open-source`); buy modules with their own conformity; ask a product compliance consultant for the category.

**Regulator.** National market surveillance authorities. Reports of exploited vulnerabilities and severe incidents go through the single reporting platform run by ENISA (Art. 14, 16). Ask the national cybersecurity authority which body is designated.

## 2. Product safety and CE marking

**Trigger.** A physical product is sold to consumers, or imported from outside the EU, or sold under the company's brand.

**Regime (pointers).**

- General Product Safety Regulation (EU) 2023/988, applicable: safe products only, a risk analysis and technical documentation, traceability, a responsible economic operator established in the EU for products sold here, duties for online marketplaces.
- Sector "CE" laws apply instead or as well: Radio Equipment Directive 2014/53/EU for anything with radio (Wi-Fi, Bluetooth), Low Voltage and EMC Directives, Toy Safety, Machinery (Regulation (EU) 2023/1230, check its start date), batteries (Regulation (EU) 2023/1542), RoHS, WEEE and packaging registration per country.
- Product liability: Directive (EU) 2024/2853 covers software and applies to products placed on the market after the date in its Art. 2(1), through national laws.

**What decides it.** Who is the manufacturer on the label. Under EU product law the company whose name is on the product carries the manufacturer's duties, whoever built it. An importer of non-EU goods has duties of its own.

**Routes.** Buy certified modules; use an accredited test lab early; appoint an authorised representative if outside the EU; register for waste and packaging schemes in each country of sale.

**Do not** rely on a supplier's certificate without checking that it covers this model, this configuration and the EU standards.

**uk.** UKCA and CE recognition rules differ by product and for Northern Ireland: check GOV.UK.

## 3. NIS2

**Trigger.** The company is in a sector listed in Annex I or II of Directive (EU) 2022/2555 and is at least medium-sized, meaning 50 or more people or annual turnover or balance sheet above EUR 10 million (Art. 2, read with Recommendation 2003/361/EC). Some are covered whatever their size, among them DNS service providers, top-level-domain registries, trust service providers and providers of public electronic communications networks or services (Art. 2(2), read).

**Sectors a startup may fall into** (Annexes, read): digital infrastructure (cloud computing services, data centre services, content delivery networks, DNS, trust services); ICT service management (managed service providers and managed security service providers, business to business); digital providers (online marketplaces, online search engines, social networking platforms); and the traditional ones: energy, transport, banking, health, water, manufacturing of medical devices, electronics, machinery and vehicles, postal services, waste, chemicals, food.

**Duties in outline** (read): risk management measures listed in Art. 21(2)(a) to (j), from policies and incident handling to supply chain security, encryption and multi-factor authentication; management approves and oversees them and can be held liable (Art. 20); significant incidents are reported with an early warning within 24 hours, a notification within 72 hours and a final report within one month (Art. 23); fines with a maximum set as a fixed sum or a share of worldwide turnover, higher for essential than for important entities (Art. 34).

**For a small startup.** Most are below the size threshold. They meet NIS2 through customers, who must manage supply chain risk and pass requirements down in contracts: security questionnaires, incident notice periods, audit rights. Being ready for that is a sales matter.

**Status.** The transposition deadline has passed and several member states were late, so check whether and how the country has done it and whether registration is required. The Commission has proposed amendments (Commission page, read): check whether the scope has changed.

**Regulator.** The national cybersecurity authority or the sector authority. uk: its own NIS Regulations 2018, with a new bill in progress (pointer).

## 4. European Accessibility Act

**Trigger.** The company sells to consumers one of the listed products or services (Directive (EU) 2019/882, Art. 2, read): computers and operating systems, smartphones, payment and self-service terminals, e-readers, TV equipment; electronic communications services; services giving access to audiovisual media; elements of passenger transport services such as websites, apps and e-tickets; consumer banking services; e-books and their software; and e-commerce services.

"E-commerce services" is the wide one: websites and mobile apps through which consumers conclude contracts for products or services.

**Dates** (read). Applies to products placed on the market and services provided after 28 June 2025. Service contracts concluded before that date may continue unchanged until 28 June 2030 at the latest (Art. 32).

**Exemptions** (read). Microenterprises providing services are exempt from the service requirements (Art. 4(5)): fewer than 10 persons and annual turnover or balance sheet not above EUR 2 million (Art. 3). The exemption does not cover microenterprises that manufacture products, though they have lighter documentation duties. A company may also rely on disproportionate burden or fundamental alteration after a documented assessment (Art. 14).

**What decides it.** Consumer or business customers; headcount and turnover; whether contracts are concluded online.

**For a startup.** A team of fewer than 10 selling a service is exempt today and stops being exempt on hiring the tenth person or crossing the financial limit. Public-sector and large customers ask for accessibility anyway. Build to EN 301 549 and WCAG from the start: `accessibility-check`.

**Regulator.** A national market surveillance or consumer authority, different in each country: check the national implementing act.

## 5. Telecoms

**Trigger.** The company offers the public calls, messaging, video calls or internet access; resells connectivity or SIMs; uses or assigns phone numbers; sends bulk SMS.

**Regime (pointer).** The European Electronic Communications Code, Directive (EU) 2018/1972. Providers of electronic communications services operate under a general authorisation, which in most countries means notifying the national regulator. Number-independent interpersonal communications services (messaging and calling apps not using numbers) have a lighter set of duties: security, some consumer and confidentiality rules. Number-based services carry more: emergency calls, number portability, interception duties under national law. NIS2 covers public providers whatever their size.

**Regulators.** pl: UKE. de: Bundesnetzagentur. fr: Arcep. nl: ACM, with RDI for spectrum. ee: TTJA. uk: Ofcom. From general knowledge: confirm.

**Routes.** Build on a licensed carrier or communications platform that remains the provider; notify as a provider.

## 6. Online platforms and marketplaces

**Trigger.** The company stores and shows content or offers supplied by users: listings, reviews, posts, profiles.

**Regime (pointer).** Digital Services Act, Regulation (EU) 2022/2065, applicable in full. All hosting services: a notice-and-action mechanism, statements of reasons, a contact point, terms that explain moderation. Online platforms: complaint handling, transparency of advertising and recommender systems, protection of minors. Marketplaces: traceability of traders. Micro and small enterprises are exempt from most of the platform-specific section, not from the basic hosting duties. Business users are protected by the Platform-to-Business Regulation (EU) 2019/1150. Marketplaces also report sellers' income to tax authorities under DAC7 (see `startup-taxes-europe`).

**Regulator.** The Digital Services Coordinator of the country of establishment.

## 7. Mobility and transport

**Trigger.** The company carries passengers or goods, brokers rides or deliveries, rents vehicles, scooters or bikes, or runs a fleet.

**Regime.** Largely national and often municipal: taxi and private hire licences, intermediary licences for ride-hailing in some countries, road haulage operator licences for goods vehicles above weight thresholds (Regulation (EC) No 1071/2009, pointer), permits and caps for shared scooters set by cities, insurance requirements, and vehicle type-approval for anything motorised. Driver status falls under the platform work rules (see the health-and-people screen, section 6).

**What decides it.** Who is the carrier; who holds the licence; which city.

**First call.** The city's mobility office and the national transport authority. Launch city by city.

## 8. Drones

**Trigger.** Anything flies, for the company or for its customers.

**Regime (pointer; category names confirmed on EASA's site).** Regulations (EU) 2019/947 and 2019/945. Three categories by risk: open (low risk, within limits on weight, height and distance from people, no prior authorisation but operator registration and pilot competence in most cases), specific (operational authorisation from the national aviation authority after a risk assessment, or a declaration under a standard scenario), certified (comparable to manned aviation). Drones sold in the EU carry class marks. Flights beyond visual line of sight, over people or in cities usually fall in the specific category.

**Regulators.** The national civil aviation authority. uk: Civil Aviation Authority, its own scheme.

**Routes.** Design operations to fit the open category; use a standard scenario; contract a certified operator; plan months for a specific-category authorisation.

**Also.** Cameras over people raise GDPR and privacy questions; the habit of showing plans to the aviation authority early, which the cookbook cites from the founder of Boom Supersonic speaking about the US, fits here.

## 9. Energy

**Trigger.** The company sells or trades electricity or gas, aggregates customers' flexibility, operates charging points, storage or generation, or installs devices connected to the grid.

**Regime (pointer).** The Electricity Directive (EU) 2019/944 and Regulation (EU) 2019/943 with national energy acts. Supply and trading usually need a licence or registration with the national regulator; aggregators and energy communities have recognised roles whose conditions differ by country; grid connection follows the network operator's technical rules; wholesale trading falls under REMIT. Charging points fall under the Alternative Fuels Infrastructure Regulation (EU) 2023/1804 for payment and price transparency. Listed energy entities are in NIS2.

**Regulators.** pl: URE. de: Bundesnetzagentur. fr: CRE. nl: ACM. ee: Konkurentsiamet. uk: Ofgem. From general knowledge: confirm.

**Routes.** Software for licensed suppliers and network operators; a licensed supplier or balance responsible party as partner; national regulatory sandboxes where the regulator runs one.
