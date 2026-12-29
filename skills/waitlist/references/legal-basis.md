# The legal ground of a waitlist in Europe

This file is general information. Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer. The home of the marketing-consent rules is `consent-and-forms`.

## Contents

1. Two layers of law
2. What valid consent needs
3. Why double opt-in
4. Proof of consent
5. How long to keep what
6. The existing-customer exception does not fit a waitlist
7. Country table: pl, de, fr, nl, ee, uk, other
8. Writing to companies
9. Every email
10. Related duties
11. When the answer is a lawyer

## 1. Two layers of law

A waitlist touches two sets of rules at once, and both must be satisfied:

| Layer | Asks | Source |
|---|---|---|
| Data protection | May we hold and use this person's data, and for what? | GDPR (Regulation (EU) 2016/679); in the UK, the UK GDPR |
| Electronic marketing | May we send this email? | Directive 2002/58/EC (ePrivacy), Art. 13, as written into each country's law; in the UK, PECR |

An email address is usually personal data. A message that tells people a product is open is direct marketing, even if it feels like a service announcement. So the safe and simple ground for both layers is the same: consent.

**GDPR.** Processing needs a lawful basis (Art. 6(1)). For a waitlist: consent, Art. 6(1)(a). The alternatives fit badly: there is no contract yet, and legitimate interest cannot replace the consent that the marketing rules require for the email itself.

**ePrivacy.** Art. 13(1): email for direct marketing is allowed only to people who have given prior consent. Art. 13(2): an exception for a company's own customers (section 6). Art. 13(4): no marketing email that hides the sender or lacks a valid address for asking it to stop. Art. 13(5): paragraphs 1 and 3 protect natural persons; how far companies as recipients are protected is left to each country (section 8).

## 2. What valid consent needs

Consent is a "freely given, specific, informed and unambiguous" indication of wishes, by a statement or a clear affirmative action (GDPR Art. 4(11)).

| Requirement | Source | On the form |
|---|---|---|
| A clear affirmative act | Art. 4(11); recital 32: silence, pre-ticked boxes and inactivity are not consent | An unticked box the person ticks, or a button whose label states the consent |
| Specific, one purpose each | Recital 43: consent is presumed not free if separate operations cannot be consented to separately; EDPB Guidelines 05/2020, paras 42 to 44 | Waitlist and newsletter are two boxes |
| Informed | Recital 42; EDPB 05/2020, para 64: at least the controller's identity, the purpose of each operation, what data, the right to withdraw | The company's name and what will arrive, next to the box; the rest in the privacy policy, linked |
| Distinguishable | Art. 7(2): a consent request among other matters must be clearly separate, in plain language | Not inside terms; not one box for "terms and marketing" |
| Free | Art. 7(4) | Joining does not depend on the newsletter box |
| Withdrawable as easily as given | Art. 7(3): the person is told before consenting; withdrawing is as easy as giving | A link in every email, one press, no login |
| Demonstrable | Art. 7(1): the controller must be able to show consent; Art. 5(2) | Section 4 |

Information duties run alongside. When data is collected, the person must be told who the controller is, the purposes and legal basis, the recipients, the retention period and their rights (GDPR Art. 13). A short line under the form plus a linked privacy policy does this.

Children: where an online service is offered directly to a child, consent is valid from 16, or a lower age set by the country, not below 13 (Art. 8(1)). A product aimed at children needs a lawyer before the form goes live.

## 3. Why double opt-in

Double opt-in means the sign-up counts only after the person follows a link sent to the address. The GDPR does not name it. It is used because it answers two questions the law does ask:

- **Whose consent is it?** Anyone can type anyone's address into a form. Without confirmation, the company cannot show that the owner of the address agreed.
- **Can you prove it?** The burden is on the sender (GDPR Art. 7(1); EDPB 05/2020, para 104).

Germany's Federal Court of Justice set this out in its "Double-opt-in-Verfahren" judgment ([BGH, I ZR 164/09](https://www.wipo.int/wipolex/en/text/597213)): the advertiser must document each individual declaration of consent; where a person confirms through a link sent to the address, it can be assumed the request came from that address, and it is then for the recipient to show otherwise (paras 30 to 38 as reported). The same judgment held that this does not prove consent to phone calls: an email confirmation says nothing about who owns a phone number typed into the form. So do not collect a phone number on a waitlist and then call it.

The EDPB mentions two-stage verification as a way to make explicit consent solid (05/2020, para 98). None of the laws read for this skill requires double opt-in by name. It is still the standard to build to: it is what a regulator or a court expects to see when asked for proof, and it keeps mistyped and malicious addresses off the list, which protects the sending domain as well.

Two consequences for the build:

- The confirmation email goes to an address nobody has confirmed. It must contain the request to confirm and nothing promotional.
- Opening the link must not be enough. Mail systems open links to scan them. The page the link opens shows a button, and the button's request confirms.

## 4. Proof of consent

What the EDPB expects (05/2020, paras 106 to 108): the controller is free in how it does this, but should be able to show how and when consent was obtained and what information the person was given. For online consent it gives the example of keeping information on the session in which consent was expressed, documentation of the consent workflow at that time, and a copy of the information presented. Pointing to "our form is configured correctly" is not enough. And the duty to prove must not itself lead to collecting more data than needed.

Translated into a record per sign-up:

| Kept | Why |
|---|---|
| Email address | Whom the consent belongs to |
| Timestamp of the sign-up and of the confirmation | When |
| IP address of both | Links the act to a session. Personal data: name it in the privacy policy and delete it with the proof |
| Version of the consent text | What exactly was agreed |
| Which boxes were ticked | Waitlist, newsletter |
| Time and purpose of each withdrawal | So the company can show it stopped |

And once, outside the database: each version of the consent text and of the line under the form, with dates and a screenshot of the form, in `startup/waitlist/consent-versions.md`.

Not needed: browser fingerprint, device identifiers, precise location, a full user-agent history.

## 5. How long to keep what

The GDPR gives no numbers. It says no longer than necessary for the purpose (Art. 5(1)(e)), and the EDPB says that after processing ends, proof of consent is kept no longer than strictly necessary for a legal obligation or for legal claims (05/2020, para 107). The periods below are a defensible pattern, not law. Set them with a lawyer and write them into the privacy policy.

| Data | Pattern | Reasoning |
|---|---|---|
| Unconfirmed sign-up | Delete after a few days; 7 is common | No consent was completed, so there is no ground to keep it |
| Confirmed entry | Until launch, with a hard limit such as 12 months from sign-up, or until the person leaves | The purpose is one event. The EDPB recommends refreshing consent at intervals (para 111); a list that waits for years should ask again |
| Answer to the question, source of the sign-up | Deleted with the entry | They serve the waitlist only |
| Proof of consent | A fixed period after the end, chosen by the limitation period for claims in the company's country | To defend against a claim that the company wrote without consent |

Reference points from regulators: France's CNIL suggests keeping prospects' data for marketing for three years from collection or from the prospect's last contact (a click counts, merely opening an email does not), then asking whether they want to stay; the guidance is not binding, but a company that departs from it must justify its choice. The Dutch ACM states that a sender must be able to prove consent and names a period of five years after sending on its page for senders; read that page before choosing the Dutch period.

## 6. The existing-customer exception does not fit a waitlist

ePrivacy Art. 13(2) lets a company email its own customers about its own similar products without prior consent, if the address was obtained in the context of a sale and the person could object when it was collected and in every message. Founders hear about this "soft opt-in" and want to use it.

It does not apply. A person on a waitlist has bought nothing. The CNIL says so directly: the exception does not hold where no sale or service took place, even if the person created an account. The Court of Justice accepted a free account in one case ([C-654/23](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0654)), but that account gave access to a running service and opened the way to paid content; a waitlist gives neither. Poland has no such exception at all (Art. 398). UK regulation 22(3) speaks of a sale "or negotiations for the sale"; leaving an email address to hear about a launch is not safely that. Use consent.

## 7. Country table

All of these implement the same directive, so the core is the same: prior consent, sender identified, a way to stop in every message. The differences are in who is protected, what regulators expect as proof, and who enforces.

| | Rule | Points for a waitlist | Open before you rely on it |
|---|---|---|---|
| **pl** | Prawo komunikacji elektronicznej, Art. 398 | Ust. 1 bans using telecommunications end devices and automated calling systems to send commercial information, including direct marketing, to a subscriber or end user without prior consent. Ust. 2: consent may be given by the person providing their electronic address for the purpose of receiving commercial information. Ust. 4: a breach is an act of unfair competition. The text speaks of "abonent lub użytkownik końcowy" without limiting it to consumers, so treat company addresses as covered and confirm with a lawyer. No existing-customer exception. The President of UKE fines a missing consent (Art. 446(5)), sending without it is also a petty offence (Art. 448); UODO supervises the personal data | [The act](https://api.sejm.gov.pl/eli/acts/DU/2024/1221/text.pdf), Art. 398 |
| **de** | § 7 UWG | § 7(2) no. 2: advertising by email without the addressee's prior express consent is always an unacceptable nuisance, for consumers and for businesses alike. § 7(3): the customer exception, four conditions. Double opt-in is the expected proof (BGH I ZR 164/09). Besides authorities, competitors and associations send warning letters; this is where a sloppy form costs money | [§ 7 UWG](https://www.gesetze-im-internet.de/uwg_2004/__7.html) |
| **fr** | Code des postes et des communications électroniques, Art. L34-5; CNIL guidance | To individuals: prior consent by a positive act such as an unticked box; accepting terms is not consent. To professionals: the CNIL accepts information plus a simple right to object when the message relates to the person's profession; generic addresses such as contact@ of a company are outside these rules. Each message names the sender and gives a simple way to refuse. Retention reference: three years (section 5) | [CNIL on email prospecting](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique); [CPCE](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070987/), Art. L34-5 |
| **nl** | Telecommunicatiewet, Art. 11.7; enforced by ACM | Prior consent that is a deliberate choice: no pre-ticked box, not under pressure, not hidden in terms, and clearly about advertising. Sender clearly identified, no fictitious names. Unsubscribing in every message, quick and free. The sender must be able to prove consent. Existing-customer exception for related products. The rules cover whoever sends, whoever commissions and whoever helps distribute. Companies are protected too, with an exception for an address they published for that purpose (11.7(3)) | [Art. 11.7](https://wetten.overheid.nl/jci1.3:c:BWBR0009950&artikel=11.7); [ACM's page for senders](https://www.acm.nl/nl/onderwerpen/telecommunicatie/internet/regels-voor-verzenders-van-e-mailberichten/) |
| **ee** | Electronic Communications Act, § 103¹ (use of electronic contact details for direct marketing); Data Protection Inspectorate (AKI) | § 103¹(1): prior consent to the GDPR standard for natural persons. (2): legal persons may be written to if every message offers a clear, free and easy way to refuse. (3): the exception for buyers, not for a waitlist. The page needs a browser, and the Estonian text decides: the English translation can lag behind | [The act](https://www.riigiteataja.ee/akt/ESS), § 103¹ |
| **uk** | Privacy and Electronic Communications Regulations 2003, reg. 22; UK GDPR; enforced by the Information Commission (still called ICO) | Reg. 22(2): no unsolicited marketing email to an individual subscriber unless they have told the sender they consent. Reg. 22(3): soft opt-in only where details were obtained in a sale or negotiations for a sale, for similar products, with a free way to refuse at collection and in each message. Charities have a parallel route (22(3A)). Penalties follow the Data Protection Act 2018 (reg. 31 and Schedule 1). The UK is outside the EU: a company with UK and EU sign-ups answers to both systems | [Reg. 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22); [reg. 31](https://www.legislation.gov.uk/uksi/2003/2426/regulation/31); guidance at ico.org.uk |
| **other** | The national law implementing Directive 2002/58/EC, Art. 13 | Find it through the national data protection authority or telecoms regulator: search their site for "direct marketing by email". Check three things: are business addresses protected, what proof of consent is expected, who enforces and how. Outside the EEA and the UK, ask a local lawyer |

Which country's rule applies? As a working rule, the rules of the country where the recipient is. A page in German aimed at Germany is judged by German standards even if the company is Estonian. This is a simplification of a contested question, so ask a lawyer when it matters. If the list is international, build to the strictest version: express consent for everyone, double opt-in, full proof.

## 8. Writing to companies

Art. 13(5) leaves the protection of legal persons to each country, and they differ: Germany requires consent for business addresses too; France accepts an opt-out for professionals when the message concerns their job; the UK's reg. 22 protects "individual subscribers", which leaves corporate addresses under lighter rules; Poland's wording does not exclude companies. And a work address with a person's name (anna.kowalska@firma.example) is personal data under the GDPR everywhere.

For a waitlist none of this needs sorting out. The person typed the address themselves, so ask every one of them for consent in the same way. The cookbook's advice holds: ask everyone.

## 9. Every email

- Names the sender: person, company, address (Art. 13(4); Directive 2000/31/EC, Art. 6).
- Carries a working way to stop, free and simple (Art. 13(4); GDPR Art. 7(3)).
- Says only what the consent covered. A message about another product or a partner's offer is outside it.
- Comes from an address that receives replies.
- After withdrawal, nothing more is sent, at once. Mailbox providers' own rules add technical requirements (one-click headers, two days at most): see `domain-and-email`.

## 10. Related duties

- **Processors.** The mail provider, the form tool and the host handle the data for the company. Each needs a data processing agreement (GDPR Art. 28) and a place in the privacy policy. Check where they store data and on what basis it leaves the EEA.
- **Records.** Add the waitlist to the company's record of processing activities if it keeps one (Art. 30).
- **Requests.** People can ask for access, correction and deletion. Withdrawal of consent means deletion of what is no longer needed (Art. 17(1)(b)), keeping only the proof.
- **Pre-payments.** Taking money before the product exists is a sale: consumer law, a clear delivery date, refund terms and, for consumers buying at a distance, withdrawal rights. That is `terms-of-service` and a lawyer, not this file.
- **Prize draws and referral queues.** Besides distorting the signal, promotional games have their own rules in several countries, and a "tell a friend" mechanism makes the company send email to people who never consented. The Dutch ACM allows forwarding only under strict conditions (the forwarder acts on their own and is not rewarded, among others). Leave both out.

## 11. When the answer is a lawyer

- The consent texts and the privacy section, once, before launch in a new country.
- Any plan to email people who did not sign up themselves: an imported list, event contacts, addresses from a previous project.
- A product aimed at children or at patients, or a question that would collect health data or other special categories (GDPR Art. 9).
- Pre-payments.
- A complaint, a warning letter or a regulator's letter. Do not answer it without one.
