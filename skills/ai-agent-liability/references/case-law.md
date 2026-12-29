# Decisions about chatbots and automated systems

Public case law. Use it to show the direction, not to predict a result. Before citing a decision, open it again and check for an appeal. Companies are described, not named, except where the name is part of the official title of the case.

## 1. Opened at the court or an official source

**Higher Regional Court of Hamm (Germany), I-4 UKl 3/25.** A chatbot on the site of a clinic operator gave visitors false information about the doctors' qualifications. The court treated the statements as misleading advertising by the company (§ 5 UWG). It did not matter that the correct data had been supplied. The bot was not an independent third party: the company had put it on its site and answers for it. *Source: [press release of the court](https://www.justiz.nrw/presse/2026-05-12) and the [page of the consumer association that sued](https://www.verbraucherzentrale.nrw/urteile/zurechnung-von-falschangaben-eines-kichatbots-auf-einer-webseite-123347), which reports the judgment as final. Confirm that before you rely on it.*
**Lesson:** correct training data is not a defence. Test the output, restrict what the bot may state about qualifications, prices and rights.

**Federal Court of Justice (Germany), [X ZR 37/12](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/X_ZS/2012/X_ZR__37-12.pdf?__blob=publicationFile&v=1).** A person booked flights online and typed "still unknown" (in German) in the name fields for a passenger, although the page said names could not be changed later. The automated system confirmed and took the money. The court held that no contract of carriage was formed for that passenger. It asked how a human recipient could understand the declarations, because the person behind the system makes them, not the computer.
**Lesson:** an automated confirmation is your confirmation, read with human eyes. Rule-based software, so only a starting point for AI.

**Court of Justice of the EU, [C-634/21](https://curia.europa.eu/juris/liste.jsf?num=C-634/21).** A credit score that a bank relies on heavily is itself an automated decision under GDPR Art. 22.
**Lesson:** the supplier of the "recommendation" can be the one who decides.

**Court of Justice of the EU, [C-203/22](https://curia.europa.eu/juris/liste.jsf?num=C-203/22).** A person may demand an understandable explanation of the procedure and principles used to reach an automated result. Trade secrets are weighed by the authority or court.
**Lesson:** keep records from which you can explain a single case.

**Singapore Court of Appeal, Quoine v B2C2, [2020] SGCA(I) 2.** Trading programs closed deals at about 250 times the market price because of a technical fault. The court treated the programs as deterministic: they do what they were told. For the question whether one side knew of the other's mistake, the majority looked at the state of mind of the programmer, from the programming up to the contract. The platform that reversed the trades was held in breach of contract.
**Lesson:** knowledge is looked for in people and in documents about the design. The reasoning rests on deterministic software. How it would work for a model that behaves unpredictably is open.

## 2. Known only from secondary sources

**Civil Resolution Tribunal, British Columbia (Canada), Moffatt v. Air Canada, 2024 BCCRT 149.** Open the decision on [the tribunal's site](https://decisions.civilresolutionbc.ca/) before you cite it. According to a lawyer's commentary: a chatbot told a passenger wrongly that a reduced fare could be claimed later. The tribunal rejected the idea that the chatbot was a separate entity responsible for itself, and awarded compensation for negligent misrepresentation. A small-claims tribunal outside Europe: persuasive at most, and widely quoted.

**United States.** Several cases concern agents that act on websites with the user's login. Do not cite one from this file: search the court's own site. If the product acts on other companies' sites, ask the lawyer about access rules, contract terms and computer misuse laws where the site is.

## 3. What was not found

A search found none of these. Repeat it (section 4) before you say so to the founder.

- No court decision in pl, de, fr, nl, ee or uk on whether an order made by an AI agent outside its instructions binds the user.
- No decision that applies Directive (EU) 2024/2853 to an AI agent.
- No decision on who bears a payment started by an agent under a general mandate.

If the founder needs an answer to one of these, the honest answer is a controlled design plus a contract, not a citation.

## 4. How to look for newer decisions

Search in the country's language with neutral words: "Chatbot Haftung Urteil", "agent IA responsabilité jugement", "aansprakelijkheid chatbot rechtbank", "odpowiedzialność za chatbot wyrok". Then open the decision in an official database: orzeczenia.ms.gov.pl and sn.pl, rechtsprechung-im-internet.de and the databases of the German states, courdecassation.fr and legifrance.gouv.fr, uitspraken.rechtspraak.nl, riigiteataja.ee, caselaw.nationalarchives.gov.uk, curia.europa.eu. A blog that links to nothing is not a source. Never cite a case number you have not opened.
