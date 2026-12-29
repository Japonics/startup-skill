# EU consumer law that shapes online terms

Before the draft relies on a point, open the article at the links at the end, in the current consolidated version, and note page and day. Not reviewed by a lawyer. Directives are applied through each country's own act: the national provision is what a court uses, so cite the directive for the rule and look up the national article in `references/country-layer.md` or with the lawyer.

A **consumer** is a natural person acting outside their trade, business, craft or profession. Some countries extend parts of the protection to sole traders buying outside their profession (Poland does). A free service is covered too when the person provides personal data that the trader uses for more than supplying the service or meeting legal duties (Directive 2011/83/EU Art. 3(1a); Directive (EU) 2019/770 Art. 3(1)).

## Contents

1. Pre-contract information (CRD Art. 6)
2. The order button and the confirmation (CRD Art. 8)
3. Withdrawal: 14 days, its exceptions and their exact conditions (CRD Arts 9 to 16)
4. The online withdrawal function (CRD Art. 11a)
5. Conformity of digital content and services (Directive 2019/770)
6. Unfair terms (Directive 93/13/EEC)
7. Price reductions, reviews, ranking (Omnibus Directive 2019/2161)
8. Guarantee, updates and green claims (Directive 2024/825)
9. Out-of-court dispute resolution and the end of the ODR platform
10. Geo-blocking
11. Governing law and courts
12. Information duties of every online service (e-Commerce Directive)

## 1. Pre-contract information: CRD Art. 6(1)

Before a consumer is bound by a distance contract the trader gives, clearly and comprehensibly, the items below. For a digital service the ones that matter are marked.

| Letter | Item | Digital service |
|---|---|---|
| (a) | main characteristics | yes: what the service does |
| (b), (c), (d) | trader's identity; geographical address, telephone, email, other online contact; complaints address if different | yes |
| (e) | total price with taxes, or how it is calculated; for subscriptions the total cost per billing period | yes |
| (ea) | that the price was personalised by automated decision-making, where it was | if used |
| (f) | cost of using the means of distance communication if above basic rate | rare |
| (g) | arrangements for payment, delivery, performance; complaint handling | yes |
| (h) | withdrawal: conditions, time limit, procedure, the model form, and where applicable the existence and placement of the online withdrawal function | yes |
| (i), (j) | return costs for goods; that the consumer pays for services used if they asked to start within the withdrawal period | (j) yes |
| (k) | that there is no right of withdrawal, or the circumstances in which it is lost | yes for downloads and one-off services |
| (l), (la) | reminder of the legal guarantee for goods; commercial guarantee of durability | goods |
| (lb) | reminder of the legal guarantee of conformity for digital content and digital services | yes |
| (lc) | minimum period of software updates, where the producer or provider gives that information | if applicable |
| (m), (n) | after-sales assistance and commercial guarantees; codes of conduct | if any |
| (o), (p) | duration of the contract, or conditions for terminating an open-ended or automatically renewing one; minimum duration of the consumer's obligations | yes |
| (q) | deposits or financial guarantees | rare |
| (r), (s) | functionality, including technical protection measures; compatibility and interoperability | yes |
| (t) | access to an out-of-court complaint and redress mechanism | yes |
| (u), (v) | reparability score, or repair and spare parts information | goods |

Online marketplaces add (Art. 6a): the main parameters that rank offers; whether the third-party seller is a trader, based on its declaration; if not, that EU consumer rights do not apply; and how obligations are split between the seller and the marketplace.

The terms can carry most of this, but items (a), (e), (o) and (p) must also be shown directly before the order (Art. 8(2)).

## 2. The order button and the confirmation: CRD Art. 8

- **Button (Art. 8(2)).** The consumer must explicitly acknowledge that the order implies an obligation to pay. The button is labelled only "order with obligation to pay" or an equally unambiguous formulation. If not, the consumer is not bound by the contract or order. Each language has its established phrase. This holds even if the duty to pay depends on a later condition (CJEU C-400/22).
- **Directly before the button:** main characteristics, total price, duration and termination conditions, minimum duration, shown clearly and prominently.
- **Confirmation (Art. 8(7)).** On a durable medium (email with the content, a PDF; a link to a web page is not enough, CJEU C-49/11), within a reasonable time and at the latest before the service begins. It contains all Art. 6(1) information unless already given on a durable medium, and confirms the consumer's consent and acknowledgement where the digital content exception is used.
- **Starting a paid service within the 14 days (Art. 8(8)).** The trader must obtain the consumer's express request and their acknowledgement that the right of withdrawal ends once the contract is fully performed.

## 3. Withdrawal: CRD Arts 9 to 16

- **Period:** 14 days, no reason needed (Art. 9(1)). For services and for digital content not on a tangible medium it runs from the day the contract is concluded; for goods from the day of taking possession (Art. 9(2)).
- **If the trader did not give the withdrawal information:** the period ends 12 months after the end of the initial 14 days. If the information is given during those 12 months, it ends 14 days after the consumer receives it (Art. 10).
- **How:** the model form or any other unequivocal statement. A trader that offers an online form must acknowledge receipt on a durable medium without delay. Sending before the period ends is in time (Art. 11).
- **Refund:** all payments, without undue delay and at the latest 14 days from being told, using the same means of payment unless the consumer expressly agreed otherwise and bears no fees (Art. 13(1)).
- **Paying for what was used (Art. 14(3)):** if the consumer asked for the service to start during the period, they pay an amount in proportion to what was provided up to the withdrawal, based on the total price.
- **The consumer pays nothing (Art. 14(4)):** for services, if the trader failed to give the withdrawal information or the consumer did not expressly ask to start; for digital content, if any one of the three conditions below is missing.

### The exceptions that matter for digital products (Art. 16)

| Exception | Exact conditions | Fits | Does not fit |
|---|---|---|---|
| **(a) service fully performed** | the service has been fully performed and, where the consumer must pay, performance began with the consumer's prior express consent and their acknowledgement that they lose the right once the contract is fully performed | a one-off consultation, an audit, a single generated report delivered in full | a running subscription: it is not fully performed while it runs |
| **(m) digital content not on a tangible medium** | performance has begun and, where the consumer must pay: (i) prior express consent to begin during the withdrawal period, (ii) acknowledgement that the right is thereby lost, and (iii) the trader has provided the confirmation under Art. 8(7) | an e-book, a template, a recording, a licence key delivered at once | a subscription to a service; access "upon login" presented as loss of the right |
| (c) made to the consumer's specifications | goods | custom physical items | software configuration alone |
| (l) leisure services for a specific date | events with a set date | a ticketed workshop | on-demand content |

For a **subscription to a digital service** the right of withdrawal stays for 14 days. The trader can only make sure it is paid for the days used, by collecting the express request to start (Art. 8(8)). The cookbook tool `selling-to-consumers` computes the refund.

**Free trial that turns into a paid subscription.** The consumer has the right of withdrawal once, for the trial, if they were informed clearly, comprehensibly and explicitly when concluding the contract that payment follows. If they were not, the right arises again when the paid period starts (CJEU C-565/22).

Statements must be active: an unticked box or a clearly worded button. Record them (see `references/acceptance-and-changes.md`).

### Model instructions and model form (Annex I)

Part A is the model text of instructions on withdrawal. Part B is the model form, with these fields: addressee (trader's name, geographical address, email); the statement of withdrawal naming the goods or service; ordered on or received on; name of the consumer; address of the consumer; signature only if on paper; date. Take the wording from the national act of the consumer's country, in its language, and attach it to the terms. The form is optional for the consumer.

## 4. The online withdrawal function: CRD Art. 11a

Inserted by Directive (EU) 2023/2673 and carried out by national acts. For distance contracts concluded through an online interface (a website or an app):

1. A withdrawal function labelled "withdraw from contract here" or an equally unambiguous formulation, easily legible, available throughout the withdrawal period, prominently displayed and easily accessible.
2. It lets the consumer provide or confirm their name, details identifying the contract, and the electronic means for the confirmation.
3. Submission through a confirmation function labelled "confirm withdrawal" or equivalent.
4. An acknowledgement of receipt on a durable medium without undue delay, with the content of the statement and the date and time it was submitted.
5. The pre-contract information says that the function exists and where it is (Art. 6(1)(h)).

The national article for each country, and what to do when you find none, is in `references/country-layer.md`. The page pattern for the developer is in the `returns-and-refunds` skill (`withdrawal-function.html`). A product sold in several EU countries builds the function now. A free account contract with a consumer is a distance contract too: offer withdrawal from it in the app, by email and by form.

## 5. Conformity of digital content and services: Directive (EU) 2019/770

Applies to paid contracts and to those "paid" with personal data.

- **What conformity means.** Subjective (Art. 7): as described in the contract, fit for the purpose the consumer made known, with the agreed accessories, instructions, support and updates. Objective (Art. 8(1)): fit for normal purposes, with the qualities a consumer can reasonably expect, matching any trial version or preview.
- **Updates (Art. 8(2)).** The trader informs the consumer of and supplies updates, security updates included, that are needed to keep the service in conformity: for the whole contract period of a continuous service.
- **Deviations (Art. 8(5)).** A known shortfall is not a lack of conformity only if the consumer was specifically informed and expressly and separately accepted it when concluding the contract. A line in the terms is not enough.
- **Liability period (Art. 11).** For continuous supply: any lack of conformity that occurs or becomes apparent during the supply period.
- **Burden of proof (Art. 12).** On the trader for the whole period of a continuous supply; for a single supply, for one year.
- **Remedies (Art. 14).** Bringing into conformity within a reasonable time, free of charge and without significant inconvenience; then a proportionate price reduction or termination. Termination of a paid contract is excluded only if the defect is minor, which the trader must prove.
- **After termination (Art. 16).** Refund, pro rata for continuous supply. The trader stops using content the consumer provided or created, with limited exceptions, and on request makes it available free of charge, within a reasonable time, in a commonly used machine-readable format.
- **Changing the service (Art. 19).** Beyond what conformity requires, the trader may modify the service only if the contract allows it and gives a valid reason, the change costs the consumer nothing extra, and the consumer is informed clearly. If the change negatively affects access or use more than in a minor way: reasonable advance notice on a durable medium, and a right to terminate free of charge within 30 days, unless the consumer can keep the unmodified version at no cost.

Consequences for the terms: no "as is" clause for consumers; a real complaints clause; a modification clause that lists reasons and gives the exit; a data-export promise on termination.

**Product liability.** Directive (EU) 2024/2853 applies through national acts and treats software, AI systems included, as a product (Arts 2, 4). It covers injury, damage to private property and the loss of data not used professionally (Art. 6). A contract cannot exclude or limit it towards the injured person (Art. 15). It covers products placed on the market after the day named in Art. 2(1): read it there and check the national act; older products stay under Directive 85/374/EEC.

## 6. Unfair terms: Directive 93/13/EEC

- **Test (Art. 3(1)).** A term that was not individually negotiated is unfair if, contrary to good faith, it causes a significant imbalance in the parties' rights and obligations to the consumer's detriment. Standard terms always count as not negotiated.
- **Plain language (Art. 5).** Terms must be in plain, intelligible language; in doubt, the reading most favourable to the consumer prevails.
- **Effect (Art. 6(1)).** An unfair term does not bind the consumer. The rest of the contract continues if it can. The court does not rewrite the clause into something milder, so an over-reaching clause protects the trader less than a modest one.
- **Penalties (Art. 8b).** Member States must provide penalties; for coordinated EU enforcement the directive sets a minimum for the highest fine, as a share of turnover. Read it in the article.

The Annex is an indicative list of terms that may be unfair. In short:

| | Term that... |
|---|---|
| (a) | excludes or limits liability for death or personal injury caused by the trader |
| (b) | inappropriately excludes or limits the consumer's rights when the trader does not perform properly, including set-off |
| (c) | binds the consumer while the trader's own performance depends on its will alone |
| (d) | lets the trader keep sums paid if the consumer cancels, with no equivalent the other way |
| (e) | makes a consumer in breach pay disproportionately high compensation |
| (f) | lets only the trader dissolve the contract at will, or keep money for services not supplied |
| (g) | lets the trader end an open-ended contract without reasonable notice, except on serious grounds |
| (h) | renews a fixed-term contract automatically with an unreasonably early deadline to object |
| (i) | binds the consumer to terms they had no real chance to read before the contract |
| (j) | lets the trader change the terms unilaterally without a valid reason stated in the contract |
| (k) | lets the trader change the product or service unilaterally without a valid reason |
| (l) | lets the trader set or raise the price without giving the consumer a right to cancel |
| (m) | gives the trader the sole right to decide whether the service conforms, or to interpret the contract |
| (n) | limits the trader's duty to honour commitments made by its agents |
| (o) | obliges the consumer to perform even if the trader does not |
| (p) | lets the trader transfer the contract where that may reduce the consumer's guarantees, without consent |
| (q) | excludes or hinders the consumer's right to take legal action, for example forced arbitration, restricted evidence or a shifted burden of proof |

Point 2(b) of the Annex: changing the conditions of an open-ended contract is acceptable if the trader gives reasonable notice and the consumer is free to end the contract.

Each country has its own, often stricter, lists. See `references/country-layer.md`.

## 7. Price reductions, reviews, ranking: Directive (EU) 2019/2161

- **Price reductions.** Any announcement of a reduction shows the prior price, which is the lowest price applied in at least the 30 days before the reduction (Price Indication Directive 98/6/EC Art. 6a). The directive's rule is written for goods. National law can go further: in Poland the rule covers services too (ustawa o informowaniu o cenach towarów i usług, art. 4). Check the act of each customer country before you announce a reduction on a subscription. A launch discount on a new product is not a "reduction from" a price that was never charged: describe it as an introductory price with its end date.
- **Reviews.** If the site shows customer reviews, it must say whether and how it makes sure they come from people who used or bought the product (Unfair Commercial Practices Directive 2005/29/EC Art. 7(6)). Claiming reviews are from real users without reasonable checks, and posting or commissioning fake reviews, are banned outright (Annex I points 23b and 23c).
- **Ranking.** Where consumers can search offers from several traders, the main ranking parameters are disclosed (Art. 7(4a)), and paid placement must be marked (Annex I point 11a).
- **Personalised prices** are disclosed (CRD Art. 6(1)(ea)).

## 8. Guarantee, updates and green claims: Directive (EU) 2024/825

"Empowering consumers for the green transition." For digital products it puts the reminder of the legal guarantee for digital content and services, and the minimum software update period where known, on the pre-contract list (CRD Art. 6(1)(lb), (lc)). It also bans generic environmental claims without recognised proof and some practices around software updates through new entries in the blacklist of unfair commercial practices. It works through national acts whose start differs: open the national consumer act (in Poland art. 12 of the consumer rights act), check that these items are there and apply, and include them in the draft either way, because they do no harm early. Do not write "eco", "green" or "climate neutral" in terms or marketing without proof and a lawyer.

## 9. Out-of-court dispute resolution

- **The EU's ODR platform is gone.** Regulation (EU) 2024/3228 repealed Regulation (EU) 524/2013. The duty to link to the platform ended with the repeal. The regulation does not contain a sentence ordering traders to delete the link, but a link to a closed service misleads consumers: remove the link and the paragraph. Its presence shows that nobody has read the terms for a while.
- **ADR information (Directive 2013/11/EU Art. 13).** A trader that commits to, or is obliged to use, an alternative dispute resolution body tells consumers which one, with its website, on the site and in the terms. When a complaint is not settled, the trader tells the consumer on a durable medium which bodies exist and whether it will use them.
- **Revision.** Directive (EU) 2025/2647 revises the ADR rules. Read its article on transposition and check whether the national act already carries the changes before you write this clause.
- Some countries require more (Germany's statement on willingness to arbitrate, France's named mediator). See the country layer.

## 10. Geo-blocking: Regulation (EU) 2018/302

Protects consumers and businesses buying as end users, in cross-border situations.

- No blocking of access to a website because of nationality, residence or establishment, and no redirect to another country version without explicit consent (Art. 3).
- No different general conditions of access for electronically supplied services, other than services whose main feature is access to copyright-protected works (Art. 4(1)(b)). Different prices per country site are allowed if each site is open to everyone.
- No refusal of a payment means because of where the card or account was issued, within the brands and currencies the trader accepts (Art. 5).
- It does not force the trader to deliver to every country or to follow each country's non-contractual rules.

Consequence for terms: "this service is available only to residents of X" is a problem for an electronically supplied service sold to end users. Limiting the offer to registered businesses of one country, for example because only that register can be checked, should be confirmed by the lawyer.

## 11. Governing law and courts

- **Law (Rome I, Regulation (EC) 593/2008).** Parties may choose the law (Art. 3). In a consumer contract, where the trader pursues its activity in the consumer's country or directs it there by any means, the law of the consumer's habitual residence applies, and a chosen law cannot deprive the consumer of protection that law gives and that cannot be contracted out of (Art. 6(1) and (2)).
- **A choice-of-law clause can itself be unfair.** In case C-191/15, Verein für Konsumenteninformation v Amazon EU, the Court of Justice held that a standard clause choosing the trader's law is unfair if it gives the consumer the impression that only that law applies, without telling them that they also enjoy the mandatory protection of the law of their own country.
- **Courts (Brussels I bis, Regulation (EU) 1215/2012).** A consumer may sue in the trader's country or at home; the trader may sue the consumer only in the consumer's country (Art. 18). A different agreement works only if made after the dispute arose, or if it widens the consumer's choice (Art. 19). Between businesses a written jurisdiction clause is valid and exclusive unless agreed otherwise (Art. 25).

So: in B2B terms, choose law and court freely. In consumer terms, choose the law, add the sentence about mandatory protection of the consumer's country, and leave the court to the general rules.

## 12. Information duties of every online service: Directive 2000/31/EC

- **Always available (Art. 5):** name; geographic address; contact details including email; trade register and number; supervisory authority if the activity needs authorisation; details for regulated professions; VAT number. Prices must be clear and say whether tax and delivery are included.
- **Commercial communications (Art. 6):** recognisable as such, with the sender identifiable and conditions of offers clear.
- **Before an order (Art. 10(1)):** the technical steps to conclude the contract; whether the concluded contract is filed and accessible; how to identify and correct input errors before ordering; the languages offered. Parties who are not consumers may agree otherwise.
- **Terms must be storable (Art. 10(3)):** contract terms and general conditions are made available in a way that lets the recipient store and reproduce them. This applies in B2B too.
- **Acknowledge the order (Art. 11):** without undue delay, by electronic means. Can be excluded between non-consumers.

## Sources

- Directive 2011/83/EU: https://eur-lex.europa.eu/eli/dir/2011/83/oj
- Directive (EU) 2023/2673 (withdrawal function): https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023L2673
- Directive (EU) 2019/770: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0770
- Directive 93/13/EEC, consolidated: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31993L0013
- Directive (EU) 2019/2161: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L2161
- Directive (EU) 2024/825: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024L0825
- Regulation (EU) 2024/3228 (end of ODR): https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R3228
- Directive (EU) 2025/2647 (revised ADR): https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025L2647
- Regulation (EU) 2018/302: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32018R0302
- Rome I: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32008R0593 ; Brussels I bis: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012R1215
- CJEU C-191/15: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62015CJ0191
- CJEU C-565/22: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62022CJ0565 ; C-400/22: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62022CJ0400 ; C-49/11: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62011CJ0049
- Directive (EU) 2024/2853 (product liability): https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024L2853
- Directive 2000/31/EC: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32000L0031
- Your Europe, selling online to consumers: https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm
