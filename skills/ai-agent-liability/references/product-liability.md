# Product liability for software and AI

Read this when the agent could injure someone, damage property or destroy private data, or when a founder has heard that "AI is now a product". Checked 2026-12-25.

Source: Directive (EU) 2024/2853. It applies to products placed on the market or put into service **after 8 December 2026** (Art. 2(1), as corrected on 7 May 2026; the first text said 9 December). Older products stay under the old rules. Security updates and end of support: `cyber-resilience-act`.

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

## 6. State of national law on 2026-12-25

Member States had to transpose by 9 December 2026 (Art. 22).

| Country | State | How it was checked |
|---|---|---|
| **de** | In force since 9 December 2026: new Produkthaftungsgesetz. Software § 2 no. 3; no exclusion § 18; evidence § 19; presumptions § 20; the old act for products placed on the market until 8 December 2026 § 23 | text opened |
| **nl** | In force since 9 December 2026: act of 11 November 2026, Stb. 2026, 422, commencement Stb. 2026, 423. BW 6:185 and following; no exclusion 6:192 | both bulletins opened |
| **pl** | Not transposed. A draft was published in September 2026 | law firm's overview of 9 December 2026 |
| **fr** | Not transposed. No bill published | same overview |
| **ee** | Not transposed. No bill in parliament. The existing act already treats computer software as a movable for product liability (VÕS § 1063(1), read in an older English translation) | same overview, and the act |
| **uk** | Not bound. Consumer Protection Act 1987, s. 1: goods or electricity. Whether software alone is a product is disputed. The Law Commission consults until 14 January 2027 on bringing software and AI in | Commission's project page and the act opened |
| **other** | Check the national register of acts and the national measures page of the directive on EUR-Lex | |

Where a state is late, a claim against a company usually still runs under the old national law, which courts read in the light of the directive as far as they can. How far that goes for software is a question for the lawyer. **Do not tell a founder in Poland, France or Estonia that nothing changed.** Sales into Germany and the Netherlands already fall under the new rules, and the national act will come.

Northern Ireland has its own position under the Windsor Framework. Ask a lawyer there.

## 7. What to do

1. Write one sentence: "The worst our agent can do to a person's body, property or private data is ...". If the honest answer is "nothing", note it with the reason and move on.
2. If not: a lawyer for product liability, an insurer who confirms cover for software as a product, and a safety file: intended use, foreseeable misuse, tests, versions, updates, complaints.
3. Decide how long you deliver security updates, and deliver them.
4. Do not let customers relabel or retrain the agent without a clause on who becomes the manufacturer.
