# The country layer

Load this in workflow step 2 and again in step 4. This is the home of the marketing-consent rules: `privacy-policy`, `waitlist` and `customer-interviews` follow it. Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer.

## Contents

1. EU base
2. Marketing: the table
3. Notes by country
4. Children: age of consent for online services
5. Checkout wording fixed by law
6. Job applications and images
7. Any other country

## 1. EU base

- **[ePrivacy Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32002L0058), Art. 13(1).** Marketing by automatic calling machine, fax or electronic mail needs prior consent. "Electronic mail" covers email and SMS.
- **Art. 13(2), the existing-customer exception.** All conditions together: you obtained the address yourself, from a customer, in the context of a sale; you market your own similar products or services; the person could object, free and easily, when the address was collected; and again in every message.
- **[CJEU C-654/23](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0654) (Inteligo Media).** A free account that opens the way to paid content can count as "in the context of the sale". Where all conditions of Art. 13(2) are met, the sending needs no separate basis from GDPR Art. 6(1), because of GDPR Art. 95: do not add "legitimate interests" next to it. Keeping the address, proof and suppression list are other purposes and keep their own basis. Read the case narrowly: it concerned a publisher's free account with a newsletter as part of the service. [CNIL](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique) says that an account opened without buying anything is not enough. So for free accounts the safe answer is consent, and the exception only after a lawyer in that country agrees. A waitlist or a downloaded guide is not a sale.
- **The exception exists only where national law has it.** Poland has none in Art. 398: there it is always consent, C-654/23 or not.
- **Art. 13(3).** For phone calls by a person each country chooses opt-in or opt-out.
- **Art. 13(5).** Paragraphs 1 and 3 protect natural persons. For companies each country decides. This is where the national rules differ most.
- **CJEU C-102/20.** Advertising placed in an inbox to look like email is also "electronic mail for direct marketing".

## 2. Marketing: the table

| | Email and SMS to individuals | Email to companies and named work addresses | Existing-customer exception | Marketing calls by a person | Provision |
|---|---|---|---|---|---|
| pl | Prior consent | Prior consent: the text protects every subscriber or end user, companies included | None in the text of Art. 398 | Prior consent | [Electronic Communications Law](https://api.sejm.gov.pl/eli/acts/DU/2024/1221/text.pdf), Art. 398, 400 |
| de | Prior express consent | Prior express consent | Yes, § 7(3), four conditions | Consumers: prior express consent, documented. Others: at least presumed consent | UWG [§ 7](https://www.gesetze-im-internet.de/uwg_2004/__7.html), [§ 7a](https://www.gesetze-im-internet.de/uwg_2004/__7a.html) |
| fr | Prior consent | Information and opt-out, if the message relates to the person's profession | Yes | Consumers: prior consent, valid for one year at most. Professionals: opt-out | [CPCE](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070987/) Art. L34-5; [Code de la consommation](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006069565/) Art. L223-1 |
| nl | Prior consent | Prior consent, unless the company published the address for this purpose | Yes, Art. 11.7(4), for electronic messages | Natural persons, sole traders included: prior consent | [Telecommunicatiewet Art. 11.7](https://wetten.overheid.nl/jci1.3:c:BWBR0009950&artikel=11.7) |
| ee | Prior consent, to GDPR standard | Allowed with a clear opt-out in every message | Yes, for people and companies | § 103¹ does not apply to live voice calls: check the other rules | [Electronic Communications Act](https://www.riigiteataja.ee/akt/ESS) § 103¹ |
| uk | Prior consent for individual subscribers, sole traders included | Not covered by regulation 22 for corporate subscribers. UK GDPR still applies to a named person: identify yourself, honour objections | Yes, also for negotiations for a sale | Opt-out: do not call people who objected or are on the register | PECR regulations [21](https://www.legislation.gov.uk/uksi/2003/2426/regulation/21) and [22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22) |

Who enforces: Poland, the President of UKE for Art. 398 and 399 and the President of UODO for the personal data; Germany, competitors, associations and the authority of the federal state; France, CNIL and, for calls, DGCCRF; the Netherlands, ACM; Estonia, AKI; the UK, the Information Commission (still called ICO). Find the current contact in `official-sources.md`.

Serving several countries: use the strictest line for everyone, or record the country and branch the form. Branching needs maintenance. For a team without a developer recommend the strictest line.

## 3. Notes by country

**Poland (pl).** Art. 398(1) bans using automatic calling systems and end devices to send commercial information without prior consent. Art. 398(2): giving an electronic address for the purpose of receiving commercial information can be that consent, so a single-purpose newsletter form works without a checkbox. Art. 400 applies data protection rules to obtaining it. There is no existing-customer exception in the text: do not carry the German or EU rule over. A message "may we send you an offer" can itself be read as commercial information: ask a lawyer before building outreach on it. Older forms often carry separate consents citing repealed provisions (Art. 10 of the 2002 Act on electronic services, Art. 172 of the old Telecommunications Law): replace them. Three consequences: a fine by the President of UKE, measured by yearly revenue with an alternative fixed ceiling (read both in Art. 446(5)); a petty offence, prosecuted at the request of the person who got the message (Art. 448); an act of unfair competition, for competitors (Art. 398(4)). UODO supervises the personal data behind the message.

**Germany (de).** § 7(3) UWG allows email to existing customers only if the address came from the sale of goods or a service to that customer, you advertise your own similar offers, they have not objected, and they were told about the right to object at collection and in every message. § 7a: for calls to consumers, keep proof of consent five years from giving and after each use. The data protection authorities (DSK guidance on direct marketing) call for double opt-in with a log that includes the wording. A stored IP address is not enough. An email confirmation does not prove consent for a phone number. Warning letters from competitors and associations are a common risk.

**France (fr).** Consumers cannot be called for marketing without prior consent, except where the call concerns a contract in progress and relates to it, or press subscriptions (Art. L223-1, [CNIL](https://cnil.fr/fr/prospection-commerciale-par-telephone-hors-automate-dappel-quelles-sont-les-regles)). The request names the caller, the kind of goods or services, a validity of at most one year with no silent renewal, the right to withdraw at any time and the right to obtain the proof. Keep the proof at least three years from collection. A decree sets these details and the permitted hours: CNIL's page links it, read it there. For email CNIL says accepting general terms is not consent. Read Art. L34-5 on Légifrance in a browser and compare it with CNIL's page.

**Netherlands (nl).** Art. 11.7(1): electronic messages for commercial, idealistic or charitable purposes need consent that the sender can prove, whoever the end user is. Exceptions for business recipients (paragraph 3): an address they published for this purpose, used that way, or a recipient outside the EEA. Paragraph 2 extends the consent rule to phone calls to natural persons, and requires an offer to object in every call. The customer exception in paragraph 4 departs only from paragraph 1, so do not use it for calls. Many guides describe other rules for calls to customers: trust the article, not the guide.

**Estonia (ee).** § 103¹(1): people, only with prior consent that meets the GDPR. (2): legal persons, with an opt-out over an electronic network each time. (3): buyers, similar products, opt-out at first collection and each time. (5): the sender proves consent. (6): not for multi-party voice calls in real time. Read the Estonian text: the English translation can lag behind. A decision of the Estonian authority (in the EDPB register) found a breach of GDPR Art. 7(3) where one person had several profiles and unsubscribing in one did not stop messages from the others: apply an opt-out to the address, not to the profile.

**United Kingdom (uk).** Outside the EU. Regulation 22 covers "individual subscribers". Its customer exception includes negotiations for a sale, and charities have one of their own (22(3A)). PECR breaches carry penalties under the Data Protection Act 2018 (PECR regulation 31 and Schedule 1; ceiling in section 157 of the Act). Service or marketing consent collected for UK people does not cover people in the EU, and the reverse. Read the ICO's guidance on electronic mail marketing in a browser.

## 4. Children: age of consent for online services

GDPR Art. 8 applies when an online service is offered directly to a child **and** the legal basis is consent. Below the age, the holder of parental responsibility gives or authorises the consent, and you make reasonable efforts to verify it.

| Country | Age | Source and note |
|---|---|---|
| EU default | 16 | GDPR Art. 8(1). A country may go down to 13 |
| pl | 16 | The [Personal Data Protection Act](https://api.sejm.gov.pl/eli/acts/DU/2019/1781/text.pdf) sets no lower age |
| de | 16 | No lower age found in the BDSG: default applies. Confirm with a lawyer |
| fr | 15 | [Loi Informatique et Libertés](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000886460) Art. 45. Below 15 the child **and** a parent consent together (CNIL) |
| nl | 16 | Default. [UAVG Art. 5](https://wetten.overheid.nl/jci1.3:c:BWBR0040940&artikel=5) also asks for a legal representative's consent under 16 where Art. 8 GDPR does not apply. From 12 the child can withdraw consent (Art. 5(3)) and use data rights alongside the representative (Art. 5(4)) |
| ee | 13 | [Personal Data Protection Act](https://www.riigiteataja.ee/akt/IKS) § 8 |
| uk | 13 | [UK GDPR Art. 8(1)](https://www.legislation.gov.uk/eur/2016/679/article/8) |

The age for consent is not the age for making a contract. That is national contract law (Art. 8(3)) and usually higher. A paid subscription bought by a minor is a question for a lawyer. More in `special-cases.md`.

## 5. Checkout wording fixed by law

CRD Art. 8(2): the button carries only the words below or an equally clear wording that says the order obliges the person to pay. If not, the consumer is not bound. Only the words **on the button** count, not the text around it (CJEU C-249/21). It applies even if the duty to pay arises later, on a condition (CJEU C-400/22), so a trial that turns into a paid plan needs it at the start.

| Language | Words in the directive | Also widely used, clear in our view |
|---|---|---|
| English | order with obligation to pay | Pay now; Buy now |
| Polish | zamówienie z obowiązkiem zapłaty | Zamawiam i płacę; Kupuję i płacę |
| German | zahlungspflichtig bestellen | kostenpflichtig bestellen; Jetzt kaufen |
| French | commande avec obligation de paiement | Commander et payer |
| Dutch | bestelling met betalingsverplichting | Bestellen en betalen |
| Estonian | tellimus koos maksekohustusega | Telli ja maksa |

The second column gives the words of each language version of [the directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0083). The third column is our judgement: a lawyer confirms it for the market. Not acceptable: "Continue", "Confirm", "Subscribe", "Complete booking", "Start free trial" for a trial that becomes paid without another step.

National rules: Poland, [Consumer Rights Act](https://api.sejm.gov.pl/eli/acts/DU/2026/1244/text.pdf) Art. 17(2) to (4), no contract without it. Germany, [BGB § 312j](https://www.gesetze-im-internet.de/bgb/__312j.html)(3) and (4). United Kingdom, Consumer Contracts Regulations 2013, regulation 14. For online contracts EU law also asks for a withdrawal function on the site (CRD Art. 11a). It binds the company through the national act: look for it among the transposition measures of Directive (EU) 2023/2673 on EUR-Lex. If the country has none, build the function anyway and tell the lawyer. Germany has a cancellation button for subscriptions (BGB § 312k). Both belong to `returns-and-refunds`.

## 6. Job applications and images

- **Everywhere in the EU, pay history.** An employer does not ask applicants what they earn or earned, in the form, the interview or through a recruiter ([Directive (EU) 2023/970](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023L0970) Art. 5(2)). A question about expected pay is a different thing. The directive works through national law: look for the act in the country, and leave the question out everywhere, act or not. Art. 5(1) also gives applicants information about the starting pay or its range: `first-hire`.
- **Poland, applications.** [Labour Code](https://api.sejm.gov.pl/eli/acts/DU/2026/1245/text.pdf) Art. 22¹ lists what an employer asks for: name, date of birth, contact details, and education, qualifications and employment history where the job needs them. The history excludes information on pay in the current and earlier jobs (Art. 22¹ § 1(6)); consent of the candidate is no way around it. Take the newest consolidated text on ISAP. Anything else rests on consent (Art. 22¹a), and refusing it must not harm the candidate. Sensitive data only on the candidate's own initiative (Art. 22¹b).
- **Germany, applications.** BDSG § 26 covers applicants. Consent is judged with the dependence in mind and is given in writing or electronically. § 26(1) is in doubt because of the CJEU's judgment on a similar state law (C-34/21): lawyer to confirm.
- **Everywhere.** Never require date of birth, photo, marital status, nationality or gender on a form. Equal treatment law is stricter than privacy law here.
- **Images.** Germany: KunstUrhG § 22, consent of the person shown; presumed if they were paid to pose. Poland: Copyright Act Art. 81(1), permission of the person shown; not needed if they were paid and made no reservation. In every country a recognisable photo is also personal data.

## 7. Any other country

1. Find the national version of ePrivacy Art. 13: search the authority's site for "direct marketing" and "electronic mail" in the local language. In some countries a telecoms or consumer authority enforces it.
2. Answer five questions: people, companies, existing customers, phone, proof. Note the provision for each.
3. Find the Art. 8 GDPR age on the data protection authority's site.
4. Take the button wording from the country's language version of CRD Art. 8(2) on EUR-Lex.
5. Until all are answered: consent for everything, double opt-in, age 16.
6. Ask a lawyer in the country to confirm the five answers in one short email.
