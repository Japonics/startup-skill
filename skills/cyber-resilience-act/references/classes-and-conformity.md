# Classes, conformity route, CE marking

## 1. The core function decides

A product is "important" or "critical" only if what the product as a whole is for matches an entry in Annex III or IV. A component does not change the class: an app with an embedded browser view is not a browser (Art. 7(1)). A product has one core function. A separately sold module is judged on its own. [Implementing Regulation (EU) 2025/2392](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025R2392) describes each entry in technical terms: open it before you decide, do not go by the name alone.

| Class | Entries |
|---|---|
| **Important, class I** (Annex III) | identity and privileged access management, access readers; browsers; password managers; software against malware; VPN products; network management; SIEM; boot managers; public key infrastructure and certificate issuance; network interfaces; operating systems; routers, modems, switches; microprocessors, microcontrollers, ASIC and FPGA with security functions; general purpose voice assistants for the home; smart home products with a security function (locks, cameras, baby monitors, alarms); connected toys that interact or locate; wearables that monitor health and are not medical devices, and wearables for children |
| **Important, class II** (Annex III) | hypervisors and container runtimes; firewalls, intrusion detection and prevention; tamper-resistant microprocessors; tamper-resistant microcontrollers |
| **Critical** (Annex IV) | hardware devices with security boxes; smart meter gateways and similar; smartcards and similar, secure elements |
| **Default** | everything else: most apps, games, editors, business tools, SDKs |

Typical founder cases that surprise: a sign-in product for other companies' apps, a team password vault as a browser extension, a VPN app, a camera for the front door, a sleep-tracking ring. The marketing text matters too: whoever sells a "firewall" will be read as one.

## 2. Routes

| Class | What you may do |
|---|---|
| Default | self-assessment, module A (Art. 32(1)) |
| Class I | self-assessment only where harmonised standards, common specifications or a European certificate at level "substantial" or higher are applied in full. For everything they do not cover: notified body, modules B and C, or H (Art. 32(2)) |
| Class II | notified body, B and C, or H, or a certificate where available (Art. 32(3)) |
| Critical | certificate where a delegated act requires it, otherwise as class II (Art. 32(4)) |
| Open source in Annex III | as default, if the technical documentation is public (Art. 32(5)) |

Self-assessment is not a form you tick. You write the technical documentation, test, and sign that the product complies. The signature carries liability.

**Standards: check on the day.** "Harmonised" helps only once the reference is in the Official Journal of the European Union. Open the Commission's page on [CRA standardisation](https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation), then search the Official Journal for the implementing decision that lists references under Regulation (EU) 2024/2847. **Cited:** note number, year and the decision, and check that it covers every requirement you rely on. **Not cited:** a published European standard is still a good guide for the work, but it does not give the presumption of conformity (Art. 27), so class I goes to a notified body for that part.

**Notified bodies:** search the Commission's [list of notified bodies](https://webgate.ec.europa.eu/single-market-compliance-space/notified-bodies) (NANDO) for bodies notified under Regulation (EU) 2024/2847. Ask early for queue, price and which documents they want. Fees for small companies have to take their size into account (Art. 32(6)).

## 3. What the file contains

Annex VII, as a working index: `assets/technical-documentation.md`. In short: description and versions; design, architecture and vulnerability handling with the SBOM; the risk assessment, saying for each requirement of Annex I Part I whether and how it applies; the reasons for the support period; standards used or how you met the requirement without them; test reports; the declaration.

- Ready **before** placing on the market, kept current through the support period (Art. 31(2)).
- Kept at least 10 years after placing, or for the support period if that is longer (Art. 13(13)).
- For products that also fall under the AI Act and other acts named with Art. 12, one file covers all (Art. 31(3)).
- A simplified form for micro and small companies is foreseen (Art. 33(5)). Look for the implementing act with the form on the Commission's [page for small companies](https://digital-strategy.ec.europa.eu/en/policies/cra-msmes). Without it, use Annex VII in full.

## 4. Declaration and CE marking

- **EU declaration of conformity:** contents in Annex V. Template: `assets/declaration-of-conformity.html`. One declaration covers all EU acts that need one (Art. 28(3)). Supply it with the product or supply the short form of Annex VI with the web address of the full one (Art. 13(20)). Languages: those the member state requires (Art. 28(2)).
- **CE marking for software:** on the declaration or on the website that accompanies the product, where it is easy to find (Art. 30(1)). For a device: on the device, or packaging if that is impossible.
- **When:** the CRA declaration and marking come with the main date (Art. 71(2)). Before that day do not put "CE" or "CRA compliant" on an app: there is no basis for it, and it is a misleading claim. A device may already need the CE mark under other acts, such as radio equipment: `regulated-product-check`.

## 5. Order of work for a default product

1. Risk assessment. 2. Gap list against Annex I. 3. Fix. 4. Test and keep the reports. 5. Fill the file. 6. User information and contact point. 7. Lawyer reads scope, class and declaration. 8. Sign. 9. Publish the declaration with the CE mark. For a class I or II product put the notified body before step 3.
