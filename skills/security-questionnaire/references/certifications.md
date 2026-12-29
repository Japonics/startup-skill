# Certificates and reports: what they are, and whether to buy one

Prices, durations, versions and lists of accepted standards change and are left out. Ask at least two bodies for an offer, and open the page of the scheme before you recommend it.

## Contents

1. First the decision
2. ISO/IEC 27001 and SOC 2 side by side
3. National and sector schemes
4. Steps between nothing and a certificate
5. What it costs besides the fee
6. Warning signs when buying
7. How to write about it

## 1. First the decision

Do not start because a questionnaire has the box. Start when one of these is true:

- A named customer will sign, or renew, **on condition** that you have it. In writing, with the date and the scope it accepts.
- Three or more serious buyers in the last six months stopped at this point (rule of thumb).
- The law or the market requires it: health data in the cloud in Germany, health data hosting in France, parts of the car industry, some public buyers.

And all of these:

- The minimum programme has run for some months and leaves traces.
- One person has time for it every week, for good. A certificate is a yearly duty, not a project.
- The deal pays for it. Compare fee, tools, adviser and founder's time with the margin of the contracts that depend on it (`runway-and-unit-economics`).

Otherwise the answer is "No, and here is what we do", with a date for the next decision. Ask the customer which of these it accepts in the meantime: overview, CAIQ, summary of an independent test, a clause that promises certification by a date *if* the contract reaches a certain size. Do not promise that date without knowing the work.

Write the decision down: who asks, which scheme, which scope, cost, date, who decided.

## 2. ISO/IEC 27001 and SOC 2 side by side

| | ISO/IEC 27001 | SOC 2 |
|---|---|---|
| What it is | An international standard for a management system for information security. The result is a certificate | A report by an accountant on your controls, under the rules of the American institute of certified accountants (AICPA). Not a certificate |
| Who checks | A certification body, which should itself be accredited by the national accreditation body | An independent audit firm of certified public accountants |
| What is examined | How you find risks, choose measures, check and improve them, within a scope you define | Controls for the trust services criteria: security, and if chosen availability, processing integrity, confidentiality, privacy |
| Kinds | One, with regular audits after the first | Type 1: design of the controls at a date. Type 2: whether they worked over a period |
| Who asks for it | Europe, Asia, public buyers | United States, and European companies with American owners |
| What the customer sees | Certificate, scope, sometimes the statement of applicability | The full report, under a confidentiality agreement |
| Good first choice when | Most customers are European | Most of the revenue is American |

If your customers are European, SOC 2 is rarely the first step. Many controls overlap, so the second one costs less than the first.

Criteria and standards are revised. Ask the auditor or certification body which version applies to your period, and look at the [AICPA page on SOC](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services) or the [ISO page of 27001](https://www.iso.org/standard/27001).

**Scope is everything.** A certificate for "administration of the office in X" says nothing about the product. The scope must name the product, the place and the team the customer cares about.

## 3. National and sector schemes

| Scheme | Country and buyers | What it is | For a team of 1 to 10 |
|---|---|---|---|
| **Cyber Essentials** and **Plus** | UK. Central government and NHS buyers must require it, or equal controls, for certain contracts (PPN 014) | Five technical controls. Basic: a self-assessment that an assessor marks. Plus: tested by an independent party | The most realistic certificate for a small company. Useful for UK public and large customers |
| **BSI C5** | Germany. Public sector, and **by law** health and social data in cloud services: care providers, health insurers and their processors may use a cloud service only with a current C5 report of the body that processes the data, or an accepted equal ([Social Code V, § 393](https://www.gesetze-im-internet.de/sgb_5/__393.html)(3), (4)). Type 2 is the rule; paragraph 4 says for how long type 1 is enough for a new system | Criteria for cloud services, examined by auditors. The result is a report, for a date (type 1) or a period (type 2) | Heavy. For a health product this decides whether you can sell in Germany at all: ask a lawyer whether the host's report is enough or your application needs its own. For others: ask if the host's report covers it |
| **ISO 27001 on the basis of IT-Grundschutz** | Germany, public bodies | The BSI's own method | Only on demand |
| **CyberRisikoCheck** (DIN SPEC 27076) | Germany | A structured interview with a report and a score. Not a certificate | A good first look from outside |
| **TISAX** | Car industry, led by Germany | Assessment on the VDA ISA catalogue by approved providers, results shared on the ENX platform | Only if a car maker or its supplier asks. It names the level |
| **SecNumCloud** | France, sensitive public data | Qualification of cloud services by the national agency | Not realistic for a small team. Host with a qualified provider if needed. The [agency's page](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/) lists what is qualified |
| **HDS** | France. Whoever hosts health data from prevention, diagnosis, care or social follow-up for care providers or patients needs a certificate (Public Health Code, art. L.1111-8, explained by the national digital health agency) | Certification of the host | Usual way: a certified host. Ask a lawyer whether your own service counts as hosting |
| **NEN 7510** | Netherlands, health care | Information security in care | Asked by hospitals and their software suppliers |
| **E-ITS** | Estonia, public bodies and essential services | National standard, compatible with ISO/IEC 27001 according to the state authority | Asked down the chain |
| **CyberFundamentals** | Belgium | Levels Small, Basic, Important, Essential | A free, readable step ladder, also outside Belgium |
| **Poland** | Entities under the national cybersecurity act | Buyers usually ask for ISO/IEC 27001 | Look at the [ministry's page on the duties](https://www.gov.pl/web/cyfryzacja/nowelizacja-ustawy-o-krajowym-systemie-cyberbezpieczenstwa-ksc---obowiazki-podmiotow-kluczowych-i-waznych) for the standards it accepts, and whether a national certificate exists |
| **CSA STAR level 1** | International, cloud | Published self-assessment with CAIQ | Costs time, not a certificate, honest if the answers are |

An EU-wide certificate for cloud services has been in preparation for years. The Commission's [questions and answers on the cybersecurity package](https://digital-strategy.ec.europa.eu/en/faqs/cybersecurity-package-questions-answers) and ENISA's pages say whether a scheme can be used. If none can, do not wait for it.

## 4. Steps between nothing and a certificate

1. Minimum programme, evidence register, overview.
2. A look from outside: CyberRisikoCheck, Cyber Essentials, or an experienced person for two days.
3. CAIQ self-assessment.
4. Independent penetration test with a letter.
5. ISO/IEC 27001 with a narrow, honest scope, or SOC 2 type 1 and then type 2.

Each step can be shown to customers. Stop where the questions stop.

## 5. What it costs besides the fee

- Preparation: policies, risk method, internal audit, management review, records. For a small team count in months, part time (rule of thumb).
- Tools: you may need central device management, logging, a ticket system.
- Speed: changes need a trace.
- Every year: audits, renewed evidence, updates of the standard.
- A certificate you lose or let expire must be reported to customers whose contract requires it.

## 6. Warning signs when buying

- "Certified in two weeks", "guaranteed pass", or the adviser and the auditor are the same people.
- A certificate without an accreditation mark, or from a body you cannot find in the register of a national accreditation body ([members of European co-operation for Accreditation](https://european-accreditation.org/about-ea/ea-members/), outside Europe [IAF](https://www.iaf.nu/)). Large buyers reject it. Check before you sign.
- A tool that writes evidence of things that never took place. The AICPA's own page on SOC carries warnings about tool vendors: read it before you buy.
- A multi-year contract before the first audit.
- Policies delivered ready to sign, which nobody in the company has read.

## 7. How to write about it

| Situation | Write | Do not write |
|---|---|---|
| Nothing yet | "We hold no certificate. This is what we do" | "ISO 27001 aligned" without being able to show the mapping |
| Working on it | "We are preparing for ISO/IEC 27001. No audit has taken place" | "ISO 27001 in progress" next to a logo |
| Provider has it | "Hosted by [provider], which holds [certificate] for its services" | "ISO-certified infrastructure" as a headline for your product |
| SOC 2 | "SOC 2 type 2 report for [period], available under a confidentiality agreement" | "SOC 2 certified" |
| Certificate | Standard, scope, body, number, validity | The logo of ISO |

A false claim of certification is misleading advertising as well as a false answer: see `honest-marketing`.
