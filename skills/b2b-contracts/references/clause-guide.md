# The clauses in plain words

How to use: for each clause read what it does, what the founder must decide, what the other side will say, and the fallback. The drafting notes inside the templates (`--notes`) say the same for the exact wording. Sentences about habits in negotiation are rules of thumb, not statistics.

Contents: 1. Before the clauses. 2. Clauses in the order of the subscription agreement. 3. Clauses to refuse. 4. How to answer a redline.

## 1. Before the clauses

**Settle three numbers with the founder first.** (1) The largest loss you could cause in one year, in euro. (2) What the insurance pays. (3) The yearly fee. The liability clause, the discount and the length of the term follow from them.

**A fair first draft is the fastest draft.** If the other lawyer finds one hidden trap, they read the rest with suspicion. The templates give the customer what a careful customer asks for anyway, and keep your position on four points: limited liability, ownership of the product, payment, and no unlimited free work.

## 2. Clauses

| Clause | What it settles | Founder decides | They will say | Fallback |
|---|---|---|---|---|
| Order of documents | which text wins | nothing, keep it | "our purchase conditions apply" | purchase order number yes, their conditions no |
| Description of the service | what you must deliver | one honest sentence | "list all functions for the whole term" | right to leave and money back if a paid function disappears |
| Use and users | who may log in | group companies yes or no, by name | "all affiliates, present and future" | affiliates within the ordered quantity |
| Changes to the product | whether you may develop it | notice period | "no changes without consent" | notice plus exit |
| Repair and price reduction | what happens when it does not work | nothing, keep it | "penalty for each fault" | service credits in the SLA |
| Prices and increases | next year's price | maximum increase, notice | "fixed for five years" | fixed for the first term, then a ceiling |
| Payment | when money arrives | days, annual or monthly | "we pay after 90 days" | longer payment against annual invoice in advance: `references/late-payment.md` |
| Customer data | who owns and uses it | AI training: never, or only with separate consent | "delete the statistics clause" | give up statistics, it is worth little |
| AI features | that results can be wrong, who is told | functions, on or off | "guarantee correct results" | promise the check and the switch, not the result |
| Security and incidents | measures and speed of warning | hours you can keep at the weekend | "24 hours, free audits" | 48 hours, one audit a year with a day limit |
| Confidentiality | what stays secret | years | "for ever" | for ever for trade secrets and data, years for the rest |
| Ownership | the product stays yours | nothing, keep it | "we paid for the feature" | permanent right to use a custom piece: statement of work |
| Third-party claims | who defends when somebody claims rights | nothing, but check your code first | "for all claims of any kind" | copyright and trade secrets fully, patents as far as known |
| Liability | how much you can lose | two amounts | "unlimited" | a higher sum for data: `references/liability-and-caps.md` |
| Term and renewal | how long both are bound | term, notice, reminder | "no renewal" | renewal by a new order form |
| Ending for cause | when a side may leave at once | days to put things right | "also for convenience" | allowed with notice after the first year |
| Suspension | when you may block access | grace period | "never without a court" | never without notice, except danger |
| Leaving with the data | switching rights | early exit: money back, or a stated charge | nothing, it is the law | see below |
| Assignment | what happens if you sell the company | nothing, keep the exception | "only with our consent" | right to leave if the buyer competes with them |
| Law and courts | where disputes go | country | "ours" | `references/law-and-courts.md` |

### Leaving with the data

Chapter VI of the Data Act (Regulation (EU) 2023/2854) applies to providers of data processing services, which includes much online software. The written contract must hold the points of Art. 25: notice of two months at most, a transition of 30 calendar days, help and continuity during it, an exhaustive list of exportable data, at least 30 days to retrieve them, full erasure afterwards. If 30 days are technically not feasible, you say so within 14 working days and name a period of at most seven months. Art. 29(1) to (3) bans charges for switching after a transition period and limits them to the direct cost during it. The template charges nothing, so it fits both stages. If the founder wants to charge, open Art. 29 at https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R2854 and read which stage applies on the day of signing.

Exceptions: a service mainly custom-built for one customer (Art. 31(1)) and a non-production version for testing during a limited time (Art. 31(2)). You must tell the customer before signing which duties do not apply (Art. 31(3)). Before you rely on Chapter VI, open the same page, choose "Current consolidated version" and look for three things: an amendment of Arts 23 to 31, an exception for your size or kind of service, and the transition rule for contracts already signed (Art. 50). An amendment found: follow the new wording and tell the lawyer. None found: use the template as it is. The skill `data-act-and-switching` goes further.

The founder's decision that remains is the **early exit from a fixed term**. The Act assumes that a penalty for early termination can exist and requires clear information before the contract (Art. 29(4)). How high it may be is not settled in the text. The template offers a refund or a stated share of the remaining fees. The refund is the easiest to sell. The full remaining fee is left out on purpose: it invites a dispute.

## 3. Clauses to refuse, or to take to a lawyer first

- **Unlimited liability for ordinary negligence.** One event ends the company.
- **Exclusivity**, for a sector or a country, without a price that replaces the lost customers.
- **"The best price you give anyone."** It turns each later discount into a debt, and nobody can prove that it is kept.
- **All results of any work belong to the customer.** It can cover your core product.
- **A right to the source code at any time.** Fallback: an escrow arrangement with narrow release conditions, paid by the customer.
- **Penalties for each breach without a ceiling**, and penalties next to full damages.
- **Changes to the customer's policies bind you automatically.** Accept a dated version.
- **Unlimited audits, by anyone, at your cost.**
- **A ban on hiring anyone who ever worked for them**, or a ban on serving their competitors. Competition and labour law limit such clauses.
- **Set-off and holding back payments for any claim.** Accept it for claims that are undisputed or decided by a court.

## 4. How to answer a redline

1. Run `python3 scripts/document.py compare` with your sent HTML and their Word file. It also shows changes made without tracking.
2. Sort the changes: harmless, a question of price, a question of survival. Accept the first group at once and say so. It buys goodwill for the third.
3. For each change in the third group write one sentence on the reason, one counter-offer from the fallback column.
4. Put open points into one table and one call. Two people decide, not eight people commenting.
5. Change the facts in the JSON file, not in the Word file, and render again. A changed wording goes into a copy of the template next to the JSON file.
6. A new sentence that nobody on your side understands goes to the lawyer. It is cheaper than a clause you guessed at.
