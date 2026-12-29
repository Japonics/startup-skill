# How vesting and share transfers work, country by country

Load at steps 4 and 5 for the company's country. How each route is made to work without the leaver, what courts said about the price, and non-compete pay are in `exit-clause-by-country.md`. Use it to write the "implementation note" in the term sheet and the questions for the lawyer.

**Status.** Rules are cited with their provision: open it and confirm the current text before it goes into the note. Duty and tax rates are not given: read them at the authority named. Statements marked *practice* describe arrangements commonly discussed with lawyers; they are not verified here and are given only so the founders can ask about them. **Nothing in this file is advice for a specific company. A company lawyer there drafts, and a tax adviser checks the price, before anyone signs, transfers or pays.**

For every country the note in the term sheet answers five questions:

1. What form does a transfer of shares need?
2. Does the promise or offer to transfer need the same form?
3. Can the company cancel shares, on what conditions, at what minimum price?
4. What limits do courts put on leaver clauses?
5. What does a transfer cost in duty or tax, and who files what afterwards?

## pl: Poland

**Forms.** Sp. z o.o. (limited liability company) and PSA (simple joint-stock company).

| Question | Sp. z o.o. | PSA |
|---|---|---|
| Form of transfer | in writing with notarially certified signatures ([KSH](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf) Art. 180 § 1). A company formed from the S24 online template may also use the online template, signed with a qualified signature, trusted profile or personal signature (Art. 180 § 2) | documentary form is enough, an email for example; shares pass on entry in the shareholder register (KSH Art. 300[36] § 4 and Art. 300[37] § 1). The entry itself needs the consent of the person whose rights it removes or changes, or a notice to them first (Art. 300[34] § 3). Read that paragraph on the day for the form of the consent. A signature certified by a notary, a qualified, trusted or personal signature, or one made before a person authorised by the registrar is safe in every case. An email is not |
| Restrictions | the articles may require the company's consent or restrict transfers otherwise; if consent is refused the registry court may allow the transfer for important reasons (Art. 182) | the articles may require consent (Art. 300[39]) or give the others a right to buy first (Art. 300[42]) |
| Promise to transfer | a preliminary agreement in the right form can be enforced by a court; without it, damages. With no deadline for the final contract it lapses unless a deadline is set within a year (civil code Art. 389 and 390) | same civil-code rules |
| Cancellation | only if the articles allow it; compulsory redemption needs grounds and procedure in the articles, a reasoned resolution, and pay not below the net assets per share from the last annual accounts less the amount set aside for distribution; with the shareholder's consent it may be without pay; the articles may provide automatic redemption on a named event, on the compulsory rules (Art. 199 § 1 to § 4) | with consent (Art. 300[44]); compulsory only on grounds in the articles, for pay not below fair value (Art. 300[45]); automatic redemption is possible, but fails if the company lacks the funds to pay in full (Art. 300[46]) |
| Duty | the buyer pays PCC, a tax on civil-law transactions, on market value; rate and filing deadline at podatki.gov.pl | ask the tax adviser |
| Majority to change the articles | two thirds of votes; consent of each shareholder whose rights are reduced (Art. 246 § 1 and § 3) | three quarters of votes, with the same consent rule (Art. 300[98] § 2 and § 3) |

**What this means for vesting.** A "one zloty for everything" result cannot be reached through compulsory redemption, because statute sets a floor. A lower price needs a contractual route (an offer or option), and the lawyer has to check the risk that a court finds it void or reduces a contractual penalty as grossly excessive (civil code Art. 484). *Practice:* an irrevocable offer with notarially certified signatures in an sp. z o.o.; founders who expect options for the team and funding rounds often consider a PSA, where transfers are simpler.

**Also.** Work cannot be contributed to the capital of an sp. z o.o. (Art. 14 § 1); in a PSA it can, but not through the S24 template. A court can exclude a shareholder for important reasons only at the request of all the others, holding more than half of the capital (Art. 266): at 50/50 nobody can.

**Ask the lawyer.** Offer, preliminary agreement or redemption for us? With what deadline? What price for a bad leaver will hold? Which clauses go into the articles?

## de: Germany

**Forms.** GmbH and UG (haftungsbeschränkt).

| Question | Rule |
|---|---|
| Form of transfer | a notarised agreement ([GmbHG](https://www.gesetze-im-internet.de/gmbhg/) § 15(3)) |
| Promise to transfer | an agreement obliging a shareholder to transfer also needs notarial form; a defect is cured once the notarised transfer is concluded (§ 15(4)). So the vesting agreement itself is signed before a notary |
| Restrictions | the articles may make a transfer subject to conditions such as the company's consent (§ 15(5)) |
| Cancellation (Einziehung) | only if the articles allow it; without the holder's consent only if the conditions were in the articles before the holder acquired the share; capital maintenance applies (§ 34) |
| After a change | a new list of shareholders goes to the commercial register without delay; where a notary took part in the change, the notary files it (§ 40(1) and (2)) |
| Majority to change the articles | three quarters of votes cast, notarial record (§ 53(2) and (3)) |

**What courts say.** Clauses that let shareholders remove a co-shareholder without an objective reason are in principle void as contrary to good morals (BGB § 138(1)), unless special circumstances justify them. The Kammergericht Berlin, in an indicative ruling (2 U 94/21), treated founder vesting as such a justified case: it upheld a clause in a shareholders' agreement with investors under which a founder whose employment was ended by ordinary notice in the first year of a three-year vesting had to sell all shares to the co-founders at nominal value. Source: [CMS Germany, Update Gesellschaftsrecht](https://cms.law/en/deu/publication/update-gesellschaftsrecht-april-2025/zulaessigkeit-von-vesting-regelungen). The same note stresses that the outer limits of such clauses are not settled and each is judged on its circumstances. That ruling concerned a cliff with investors involved. It does not say that any price for any leaver after the cliff is safe. The Federal Court of Justice confirmed the principle (II ZR 71/24) and extended it to call options: see `exit-clause-by-country.md`.

*Practice:* a notarised call option or offer in the shareholders' agreement, sometimes combined with redemption provisions in the articles; founders often hold through a personal holding company, which is a tax question.

**Non-compete.** For commercial employees a post-termination ban binds only in writing and with compensation of at least half the last contractual pay per year of the ban (HGB § 74). Whether and how this reaches a shareholder or managing director is a question for the lawyer.

**Ask the lawyer.** Which notarial costs arise now and on each later change? Is our bad-leaver price defensible after the cliff? Do we need redemption in the articles as well as the option?

## fr: France

**Forms.** SAS (the usual choice for startups) and SARL.

| Question | SAS | SARL |
|---|---|---|
| Transfer | free by default; restrictions are written into the articles ([Service Public, SAS](https://entreprendre.service-public.gouv.fr/vosdroits/F37366)) | a sale to an outsider needs the shareholders' approval |
| Clauses available in the articles | approval clause (agrément), pre-emption clause, inalienability for at most ten years | ask the lawyer |
| Majority to change the articles | set by the articles, with at least a majority of votes cast | two thirds of the shares of those present or represented |
| Work as a contribution | possible (apport en industrie) but outside the share capital | ask the lawyer |
| Duty on a sale | a small registration duty on SAS shares, a much higher one on SARL shares; the sale is reported within a short period. Rates and deadline: impots.gouv.fr | |

**What this means for vesting.** The freedom of the SAS articles is the tool, and Service Public itself warns that it makes the articles hard to draft and recommends a specialised lawyer. *Practice:* leaver terms as promises to sell in a shareholders' pact, supported by clauses in the articles. Exclusion of a shareholder must stand in the articles, not only in the pact, as law firms report from a Court of Cassation decision (no 25-18.171): see `exit-clause-by-country.md`.

**Ask the lawyer.** What goes into the articles and what into the pact? How is the price fixed if we disagree? What is the tax position of a founder who sells back at nominal value?

## nl: Netherlands

**Form.** BV.

| Question | Rule |
|---|---|
| Form of transfer | a deed before a civil-law notary established in the Netherlands, with all parties to the transaction party to the deed (Dutch Civil Code [Art. 2:196](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=196); [business.gov.nl](https://business.gov.nl/ending-your-business/selling-or-transferring-your-business/legal-aspects-of-selling-your-business)) |
| Promise to transfer | an ordinary contract obliges the seller to deliver but transfers nothing: without the deed the share does not pass (Art. 2:196) |
| Majority to change the articles | ordinary majority of the general meeting unless the articles ask for more; by notarial deed ([Art. 2:231](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=231)) |
| After a transfer | the board updates the shareholder register; changes are reported to the business register (KVK) |
| Tax | a seller with a substantial interest pays income tax on a gain (business.gov.nl); ask the adviser |

**What this means for vesting.** Because the deed needs the seller, the practical question is what happens if the leaver will not sign. The articles may oblige a holder to offer the shares and may irrevocably authorise the company to transfer them (Art. 2:192(1)(c) and (5)). Ask the notary for that clause and for a power of attorney. *Practice:* founders often hold their shares through a personal holding company, and some structures separate economic rights from votes through a foundation; both are choices for the lawyer and tax adviser.

At 60/40 the larger shareholder can change the articles alone by default. A minority founder should ask for higher thresholds in the articles before signing.

**Ask the notary and lawyer.** Is an irrevocable power of attorney enough? What does each deed cost? Which majority do we write into the articles?

## ee: Estonia

**Form.** OÜ.

| Question | Rule |
|---|---|
| Form of transfer | the transfer must be notarised, and the notary informs the commercial register within two days (Commercial Code § 149(4), in [Riigi Teataja](https://www.riigiteataja.ee/en/)). The articles may waive the notarial form if the share capital reaches the sum named in § 149(6) and is fully paid in; the waiver needs the approval of all shareholders. Read the sum there |
| When the share passes | on entry in the list of shareholders in the commercial register (§ 149(4[1])) |
| Pre-emption | unless the articles say otherwise, on a transfer to a third person the other shareholders have a right of pre-emption for one month (§ 149(2)). The articles may add conditions such as consent, and a transfer in breach is void (§ 149(3)) |
| Majority to change the articles | two thirds of the votes of shareholders taking part in the meeting, or more if the articles say so (§ 175(1)); ordinary resolutions need more than half of the votes represented (§ 174(1)) |
| Contribution by work | a claim for pay cannot be set off against the price of a share at formation |

**What this means for vesting.** The waiver of the notarial form makes later buybacks cheaper and quicker, but only for companies with the paid-in capital that § 149(6) asks for and unanimous agreement. Decide at formation. Only the disposal needs the notary, not the promise to sell: see `exit-clause-by-country.md`.

**E-residents.** A founder living elsewhere still has tax and social security questions in the country of residence. Use `startup-taxes-europe`.

**Ask the lawyer.** Do we waive the notarial form? What form must the option take to be enforceable? How does pre-emption interact with our leaver terms?

## uk: United Kingdom

Outside the EU: check everything separately. **Form.** Private company limited by shares (Ltd).

| Question | Rule |
|---|---|
| Form of transfer | usually a stock transfer form, without a notary |
| Duty | stamp duty, payable by the buyer, on paper transfers above a small amount (rate and limit: [GOV.UK, Tax when you buy shares](https://www.gov.uk/tax-buy-shares)) |
| Majority to change the articles | special resolution, at least 75% ([Companies Act 2006, s. 283](https://www.legislation.gov.uk/ukpga/2006/46/section/283)) |
| Removing a director | by ordinary resolution at a meeting, with special notice, whatever an agreement between company and director says; the director keeps any claim to compensation ([s. 168](https://www.legislation.gov.uk/ukpga/2006/46/section/168)) |
| Minority protection | a member may petition the court where the company's affairs are conducted in a way unfairly prejudicial to members' interests ([s. 994](https://www.legislation.gov.uk/ukpga/2006/46/section/994)) |

**What this means for vesting.** Put the buyback rules in the articles or the shareholders' agreement. *Practice:* leaver provisions in the articles requiring a compulsory transfer, or unearned shares converting into shares with no value; and tax rules for shares received in connection with work, with filings that have short deadlines. Look for the filing rules under "employment related securities" at [HMRC](https://www.gov.uk/government/organisations/hm-revenue-customs), and ask a solicitor and an accountant before shares are issued, not after.

**Ask the solicitor.** Compulsory transfer or conversion? What must be filed with the tax authority and by when? Can the company buy the shares itself?

## other: any other country

Do not reason by analogy from the six above. Write these questions into the term sheet and take them to a company lawyer, or to the notary who forms the company:

1. What form must a transfer of shares take? Does a promise or an option to transfer need the same form?
2. When do the rights pass to the buyer: on signing, on entry in a register, on notice to the company?
3. Can the company cancel or buy its own shares? On what conditions and at what minimum price?
4. What majority changes the articles, and can we raise it?
5. How do courts treat clauses that force a shareholder out, and what price for a bad leaver will hold?
6. Can work be a contribution to capital?
7. What duty or tax arises on a buyback at nominal value, for the buyer and for the seller?
8. What must be filed after a transfer, with whom, and by when?
9. Do spouses or heirs acquire rights in the shares, and can the articles limit that?

Where to look first: the companies act on the official legislation portal, the company register's guidance pages, and the "Your Europe" business portal of the European Union for links to national authorities.

## Cross-border teams

When founders live in different countries: the company's law governs the shares; each founder's home country taxes that founder; the founders' agreement can choose its governing law and court or arbitration, but cannot escape the company-law forms above. Decide the place of the company first (`company-formation`), then come back to this file.

## Converting to a US parent ("flip")

Some accelerators and investors ask for a US parent company. Y Combinator's FAQ says a company incorporated outside the United States, Canada, Singapore or the Cayman Islands will need a parent company in one of those places, and that this takes significant effort. The founders' agreement and vesting are then redone under that law, and the exchange of shares can trigger tax at home. Do not design the European agreement around a flip that may never happen, and do not flip without a tax adviser.
