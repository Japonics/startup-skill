# Payment methods and fees by country

Load this for steps 3 and 4. It holds no fees: they change, differ by account and are negotiable with volume. It says which methods matter where, how a fee is built, and how to compare price lists. Read the figures on the provider's page on the day, and write the provider, the page and the date next to each one.

## How Europe pays

Cards work everywhere. In several countries people look for something else first, and a checkout without it loses them. One local method per country that matters is the rule.

| Method | Where it matters | Usual shape of the fee | Renews a subscription by itself? |
|---|---|---|---|
| Consumer card from the EEA | everywhere | percentage plus fixed | yes |
| Business card | business buyers | as above, with a higher percentage | yes |
| Card from outside the EEA, UK cards included | the UK and the rest of the world | as above, higher again | yes |
| Cartes Bancaires | France | priced with cards or on its own line | yes |
| SEPA Direct Debit | subscriptions in the euro area | fixed, plus a charge for a failed or reversed debit | yes |
| iDEAL, becoming Wero | the Netherlands | fixed | not by itself: ask the provider how renewals are collected |
| Wero | Germany, Belgium, France and spreading | varies by country | ask the provider |
| Bancontact | Belgium | percentage plus fixed, or fixed | ask the provider |
| BLIK | Poland | percentage plus fixed | ask the provider |
| Przelewy24 and other pay-by-link | Poland | percentage plus fixed | no |
| EPS | Austria | percentage plus fixed | no |
| Klarna and other pay-later | Germany, Austria, the Netherlands, the Nordics | the highest percentage on the list, varies by country | check |
| Pay by Bank | several countries | small percentage plus fixed, sometimes with a cap | no |
| MB WAY, Multibanco | Portugal | percentage plus fixed | no |
| Bizum | Spain | percentage plus fixed | no |
| Swish | Sweden | percentage plus fixed, sometimes with a cap | check |
| MobilePay | Denmark, Finland | percentage plus fixed | check |
| TWINT | Switzerland | percentage plus fixed | check |
| SEPA bank transfer | business customers | the bank's own fee | no |

The EEA is the EU plus Iceland, Liechtenstein and Norway. "Check" and "ask the provider" mean: open the provider's page for that method, and write the answer with page and day. Which methods are offered, and whether they support recurring payments, depends on the country where the account is registered.

## Where to read the fees

| Provider | Price list | Look for |
|---|---|---|
| Stripe | https://stripe.com/ie/pricing and https://stripe.com/ie/pricing/local-payment-methods (choose the company's country) | base fee per card type, local methods, and separate lines for subscriptions, invoicing, tax, fraud screening, conversion |
| Mollie | https://www.mollie.com/pricing | one line per method, card tiers, payout fees |
| Adyen | https://www.adyen.com/pricing | a fixed processing fee plus the cost of the method, minimum invoice |
| Przelewy24 | https://www.przelewy24.pl/en/offer/commissions-and-fees | transfers, BLIK and cards in Poland, activation fee, recurring billing |
| Paddle and other merchants of record | https://www.paddle.com/pricing | one combined fee, and what it leaves out |

Check that the page is for the company's own country and currency, and whether VAT is added to the fee.

## Bank transfer: the name must match the account

Before a customer approves a euro transfer, their bank compares the name they typed with the holder of the IBAN and warns them when the two differ (Verification of Payee, [Regulation (EU) No 260/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012R0260) Art. 5c). The payer can still go on, but a warning on a first invoice looks like fraud. So:

- Print on the invoice, the contract and the payment page the **exact name of the account holder** as the bank has it. For a company that is normally the registered name with its legal form, not the brand. If the brand is better known, write "Account holder: [registered name], trading as [brand]".
- Ask your bank which name it returns, and whether a trading name can be added to the account.
- Send yourself a small transfer from another bank and read what it says.
- When you pay suppliers, a mismatch is a reason to stop and call a known number, not to click on.

The start differs between euro countries and the others: read Art. 5c and ask the bank. Accept an IBAN from any country in the EU (Art. 9 of the same regulation).

## Reading a price list without missing half of it

A fee has a base and extras. The base is what the page shows in large type. Go down this list and write a number or "does not apply" on every line:

1. **Base:** percentage, fixed part, cap or minimum.
2. **Card type:** consumer or business, EEA or not. Use the founder's real mix, not the cheapest line.
3. **Currency conversion**, if customers pay in one currency and the payout comes in another.
4. **Modules:** subscriptions, invoices, tax calculation, fraud screening. Each is often charged on the whole volume.
5. **Things that go wrong:** dispute, failed debit, reversed debit, lost pay-later dispute.
6. **Refund:** usually free to issue, while the fee of the original payment is not returned. Confirm it.
7. **Payout:** frequency, fee, minimum.
8. **Standing cost:** monthly fee, activation fee, minimum invoice.
9. **Contract:** notice for fee changes, exit, exclusivity.

The fixed part decides the result for small amounts and the percentage for large ones. A capped fee wins on large invoices.

## Methods that ended or are changing

- **giropay** (Germany) has been shut down. Remove it from any plan or guide.
- **iDEAL** is becoming **Wero**. Providers show the two names together. Wero, run by the European Payments Initiative, is built on instant account-to-account payments and is being opened for online shops country by country. Check the provider's page for the state on the day.
- Guides written a year ago recommend services that have closed. Open the provider's own news page before you plan with it.

## Country notes

### pl

- **Customers expect:** BLIK first, then fast bank transfers ("pay-by-link") and cards. A shop for Polish consumers without BLIK loses sales.
- **Providers:** compare an international provider with at least one Polish one. Local lists are often cheaper per payment and price recurring billing individually. Count the integration time and subscription handling too.
- **Currency:** price in PLN for Polish consumers. Check the conversion fee if payouts are in euro.
- **Merchant of record:** check whether BLIK is available there.
- **Invoices:** national e-invoicing (KSeF) rules apply to Polish companies. Ask the accountant how payment reports feed it.

### de

- **Customers expect:** cards, SEPA Direct Debit, pay-later by invoice (Klarna) and wallets. Ask the provider whether Wero is open for your account.
- **Subscriptions:** SEPA Direct Debit has a fixed fee and no expiring card, but the customer can reverse a payment for 8 weeks without giving a reason.
- **Law to know:** consumer subscriptions concluded on a website need a cancellation button under § 312k BGB. See `references/checkout-law-and-texts.md`.

### fr

- **Customers expect:** cards, most of which carry the Cartes Bancaires mark alongside Visa or Mastercard. Look whether the provider prices that mark separately.
- **Pay-later** can cost more here than in Germany at the same provider: read the French line.

### nl

- **Customers expect:** iDEAL, now shown as iDEAL | Wero. Its fee is usually fixed, which makes it cheaper than a card for all but the smallest amounts.
- **Subscriptions:** iDEAL is a one-off payment by design. Providers commonly offer a first payment with iDEAL that sets up SEPA Direct Debit for renewals. Open the provider's documentation on iDEAL and recurring payments and confirm it for the company's account.
- **Merchant of record:** ask whether it offers iDEAL. For a Dutch consumer product a "no" is close to a veto.

### ee

- **Customers expect:** a link to their own bank ("bank link") and cards. Local banks and some providers offer bank links. International providers cover this with Pay by Bank where available: check.
- Estonian companies are often run from abroad through e-Residency. The payment account still needs verified company details, a representative and a bank account. Ask the provider in advance what it needs when the directors live in another country, and start early.

### uk

- Outside the EU and the EEA. From an EEA account, UK cards are not priced as EEA cards. A UK company uses the UK price list: open it.
- Price in pounds for UK consumers.
- Strong customer authentication applies under UK rules. VAT on digital services to UK consumers is due in the UK. Consumer cancellation rights come from UK law, not from the EU directive. Check each separately.

### other

- Look up the country's most-used online method in the provider's own country guide and switch it on next to cards. The table names one for Belgium, Austria, Portugal, Spain, Sweden, Denmark, Finland and Switzerland.
- Ask the provider four things: does it accept companies from this country, which methods renew automatically, how often it pays out, and what a dispute costs.
- A local provider or the company's bank is sometimes cheaper for sales in one country. Ask for an offer and compare it in the calculator.

## Choosing a provider

- **Stripe:** ready-made subscriptions, hosted payment page, wide documentation. Extras are priced separately.
- **Mollie:** one public price list with many European methods. Suits shops in the Benelux countries, Germany and France.
- **Adyen:** fixed fee plus the method's cost. For volume.
- **A local provider or bank:** often the lowest fee for one country and the methods locals expect. Check subscriptions and the integration effort.
- **A merchant of record:** see `references/provider-or-merchant-of-record.md`.

At small volume the difference between providers rarely decides anything: work it out once with the tool, then choose on methods, on what the founder can integrate, and on whether the company's country is accepted.

## Working out the cost

```bash
python3 scripts/cookbook_tool.py run payments sales=300 price=29 apct=2 afix=0.3 bpct=0 bfix=0.5
```

Worked examples (all fees invented; read the current ones on the price lists):

- 300 payments a month at €29. Card at 2% + €0.30: €264 a month, 3.0% of the price. Bank debit at a fixed €0.50: €150, 1.7%. The difference is €114 a month, before the cost of reversed debits.
- 400 payments at €5. The same card fee: €160, which is 8% of the price. The fixed part weighs most. Sell bundles or charge less often.
- A small difference between two providers matters less than a missing local method, because more people leave the basket when their usual method is not there.

Then add what the tool leaves out, line by line, with the founder's own estimate of how often each occurs: subscription module, tax calculation, business and non-EEA cards, conversion, disputes, failed debits, payouts.
