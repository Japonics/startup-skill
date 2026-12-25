# Product liability for software and missing updates

Directive (EU) 2024/2853 replaces the rules of 1985. This page covers software products and updates. Damage caused by AI agents acting on their own: `ai-agent-liability`.

## 1. What changes for a software founder

- **Software is a product**, installed or used as a service, AI included (Art. 4(1), recital 13). So pure SaaS that is outside the CRA can still be a product here. Information, the content of files and mere source code are not.
- **Liability without fault.** The injured person shows damage, a defect and the link between them. Your care is no defence.
- **Only people can claim**, not companies: death and injury including recognised harm to mental health, damage to property other than the product itself and other than property used only professionally, and loss or corruption of data that is not used for professional purposes (Art. 6).
- **You cannot contract out of it** towards the injured person (Art. 15). "As is" in your terms does nothing here.

## 2. Defect through security and updates

A product is defective when it lacks the safety a person may expect or the law requires. Courts look, among other things, at foreseeable use, learning after deployment, effects of connected products, and **safety-relevant cybersecurity requirements** (Art. 7(2)). So breach of the CRA becomes an argument in a private claim.

Normally a maker is free if the defect did not exist when the product was placed. That defence **falls away while the product stays under your control**, if the defect comes from (Art. 11(2)): a related digital service; software, updates included; the **lack of updates or upgrades needed to maintain safety**; or a substantial modification. You are in control as long as you can supply updates yourself or through others (Art. 4(5)).

Limits: the directive does not itself create a duty to provide updates, and you do not answer because a user failed to install an update you supplied (recital 51). Therefore keep proof: which update, when offered, how users were told.

**Evidence.** A court can order you to disclose relevant evidence (Art. 9). If you do not, or if you breached mandatory safety requirements meant to prevent this damage, the defect is presumed (Art. 10(2)). The technical file, the triage notes and the update log are your defence. No papers is the worst position.

## 3. Who pays

Manufacturer, maker of a defective component, whoever substantially modifies the product outside the maker's control, and where the maker is outside the Union: importer, authorised representative, fulfilment provider. A distributor or a platform only in the cases of Art. 8.

- **Open source** developed or supplied outside a commercial activity is out (Art. 2(2)). If you build it into your product, you answer for the defect, not the volunteer (recital 15).
- **Small software supplier:** the integrator may agree in the contract not to take recourse against a micro or small maker of a software component (Art. 12(2)). If you sell an SDK or component to larger companies, ask for this clause and have the lawyer check that national law carries it: `b2b-contracts`.

Time limits: three years from knowledge of damage, defect and maker (Art. 16). The right ends 10 years after placing, 25 for injuries that show late (Art. 17). A substantial modification restarts it.

## 4. From when, and in which country

The directive covers products placed on the market **after 8 December 2026**. The text first said 9 December: a corrigendum of 7 May 2026 changed Art. 2(1). Older products stay under the old national rules. A directive works through national law, so the national act decides.

| Country | State found on 25 December 2026 |
|---|---|
| de | done: Gesetz zur Modernisierung des Produkthaftungsrechts, BGBl. 2026 I Nr. 321. In force 9 December 2026; products placed up to 8 December 2026 stay under the old act |
| nl | done: implementing act Stb. 2026, 422, in force 9 December 2026 (Stb. 2026, 423), in the Civil Code |
| pl | late: no act found among the prints and acts of the Sejm. A government draft would change the Civil Code. Old rules apply for now |
| fr | late: no text found. The ministry said in reply to a parliamentary question that work on Arts 1245 ff. of the Civil Code was under way |
| ee | nothing found, no measure notified: check Riigi Teataja |
| uk | not bound. Consumer Protection Act 1987 applies; whether software alone is a product there is disputed (`ai-agent-liability`). For sales to consumers in the EU the EU rules matter |

A late state does not mean no risk: courts read old law in the light of the directive as far as it goes, and you sell across borders. Ask the lawyer which law applies to your main customer countries.

## 5. What to do

1. Decide for each product: can it hurt a person, damage a home, or destroy private data? If yes, this page is a priority, not a formality.
2. Put safety-relevant failures into the risk assessment, not only attacks.
3. Keep versions, release dates, update offers and advisories for at least 10 years.
4. State the end of support clearly, and what users should do then: disconnect, replace, export.
5. Ask an insurance broker whether your policy covers product liability for software, and cyber events separately.
6. Terms: no promise of "absolute safety", no void exclusions: `terms-of-service`.
