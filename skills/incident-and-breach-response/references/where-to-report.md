# Where to report: authorities, cyber teams, police

Load this in steps 6 and 7, and once in preparation. Pages were opened on 25 December 2026. Forms and phone numbers move: open the link before you send, and write on the incident plan when you checked it.

## Which data protection authority

1. **Processing only in one country, company in that country:** that country's authority.
2. **Users in several EU or EEA countries, company in one of them:** the lead authority, which is where your main establishment is. You report once and name the other countries (Art. 56 GDPR, Guidelines 9/2022, paras 66 to 69). Main establishment is where the decisions about the processing are made, not where a mailbox is.
3. **Not sure who leads:** at least the authority where the breach took place (para 69). Say in the notice that you are checking.
4. **No establishment in the EU, users there:** there is no one-stop shop. An Art. 27 representative does not create one. You notify the authority in every member state where affected people live (para 73). That can mean many forms: call a lawyer in the first hours, and start with the countries with most people.
5. **United Kingdom:** always separate. A company in the EU with UK users under Art. 3(2) of the UK GDPR may owe a notice there as well, and the other way round.
6. **Another country outside the EU** (Switzerland, US states, others): own rules. List the countries of the affected people for the lawyer.

The EDPB keeps one page with the breach form of every EU and EEA authority and the languages it accepts: https://www.edpb.europa.eu/contact/notify-a-data-breach_en. **For any other country start there.**

## Country table: personal data

| Country | Authority | How | Language |
|---|---|---|---|
| pl | Prezes UODO | form linked from https://uodo.gov.pl/pl/492/2278 (address from the EDPB page, we could not open it from our machine). Check there which electronic routes are open today | Polish |
| de | the authority of the federal state (Land) where the company sits; for private companies normally not the federal BfDI. Bavaria has a separate office for companies, the BayLDA in Ansbach | each Land has its own online form. Links on the EDPB page, addresses at https://www.bfdi.bund.de/DE/Service/Anschriften/Laender/Laender-node.html | German, several Länder also English |
| fr | CNIL | online service, first notice and then a complementary one: https://www.cnil.fr/fr/services-en-ligne/notifier-une-violation-de-donnees-personnelles | French |
| nl | Autoriteit Persoonsgegevens | online form, also to add to or withdraw a notice: https://www.autoriteitpersoonsgegevens.nl/datalek-melden | Dutch, English help version |
| ee | Andmekaitse Inspektsioon | e-service with national eID, or the form by email to info@aki.ee: https://www.aki.ee/meist/vota-uhendust/rikkumisteade | Estonian or English |
| uk | the Information Commission, which took over from the Information Commissioner on 30 September 2026 (UK GDPR Art. 33 as amended). Pages and forms may still say ICO | https://ico.org.uk/for-organisations/report-a-breach/ (refused automated access from here, open it yourself) | English |
| other | see the EDPB page | | see there |

Telecom and internet access providers in Germany and elsewhere may have a different authority: see `references/other-regimes.md`.

What the forms have in common: fill in the text first in `assets/authority-notification.html`, then copy. A form may time out or need an account or eID. Test access while preparing: an Estonian e-service without a valid card, or a portal login that needs a letter by post, costs days. Save the confirmation number and a PDF of what you sent.

## Country table: cyber incident teams

A report to a CSIRT is voluntary for most startups and often brings real help: known indicators, a call, a warning to others. It does not replace the notice to the data protection authority.

| Country | Where | Note |
|---|---|---|
| pl | CERT Polska: https://incydent.cert.pl | anyone can report. Entities under the national cybersecurity act use the S46 system and their sector CSIRT |
| de | BSI, page for companies with an incident: https://www.bsi.bund.de/dok/vorfall-melden | duty for entities under the BSIG, voluntary for others |
| fr | https://17cyber.gouv.fr, run by the police, the gendarmerie and Cybermalveillance.gouv.fr | diagnosis and next steps, also for companies |
| nl | NCSC, reporting desk at https://mijn.ncsc.nl | voluntary reports go only to the CSIRT, not to the supervisor (NCSC information sheet, September 2025) |
| ee | CERT-EE at RIA, day and night: https://raport.cert.ee, phone and address at https://www.ria.ee/kuberturvalisus/kuberintsidentide-kasitlemine-cert-ee | |
| uk | https://www.gov.uk/guidance/where-to-report-a-cyber-incident, which sends you to the right body | what you type there is not passed to the data protection authority |
| other | the national CSIRT, found through https://csirtsnetwork.eu | |

## Country table: police

Report when there is a crime: intrusion, extortion, theft of a device, fraud with your invoices. It helps with the insurer and it is evidence that you acted. It does not have to be finished before the authority is told. Hand over copies, keep the originals, and ask for the case number.

| Country | Where |
|---|---|
| pl | any police unit or the public prosecutor, in writing or in person. The specialised unit is the Centralne Biuro Zwalczania Cyberprzestępczości: https://cbzc.policja.gov.pl |
| de | the Zentrale Ansprechstelle Cybercrime (ZAC) of the Land where the company sits or the incident happened. Contacts only for companies and authorities: https://www.polizei.de/Polizei/DE/Einrichtungen/ZAC/zac_node.html |
| fr | police station, gendarmerie or public prosecutor. **With cyber insurance: a complaint within 72 hours of knowing of the attack is a legal condition for payment** (Loi 2023-22, Art. 5), so says Cybermalveillance.gouv.fr. Before reinstalling machines |
| nl | https://www.politie.nl/aangifte-of-melding-doen |
| ee | Politsei- ja Piirivalveamet, cybercrime page: https://cyber.politsei.ee |
| uk | through the gov.uk page above. Report Fraud is the reporting service for England, Wales and Northern Ireland, in Scotland the police (from the cookbook, its site refused automated access) |
| other | the police where the company sits. Europol keeps a list by country: https://www.europol.europa.eu/report-a-crime/report-cybercrime-online |

## Others who may be on the list

- Business customers, by contract and as controllers. Usually the most urgent of all.
- The insurer: at once, before hiring a forensic firm if the policy asks for approval.
- The payment provider or acquirer, when card data or its account is touched. Its contract has its own rules.
- App stores and platforms, if a signing key or a developer account is lost.
- The bank, at once, when a payment went to a false account. Hours decide whether it comes back.
- Investors with information rights. Read the agreement.
- The works council or employee representatives, if employee data or monitoring of employees is involved (de, nl, fr above all): ask the employment lawyer.
