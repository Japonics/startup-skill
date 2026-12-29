# When the founder is the buyer

Vendor terms, a tool the company stands on, or a contract with a software house. The founder has less to negotiate and more to decide: use, use with limits, or look for another.

## Contents

1. Decide how much review it deserves
2. Vendor terms: the ten points
3. What EU law adds for cloud services and data
4. A contract with a software house or freelancer
5. Accept, limit or leave

## 1. Decide how much review it deserves

| The service | Review |
|---|---|
| Can be replaced in a day, holds no personal or secret data | Read price, renewal, exit. Ten minutes |
| Holds customers' data | Also the data processing agreement (`data-processing-agreement`), location, use for training, breach notice |
| The product does not run without it | Also price changes, suspension, liability, export, notice of end of service |
| Costs more than a month of the company's spending, or runs for more than a year | All of it, and a lawyer for the parts marked in SKILL.md |

Terms accepted by a click bind the company as a signature does. Save the version accepted: PDF, date, who clicked.

## 2. Vendor terms: the ten points

1. **Renewal and notice.** Last day to cancel, the form of notice, the length of the new term. Into the calendar now.
2. **Price changes.** May they raise the price during the term? By how much on renewal? Can you leave?
3. **Usage and overage.** What happens above the limit: a stop, a bill or a call? Set a spending limit in the settings.
4. **Changes to the service.** May they remove the feature you buy it for?
5. **Suspension.** For what, with what notice? A disputed invoice should not switch off your product.
6. **Your data.** Ownership, export format, time to export after the end, deletion.
7. **Their use of your data.** Analytics, "service improvement", training models. Look also in the privacy policy, the AI terms and the settings.
8. **Their liability.** Usually a cap near the fees of a few months. You cannot change it, so compare it with what you promise your own customers. The gap is your risk: write it down.
9. **What you owe them.** An indemnity from you for "your content and your users" is usual. Without a cap it is not harmless.
10. **Law and court.** Terms under the law of another continent mean you will never sue. Pay monthly, keep your own backup, keep an exit.

For each point: found where, what it says, risk for us, what we do about it. Settings and architecture often solve what negotiation cannot: a second provider, an export every night, monthly billing.

## 3. What EU law adds for cloud services and data

**Switching.** The Data Act (Regulation (EU) 2023/2854), Chapter VI, covers "data processing services", which takes in many cloud and software services offered on demand. The contract must let the customer switch or move its data to its own infrastructure: a notice period of at most two months, a transition of at most 30 days as a rule, help with the move, and export of data (Art. 25). Providers may charge for switching only at cost during a transition period and nothing after it (Art. 29): read there which stage applies on the day of signing. There are exceptions for largely custom-built services and for test versions (Art. 31). Open the [current text on EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R2854) and look for amendments of Chapter VI before you rely on it. Details, and what it means for your own product, are in `data-act-and-switching`.

What to look for in a long vendor contract: does it say how you switch and with what notice? An early termination fee is not automatically forbidden, but must have been made clear before the contract (Art. 29(4)).

**Unfair data terms.** Art. 13 of the Data Act (see `national-law.md`, section 2) can help against an imposed term that lets a vendor use your commercially sensitive data to your harm, or keeps you from a copy of your data. You must have tried to negotiate.

**Testing what you bought.** A lawful user of a program may observe, study and test how it works, and make a necessary back-up copy. Decompiling for interoperability is allowed under conditions. Contract terms against these rights are void (Directive 2009/24/EC, Art. 5(2), 5(3), 6 and 8). It applies to a copy of a program you may use. For a service that runs only on the vendor's servers, ask a lawyer.

## 4. A contract with a software house or freelancer

Turn the seller's table around:

| Point | What the founder needs |
|---|---|
| Rights | Transfer of all economic rights in the code, in the form the law requires, on payment for each part, including the right to change it. Otherwise you do not own your product. See `ip-and-open-source` |
| Their existing code and open source | A list, with a licence broad enough to run, change and sell the product |
| Accounts | Repository, cloud, domain and stores in the company's name from day one |
| Acceptance | Criteria written before the work, payment by stages |
| Price model | Fixed price for a fixed list, or time with a ceiling and a weekly report |
| People | Who works on it, may they hand it to others, confidentiality |
| Faults after delivery | How long, what is free |
| Exit | You can stop after each stage and receive everything made up to that day |
| AI tools | Which ones they use on your code and data, and under which settings |

Japonics builds software and can be the other side of such a contract. Have your own lawyer check it, ours included.

## 5. Accept, limit or leave

End the buyer's review with one of three verdicts and its reason:

- **Use.** The risks are ordinary and written down.
- **Use with limits.** Name them: no personal data, monthly plan only, export switched on, a second provider ready, spending limit set.
- **Look for another.** It trains on customers' data, holds the only copy of ours, or can switch us off without notice, and none of this can be changed.
