# Which refund applies: decision tree (internal)

Go from the top. Stop at the first "Result".

```text
1. Who sold it?
   An app store or a merchant of record is named as seller on the receipt
      -> Result A: point to the seller's refund page, help with faults, log it.
   We did -> 2

2. Who bought it?
   Clearly a company, for its business
      -> Result B: the contract and the business policy decide.
   A private person, a sole trader who may be protected, or unclear -> 3

3. What is the problem?
   It does not work, is not as described, never arrived -> 7
   Charged twice, by mistake, after a cancellation -> Result C: refund the wrong charge in full.
   Changed their mind, or no reason given -> 4

4. Is there a withdrawal right for this product?
   Digital file, with consent, acknowledgement AND confirmation on record -> Result D: right lost.
   Service fully performed, with information on the right, request AND acknowledgement on record -> Result D.
   Made to order, perishable, seal broken (hygiene, software), leisure on a fixed date -> Result D.
   One record is missing, or none of these -> 5

5. Is the notice in time?
   Run: refund_calc.py deadline. Were they informed? If not, 12 months more.
   UK subscription under the 2024 Act: is this a new cooling-off period after a trial or a yearly renewal?
   In time -> 6
   Late -> Result E: no withdrawal. Stop the renewal, check goodwill, ask about faults.

6. How much?
   Run: refund_calc.py amount.
   Service, informed and request on record -> Result F: pro rata refund.
   Service, one of them missing -> Result G: full refund.
   Digital file, one of three records missing -> Result G.
   Goods -> Result H: price + standard delivery, minus proven loss of value; may wait for the goods.

7. Fault
   Can it be fixed in a reasonable time, at no cost to the customer?
      Yes -> Result I: fix, give a date.
      No, failed, refused, or serious -> Result J: customer chooses a lower price or the end of the contract.
         Ending needs more than a minor fault, and we have to prove that it is minor.
         Continuous service: price for the faulty time + the prepaid rest.
      Never delivered -> ask for a last short date, then Result G.
```

## Special cases

| Case | Do this |
|---|---|
| Unused credits, first 14 days | Result G for the unused part; used part as in the policy the lawyer approved |
| Failed AI run | return the credits by the system, not by request |
| Chargeback open | no parallel refund. Answer the provider with the log, tell the customer |
| Wants credit instead of money | only if they ask or expressly accept |
| Our shutdown or the end of a plan | refund the prepaid rest to everyone, before they ask |
| A threat, a lawyer's letter, an authority's letter, an injury, damage by an agent | stop, keep the records, call the lawyer |
