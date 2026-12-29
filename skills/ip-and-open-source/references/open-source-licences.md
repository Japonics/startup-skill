# Open-source licences in a product

Licence summaries follow Choose a License's comparison table and the licence stewards' own FAQs, in our words. The licence text decides, together with how the code is combined and what the user receives. **A lawyer confirms each "keep" decision on a copyleft or custom licence before the product ships.**

## Contents

1. Three facts before anything else
2. Licence families and what each asks
3. What triggers the duties: distribution, and network use
4. How the product ships, and what that means
5. Combining code: where the boundary runs
6. Compatibility in brief
7. Licences that are not open source
8. Attribution and notices
9. SBOM and the inventory
10. What scanners miss
11. Choosing a licence for your own code
12. The Cyber Resilience Act
13. Worked example (made up)

## 1. Three facts before anything else

- **No licence, no permission.** A public repository without a licence file is all rights reserved. Do not use it; ask the author to add a licence.
- **Every licence asks for something.** Even MIT requires keeping the copyright and licence notice. "Permissive" does not mean "nothing to do".
- **Breaking a licence is copyright infringement.** The usual consequence is a demand to comply or stop, and a problem in due diligence. Investors and buyers order a licence scan before a deal.

## 2. Licence families and what each asks

| Family | Licences | Keep notices | State changes | Share source of | Network use triggers duties | Patent grant | Usual risk in a closed product |
|---|---|---|---|---|---|---|---|
| Public-domain-like | CC0-1.0, Unlicense, 0BSD | no | no | nothing | no | no (CC0 expressly excludes patents) | Low |
| Permissive | MIT, BSD-2-Clause, BSD-3-Clause, ISC, BSL-1.0 | yes | no | nothing | no | no express grant | Low |
| Permissive with patent terms | Apache-2.0 | yes, plus the NOTICE file | yes | nothing | no | yes | Low |
| Weak copyleft, file level | MPL-2.0, EPL-2.0 | yes | no | the licensed files you changed | no | yes | Low to medium |
| Weak copyleft, library level | LGPL-2.1, LGPL-3.0 | yes | yes | the library and your changes to it; the user must be able to replace the library | no | LGPL-3.0 yes | Medium, higher in mobile apps and static builds |
| Strong copyleft | GPL-2.0, GPL-3.0 | yes | yes | the whole combined work when you distribute it | no | GPL-3.0 yes | High when shipped to users; usually acceptable when run only on your servers |
| Network copyleft | AGPL-3.0; EUPL-1.2 also treats network provision as distribution | yes | yes | the whole combined work, also when users interact with a modified version over a network | yes | yes | High for SaaS when modified or combined |

From the comparison table: Apache-2.0, MPL-2.0 and EUPL-1.2 do not grant trademark rights. All licences in the table allow commercial use: none of them forbids selling.

**MPL-2.0 in a sentence** (Mozilla's FAQ): changes to MPL files stay under the MPL and their source is made available; new files of your own with no MPL code can be under any licence, also when combined or statically linked into a proprietary program; when distributing an executable you tell recipients where to get the source of the MPL parts.

## 3. What triggers the duties: distribution, and network use

Copyleft duties in the GPL family start when you **distribute** (the GPL says "convey") a copy to someone else. Running software on your own servers for your own users is not distribution under the GPL. That is the gap the AGPL closes: if you run a **modified** version and users interact with it over a network, you must offer them the source.

| Act | GPL | AGPL | LGPL | MPL |
|---|---|---|---|---|
| Use internally, unmodified or modified | no duty | no duty | no duty | no duty |
| Run on your server for customers, unmodified | no duty | no source duty arises from modification, but see section 5 on combination | no duty | no duty |
| Run on your server, modified or combined | no duty | offer source of the modified work to users | no duty | no duty |
| Ship a copy to users or customers | source of the combined work under the GPL | same, plus the network clause | library source, relinkability | source of MPL files |

The FSF's own FAQ is the reference for these readings. Read https://www.gnu.org/licenses/gpl-faq.html for the questions on aggregation, linking and network use before taking a decision on a GPL component.

## 4. How the product ships, and what that means

| How it reaches users | Distribution? | Consequence |
|---|---|---|
| SaaS, server side only | No | GPL components on the server are usually acceptable. AGPL components need a decision |
| JavaScript and assets sent to the browser | Yes, the browser receives a copy | Front-end dependencies are distributed. "We are SaaS" does not close the subject (cookbook) |
| Mobile app from an app store | Yes | GPL is risky; LGPL needs care because users cannot easily relink; app store terms can conflict with copyleft |
| Desktop app, CLI, SDK, browser extension | Yes | Same |
| On-premise install, Docker image, virtual appliance handed to a customer | Yes | Everything in the image is distributed, including the operating system layers: keep notices and source offers for them |
| Firmware in a device | Yes | GPL-3.0 adds installation-information duties for consumer devices |
| Internal tools, CI, build scripts, test frameworks | No | Their licences rarely matter for the product. Mark them "build only" |

## 5. Combining code: where the boundary runs

The hard question with GPL and AGPL is whether your code and theirs form one work.

- **Usually one work:** linking a library into your program, importing it as a module, copying its source into yours, forking it.
- **Usually separate works:** running it as its own process or container and talking to it over a network API, a socket or the command line with a general-purpose interface; using a database server, a message broker, an operating system.
- **Grey:** plugins, tightly coupled services designed only to work together, wrappers written to get around the licence.

For an AGPL service that runs separately and unmodified (a database, an analytics server), the cookbook's tool result is "possible, with the boundary written down": record the version, that it is unmodified, and how your code talks to it. If you modify it, publish your changes to it. If you link to an AGPL library inside your application, stop and take the one concrete case to a lawyer: library, licence, how it is connected, what the user receives.

Many AGPL projects are dual-licensed: the vendor sells a commercial licence. Get the price early.

## 6. Compatibility in brief

- Permissive code can go into anything. Keep its notices.
- Apache-2.0 code can be combined into GPL-3.0 works. The FSF's licence list treats Apache-2.0 as incompatible with GPL-2.0-only because of its patent terms: check the list at gnu.org before mixing them.
- MPL-2.0 code can be combined with GPL-family code through its secondary licence clause unless the file carries the "Incompatible With Secondary Licenses" notice (Mozilla FAQ). It can sit with Apache-2.0 code in one program.
- GPL-2.0-only and GPL-3.0 are not compatible with each other; "GPL-2.0-or-later" is.
- EUPL-1.2 lists compatible licences in its appendix, among them GPL-2.0, GPL-3.0, AGPL-3.0, LGPL, MPL-2.0, EPL and OSL: a work combining EUPL code with code under one of them may be distributed under that licence (European Commission, EUPL introduction).
- The Apache Software Foundation's policy is a useful second opinion for a closed product, since it too must not ship copyleft: it allows MIT, BSD, ISC, Apache and similar; allows MPL, EPL, CDDL and CC-BY only in binary form with a label; and excludes GPL, AGPL, LGPL, SSPL, BUSL and non-commercial licences.

## 7. Licences that are not open source

"Source-available" licences let you read the code and restrict what you may do. They need a lawyer or the vendor's written answer, not a guess.

| Licence | Restriction in outline |
|---|---|
| Business Source License (BUSL-1.1) | Production use limited by the licensor's terms until a change date, after which it converts to an open licence |
| Server Side Public License (SSPL) | Offering the software as a service requires releasing the whole service stack |
| Elastic License, Confluent Community License, Functional Source License and similar | No offering as a competing managed service, or no competing use |
| Creative Commons NonCommercial (CC BY-NC) | No commercial use. Common on datasets, images and model weights |
| "Free for personal use" fonts and icons | Not for a business |
| Custom or "all rights reserved" | Ask |

## 8. Attribution and notices

What to do for everything that ships:

- Keep each component's copyright notice and licence text. For Apache-2.0 also the NOTICE file content, and a note of changes if you modified it.
- Ship a "third-party notices" or "open-source licences" screen or file: in the app's settings, in the installer, in the documentation, or at a URL for web front ends.
- Generate it from the lockfile in the build, so that it cannot go stale. Most ecosystems have a tool for this.
- For copyleft components that ship: the source, or a written offer of it, as the licence prescribes.
- Minified front-end bundles often strip licence comments. Configure the bundler to keep them or to emit a separate licences file.

## 9. SBOM and the inventory

A software bill of materials is a machine-readable list of components with versions and licences.

- **GitHub** (documentation): repository, Insights, Dependency graph, Dependencies tab, "Export SBOM". The file is in SPDX format and lists dependencies with versions, package identifiers, licences and transitive paths. It reflects the dependency graph at that moment. There is also a REST endpoint, and Actions that produce SPDX or CycloneDX files in CI.
- **`scripts/license_inventory.py`** reads that export, CycloneDX files, lockfiles and installed package metadata, and sorts components into the families above.
- Keep the SBOM of each release. Customers in regulated sectors ask for it, and the Cyber Resilience Act makes it part of a manufacturer's documentation.

An inventory states: repository and commit, date, method, what was scanned and what was not (vendored code, container base images, front-end bundles from a CDN).

## 10. What scanners miss

- Code copied from forums, blog posts and gists. Content on some Q&A sites is under share-alike Creative Commons licences.
- Code suggested by AI assistants that reproduces a licensed fragment. Turn on the assistant's public-code filter where it has one, and run a snippet-level scan before a large deal.
- Vendored directories and single files copied into the tree with their header removed.
- Fonts, icon sets, stock images, illustrations, sounds.
- Datasets and pre-trained model weights. Their licences often restrict commercial use or impose share-alike terms, and a model's licence is separate from its code's.
- Container base images and system packages.
- A dependency that changes licence in a new version. Pin versions and read release notes of the important ones.

## 11. Choosing a licence for your own code

First: only license what the company owns (Part A), and decide what the company wants from publishing.

| Goal | Licence to consider | Trade-off |
|---|---|---|
| Widest adoption, including by companies | MIT, or Apache-2.0 if patents matter | Anyone can take it closed, competitors included |
| Changes to your files come back, but users can build closed products around it | MPL-2.0 | File-level only |
| A European licence with legal texts in all EU languages | EUPL-1.2: 23 language versions of equal value, OSI-approved, covers network use, interpreted under EU law | Less known outside Europe |
| Nobody offers it as a competing closed service | AGPL-3.0, often with a paid commercial licence alongside | Many companies ban AGPL, which narrows adoption. Dual licensing requires owning all rights, so outside contributors must sign a contributor agreement |
| Publish to be read and audited, not reused commercially | A source-available licence | Not open source. Say so plainly: calling it open source damages trust |
| Documentation and articles | CC BY 4.0. Creative Commons advises against its licences for software | |
| Blank templates and checklists | CC0 | |

Practical steps: add a LICENSE file with the full text and an SPDX identifier in the manifest; add a NOTICE or README line on trademarks (the licence does not give a right to the name); decide on contributions before the first one arrives. A licence already granted cannot be withdrawn from those who received the code under it: a later change applies to new versions only.

## 12. The Cyber Resilience Act

Regulation (EU) 2024/2847 covers products with digital elements made available on the EU market. Its duties start in stages: Art. 71 names a day for the reporting duties (Art. 14) and a later one for the main obligations. Open the [current text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847), compare both with the day of your release, and look for amendments. A stage that has started is a duty now. One that has not goes into the release plan with its date. It contains specific rules for free and open-source software and for the organisations that steward it. Whether a given SaaS, app or library is covered, and in which role, is a question for a lawyer: `regulated-product-check` has the screen. For this skill the practical link is the SBOM and a vulnerability-handling process for dependencies.

## 13. Worked example (made up)

A team in Tallinn builds a mobile photo editor with a cloud sync service.

| Component | Licence | How used | Ships? | Class | Decision |
|---|---|---|---|---|---|
| Image filter library | GPL-3.0 | linked into the app | yes | strong copyleft | Replace with an MIT alternative before launch: four days of work |
| HTTP client | Apache-2.0 | linked | yes | permissive | Keep; add to notices with NOTICE content |
| Analytics server | AGPL-3.0 | separate container, unmodified, called over HTTP | no | network copyleft | Keep; boundary written down; version pinned |
| UI font | "free for personal use" | bundled | yes | not open source | Replace or buy a licence |
| Snippet from a forum answer | share-alike Creative Commons | pasted into a helper | yes | unknown to scanners | Rewrite |

Every name in this example is invented.
