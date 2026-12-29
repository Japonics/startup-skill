# Scope and roles

[Regulation (EU) 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847), the Cyber Resilience Act ("CRA"). Commission guidance means the notice [C/2026/6013](https://eur-lex.europa.eu/eli/C/2026/6013/oj): it explains how the Commission reads the law and does not bind courts. Points in brackets are its numbered paragraphs.

## 1. The four questions

A product is in scope when all four answers are yes.

1. **Is it software or hardware supplied to users**, or a component sold on its own (Art. 3(1))?
2. **Does it have a direct or indirect data connection** to a device or network in its intended or foreseeable use (Art. 2(1))? Almost every app has one: sign-in, update check, sync, opening a downloaded file.
3. **Is it made available in the Union in the course of a commercial activity** (Art. 3(22))? Paid or free. A company's free app counts.
4. **Is no exclusion met** (section 4)?

Company size is not a question. A two-person company is a manufacturer like any other.

## 2. Where software startups fall

| What you ship | In scope? | Why, and what to watch |
|---|---|---|
| Web app used only in a browser, also as a progressive web app | No, on its own | Nothing is supplied to the user's system for execution (points 20, 21). It changes with the first thing to install |
| API only | No, on its own | Same reason. A client library or command line tool you publish for it is checked separately |
| Mobile or desktop app, including a web page packed as an app | Yes | Installed and run by the user (point 20) |
| Browser, editor or office extension | Yes | Downloaded and run on the user's system. A password manager as an extension is an important product: `classes-and-conformity.md` |
| Server part of your app or device | Yes, as part of the product | If it meets both tests in section 3 |
| Self-hosted software, container image, on-premises edition | Yes | The customer runs it |
| Library, SDK, package offered commercially | Yes, as a product of its own | It is a component placed on the market separately. Open source: `open-source.md` |
| Source code licensed to a customer | Yes | Supplying source under a licence is making available. Sample and demo snippets are not (points 22 to 24) |
| Bespoke software for one client | Usually yes | The client gets a product. Ask who is the manufacturer: the name it is offered under decides (section 5). Some requirements may be agreed differently for tailor-made products and business users (Annex I Part I (2)(b), Part II (8)) |
| Device with firmware, with its companion app | Yes, together | App and device that only make sense together are one product (point 25) |
| AI product | By the same questions | A chat page in a browser: no. An AI app, extension, local agent or device: yes. A high-risk AI system in scope of both acts: Art. 12 links the two, and `ai-act-check` covers the other half |
| Tool used only inside your company | No | Not supplied to anyone |
| Beta or test version | Yes, with room | Unfinished software may be made available for a limited testing period if a visible sign says it does not comply and is only for testing. It still needs a risk assessment before (Art. 4(3), recital 37) |

One company often has several products: the iOS app, the Android app and the desktop edition can be separate ones, and so can editions with different features (points 13 to 15). List each. A shared risk assessment for the common parts saves work.

## 3. When the cloud part belongs to the product

The law calls it **remote data processing**. Both tests must be met (Art. 3(2), guidance section 8):

1. **Without it, the product could not perform one of its functions.** Any function counts: sign-in, sync, configuration, setting up a device, a remote command. Usage statistics for the maker do not.
2. **You designed and developed it, or someone did so under your responsibility.** Your own code on rented infrastructure passes this test. A standard service of another company does not.

| Case | Result |
|---|---|
| Your API behind the mobile app | part of the product: assess and document it |
| Rented servers or a managed platform that run your code | your code is part of the product, the platform is a dependency whose risk you assess |
| A third-party sign-in, payment, maps or AI model service | a component from a supplier: check it with care (Art. 13(5)), it is not your remote data processing |
| Systems behind the API that never talk to the product directly | outside, but their failure or compromise goes into the risk assessment |
| Your marketing site, HR tools, build pipeline | outside. The build pipeline still matters for safe updates |

For these parts you may reuse what you already have: contracts and service levels of the host, certificates, evidence made for NIS2.

## 4. Exclusions

| Excluded | Provision |
|---|---|
| Medical devices and in vitro diagnostics under Regulations (EU) 2017/745 and 2017/746 | Art. 2(2)(a), (b) |
| Vehicles and their systems under Regulation (EU) 2019/2144 | Art. 2(2)(c) |
| Two- and three-wheelers and quadricycles under Regulation (EU) 168/2013, but not L1e vehicles designed to pedal | Delegated Regulation (EU) 2025/1535 |
| Products certified under the aviation Regulation (EU) 2018/1139 | Art. 2(3) |
| Marine equipment under Directive 2014/90/EU | Art. 2(4) |
| Identical spare parts | Art. 2(6) |
| Made or changed only for national security or defence, or to process classified information | Art. 2(7) |

Read them narrowly. A wellness app that is not a medical device is inside. An accessory for a car that is not type-approved under that regulation is inside. An electronic health record system stays inside, but Regulation (EU) 2025/327 lets its maker show conformity through the procedure of that act: a specialist case.

## 5. Which role

| Role | You are it when | Main duties |
|---|---|---|
| Manufacturer | you develop the product, or have it developed, and market it under your name, paid or free (Art. 3(13)) | all of Arts 13 and 14 |
| Manufacturer by brand | you put your name or brand on someone else's product (Art. 21) | the same |
| Manufacturer by change | you substantially modify a product and make it available (Arts 21, 22) | the same, for the changed part or the whole |
| Importer | you are in the Union and place on the market a product under the name of someone outside it (Art. 3(16)) | check before placing, put your contact on it, keep papers, inform (Art. 19) |
| Distributor | you pass it on without changing its properties (Art. 3(17)) | check marks and papers, stop and inform (Art. 20) |
| Authorised representative | a manufacturer gave you a written mandate (Art. 18) | what the mandate says. It cannot cover the design duties |
| Open-source steward | see `open-source.md` | light duties of Art. 24 |

White label: the company whose name the user sees is the manufacturer. The developer behind it is a supplier who will be asked for documents, so settle in the contract who holds the technical file, who watches for vulnerabilities, who reports and how fast. An app store is not automatically the importer of your app: do not count on it to take over any duty.

A company outside the Union has the same duties for its products here.

## 6. When is it "placed", and what about the version I ship today?

For downloaded software the Commission sees one moment: the first time that software is offered for supply. Later downloads and non-substantial updates keep that date (points 13 to 15). Record the day per product: a store listing or a release page is good evidence.

- **Placed before the day in Art. 69(2), not substantially modified on or after it:** only the reporting duty applies (Art. 69(2), (3)). That day is the main date: read it in the act.
- **Substantially modified on or after that day:** everything applies to the modified product.

**Substantial** means that the change affects compliance with the essential requirements or changes the purpose for which the product was assessed (Art. 3(30)). Security fixes usually are not substantial. Ask four things about each release: does it bring new ways of attack, new attack scenarios, a higher likelihood, a bigger impact? If yes, and the risk assessment did not foresee it, treat it as substantial. So write the roadmap into the risk assessment early (guidance section 4.3).

A SaaS-like product with monthly releases will hardly get through a year after the main date without such a change. Do not plan on the old-product rule.

## 7. NIS2 next to it

The CRA is about products, Directive (EU) 2022/2555 (NIS2) about organisations. A cloud service that is not part of a product may fall under NIS2, in general from medium size (recital 12). Both can apply: an app maker that also runs a larger cloud service. `regulated-product-check` screens NIS2. A small company meets NIS2 mostly as a supplier: customers send questionnaires, and the documents of this skill answer much of them.
