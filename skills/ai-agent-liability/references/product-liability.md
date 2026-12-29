# Product liability for software and AI

Read this when the agent could injure someone, damage property or destroy private data, or when a founder has heard that "AI is now a product".

Source: [Directive (EU) 2024/2853](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024L2853). Art. 2(1) says from which placing on the market or putting into service it counts. Read it with the corrigendum that EUR-Lex shows on the page of the act, because the first text gave another day. Products placed on the market before that stay under the law that carried out Directive 85/374/EEC (Art. 21). Security updates and end of support: `cyber-resilience-act`.

## 1. What it covers and what it does not

| Question | Answer | Provision |
|---|---|---|
| Is software a product? | Yes, also when it is used through the cloud. An AI system is software. | Art. 4(1), recital 13 |
| Is information a product? | No. The content of files and mere source code are not. | recital 13 |
| Free and open-source software? | Outside, if developed or supplied outside a commercial activity. A company that builds it into its paid product answers for it. | Art. 2(2), recitals 14 and 15 |
| Who can claim? | Natural persons. Not companies. | Arts 1 and 5 |
| For what? | death and injury, including medically recognised harm to mental health; property, except property used only for a profession; destruction or corruption of data not used for a profession | Art. 6 |
| Not for what? | pure financial loss, breach of privacy, discrimination by themselves | recital 24 |

So the wrong order of 500 chairs is not a product liability case. Wrong medication advice acted on by a patient, a robot, a door lock, or an agent that wipes a family's photo archive can be one.

## 2. When it is defective

The product does not give the safety a person may expect or the law requires (Art. 7). The court looks among other things at:

- the presentation and the use that can reasonably be **foreseen**, including misuse (Art. 7(2), recital 31). A warning does not repair an unsafe design;
- the ability to learn or gain new features after the sale;
- the effect of other products expected to work together with it;
- safety requirements, including cybersecurity that matters for safety. For products with digital elements see the `cyber-resilience-act` skill;
- the moment the product left the manufacturer's **control**. If you can still send updates, you have control (Art. 4(5)).

## 3. Who is liable

1. The **manufacturer** (Art. 8(1)(a)). That includes a company that puts its own name on the product, and one that develops it for its own use (Art. 4(10)).
2. The maker of a **component**, within the manufacturer's control, that made the product defective (Art. 8(1)(b)). A related digital service counts as a component. A model can be one.
3. The importer, the authorised representative, and in some cases the fulfilment provider, when the manufacturer is outside the EU (Art. 8(1)(c), 8(3)).
4. Whoever **substantially modifies** the product outside the original manufacturer's control (Art. 8(2)). Continuous learning can bring about such a modification (recital 40).
5. A distributor that does not name the responsible company within one month of the request (Art. 8(3)).

**Deployer or manufacturer?** A business that only uses the agent is not the manufacturer. It becomes one if it sells the agent under its own name or changes it substantially. It still answers under contract and fault law, and as controller.

## 4. Proof: why the log matters

- A court can order you to disclose relevant evidence if the claim is plausible (Art. 9). Trade secrets are protected, not exempt. Technical evidence may have to be presented in an understandable form.
- The defect is **presumed** if you do not disclose, if the product breached a mandatory safety rule meant to prevent this damage, or if an obvious malfunction caused it (Art. 10(2)).
- If proof is excessively difficult because the product is complex, the court can presume the defect, the causal link or both when they are likely (Art. 10(4)). The recitals name machine learning.

A company without logs, versions and test records loses the chance to rebut. See `controls-and-evidence.md`.

## 5. Defences and time

- Art. 11 lists the exemptions. "The defect did not exist when we sold it" does **not** help if the cause is your software, your update, your related service or a missing security update, as long as that was in your control (Art. 11(2)).
- Liability towards the injured person cannot be excluded or limited by contract (Art. 15).
- Claims expire three years after the person knew or should have known (Art. 16). The right ends ten years after the product was placed on the market, 25 for latent injury (Art. 17).
- Several liable companies are liable together (Art. 12(1)). Between themselves they settle who bears the cost under national law and their contract (Art. 14). A micro or small enterprise that supplies a software component can agree with the manufacturer who builds it in that the latter has no recourse against it (Art. 12(2)). If you sell a component to a larger company, ask for that clause.

## 6. Find the national act

The directive binds a company through a national act (Art. 22 sets the deadline for the states). States do not finish at the same time. For each country where the product is sold:

1. Open the [national transposition measures](https://eur-lex.europa.eu/legal-content/EN/NIM/?uri=CELEX:32024L2853) on EUR-Lex and the place in the table.
2. Read in the act itself from which placing on the market it applies, and what covers older products.
3. **Act found and applying:** cite its sections, not the directive's articles. **Act found, not applying yet:** put its start date into the plan and describe both regimes. **No act:** say so with the day you looked, and give the general national rules in the table.

| Country | Where to look | What to look for |
|---|---|---|
| **de** | [Produkthaftungsgesetz](https://www.gesetze-im-internet.de/prodhaftg_2026/), an act of its own for this directive | software § 2 no. 3; no exclusion § 18; evidence § 19; presumptions § 20; which products stay under the older act § 23 |
| **nl** | [BW Book 6](https://wetten.overheid.nl/jci1.3:c:BWBR0005289&boek=6&artikel=185), Arts 6:185 to 6:193 | software in the definition of product; no exclusion 6:192; the transition rule in the Staatsblad |
| **pl** | Civil Code in [ISAP](https://isap.sejm.gov.pl/), Arts 449(1) to 449(11) on a dangerous product. Bills: [RCL](https://legislacja.rcl.gov.pl/) and the [Sejm](https://www.sejm.gov.pl/sejm10.nsf/proces.xsp) | does "product" name software; is there a separate act on liability for defective products |
| **fr** | [Code civil](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006070721), Arts 1245 to 1245-17. Bills: [Sénat](https://www.senat.fr/) | does Art. 1245-2 (definition of product) name software; a bill adapting French law to EU law |
| **ee** | VÕS § 1061 and following in [Riigi Teataja](https://www.riigiteataja.ee/en/), in the Estonian text. Bills: [Riigikogu](https://www.riigikogu.ee/tegevus/eelnoud/) | § 1063 names computer software among products; whether evidence and presumptions follow the directive |
| **uk** | [Consumer Protection Act 1987, s. 1](https://www.legislation.gov.uk/ukpga/1987/43/section/1) | not bound by the directive. A product is goods or electricity, and whether software alone is one is disputed. Read the [Law Commission's project page](https://lawcom.gov.uk/project/product-liability/) for the state of reform |
| **other** | the EUR-Lex list and the national register of acts | the same points |

Where a state is late, a claim against a company usually still runs under the older national law, which courts read in the light of the directive as far as they can. How far that goes for software is a question for the lawyer. **Do not tell a founder in a late country that nothing changed.** Sales into a country with an act in force fall under that act, and the other acts have to follow.

Northern Ireland has its own position under the Windsor Framework. Ask a lawyer there.

## 7. What to do

1. Write one sentence: "The worst our agent can do to a person's body, property or private data is ...". If the honest answer is "nothing", note it with the reason and move on.
2. If not: a lawyer for product liability, an insurer who confirms cover for software as a product, and a safety file: intended use, foreseeable misuse, tests, versions, updates, complaints.
3. Decide how long you deliver security updates, and deliver them.
4. Do not let customers relabel or retrain the agent without a clause on who becomes the manufacturer.
