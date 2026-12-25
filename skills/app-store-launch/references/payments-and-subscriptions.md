# Payments, subscriptions, seller, tax, other ways to distribute

Load this for step 6. Pages read on 2026-12-25. This part changes faster than any other: open the store's page for each region you use, on the day you decide. **No commission or fee is given here.** Read it on the page and put it into the calculation with its date.

## 1. What is sold decides the way to pay

| Sold | Apple | Google |
|---|---|---|
| Goods, rides, food, bookings, services used outside the app | **Must not** use store billing (3.1.3(e)) | [Not store billing](https://support.google.com/googleplay/android-developer/answer/9858738) |
| Live one-to-one service between two people (lesson, advice) | Own payment allowed (3.1.3(d)). Groups: store billing | Own payment under [conditions](https://support.google.com/googleplay/android-developer/answer/10281818) |
| Digital content, features, credits, "pro" | Store billing (3.1.1), except for the regional options below | Play billing, except for the regional options below |
| Access bought on the website (multiplatform) | Usable in the app if it is **also** for sale in the app (3.1.3(b)). In the EU other in-app options can fulfil this | People may use what they bought elsewhere |
| Software sold to organisations by contract | Log-in without a purchase is fine (3.1.3(c)). Not for single persons or families | An app without sales may say so, without a link |
| Free companion to a paid web tool of certain kinds | No purchase and no call to buy (3.1.3(f)) | as above |
| Tips, donations, advertising, crypto, gambling | special points: read 3.1, 3.2 and 5.3 | read the policy |

B2B SaaS with invoices: the simplest version is an app with log-in, no prices, no "upgrade" button, no link to a pricing page. Say in the review notes that organisations buy by contract.

## 2. Regions

| Region | Apple | Google |
|---|---|---|
| **EU** | Since 1 October 2026 one set of terms. Choice of store billing, another processor in the app, offers outside the app, or a mix, kept for 12 months for all EU storefronts. Needs an entitlement, the system's notice screen, monthly reports. If store billing is offered too, it is shown at least as prominently. The store page may not advertise the other way ([options](https://developer.apple.com/support/payment-options-on-the-app-store-in-the-eu/), [EU overview](https://developer.apple.com/support/apps-in-the-eu)) | Two programmes for the EEA: [alternative billing](https://support.google.com/googleplay/android-developer/answer/12348241) in the app and [external offers](https://support.google.com/googleplay/android-developer/answer/14372887). Enrol first. They have notice screens, reports and own support duties, and joining external offers excludes Play billing |
| **United States** | Links to own payment are allowed without the entitlement on that storefront (3.1.1(a)) | Own [programme for content links](https://support.google.com/googleplay/android-developer/answer/16470497) |
| **UK** | Default rules. The competition authority consulted on rules against steering limits in 2026. No final decision found on 2026-12-25 ([Apple case](https://www.gov.uk/cma-cases/apples-mobile-platform), [Google case](https://www.gov.uk/cma-cases/googles-mobile-platform)) | same |
| **Elsewhere** | No links or hints to other ways to buy, unless the page for that country says otherwise | Default policy |

Legal background: [Digital Markets Act](https://eur-lex.europa.eu/eli/reg/2022/1925/oj), Art. 5(4) (free communication of offers), 5(5) (use of what was bought elsewhere), 5(7) (no forced payment service), 6(4) (other app stores). On 23 July 2026 the Commission fined Google for its limits on steering and ordered an end to them ([notice](https://digital-markets-act.ec.europa.eu/commission-fines-google-eur890-million-breaches-digital-markets-act-2026-07-23_en)). Expect new terms.

**Advice for a small team.** Start with store billing only, unless the founder shows with own numbers that another way is better after: the store's remaining commission, the payment provider's fee, VAT work in every country, refunds and support, monthly reports, and people lost on the notice screen. The one real change is often elsewhere: ask Apple and Google for their programmes for small businesses.

## 3. Text of a subscription

Before the button, in the language of the user: what they get, the price **per billing period** as the most visible price, the period, that it renews, how to cancel, the length of a trial and what happens on which day, links to terms and privacy policy. Apple 3.1.2(c) and Schedule 2 of its agreement; Google's [subscriptions policy](https://support.google.com/googleplay/android-developer/answer/9900533).

- A yearly plan shown mainly as a monthly price: against Google's policy.
- The screen can be closed, and the close button is visible.
- What was free stays free for people who had it, or say clearly what changes.
- "Restore purchases" on the paywall and in the settings (3.1.1). Bought credits do not expire at Apple.
- "Cancel" leads to the store's subscription page. Deleting an account does not stop a store subscription: say so.
- Law on order buttons, price reductions and pressure: `terms-of-service`, `honest-marketing`.

Example: "Yearly plan. [price] per year, renews every year until you cancel. 7 days free, then [price] on [date]. Cancel any time in your store settings. [Terms] [Privacy]". Check the trial length and the renewal against the settings of the product, and how late a person may cancel against the page of the store.

## 4. Who sells, who refunds

| | Store billing | Own or alternative billing |
|---|---|---|
| Seller towards the customer | Apple's EU terms name its Irish company as merchant of record and seller of the licence. The developer answers for content and warranty. ([Apple's terms](https://www.apple.com/legal/internet-services/itunes/ie/terms.html)). Google: merchant of record as the developer's agent in the countries it lists ([agreement, 3.4](https://play.google/intl/en_us/developer-distribution-agreement.html?hl=en)) | The founder |
| Withdrawal within 14 days | Through the store's own function. In Apple's EU terms it ends for content once delivery began with consent, and for subscriptions counts from the first purchase | Founder's duty: notice, function, refund. `returns-and-refunds` |
| Refund | Apple decides, the founder cannot. Google decides, and the founder can also refund in the console | Founder |
| Fault in the digital service | The founder has to repair it in fact, and may owe it in law | Founder. [Directive (EU) 2019/770](https://eur-lex.europa.eu/eli/dir/2019/770/oj) |

Who counts as "trader" towards the consumer when a store sells is not answered the same way everywhere. Never write "refunds are not our business". Write: "Bought in the store? Ask the store for the money: [link]. If something does not work, write to us." Put the question on the lawyer's list. From the withdrawal function rule in Art. 11a of [Directive 2011/83/EU](https://eur-lex.europa.eu/eli/dir/2011/83/oj) follows work in the app if the founder sells directly.

## 5. VAT

- **Store billing, EU consumers:** Art. 9a of [Implementing Regulation 282/2011](https://eur-lex.europa.eu/eli/reg_impl/2011/282/oj) presumes that the app store is the supplier towards the consumer. The store charges and pays the VAT. Google says so for EU and UK customers ([page](https://support.google.com/googleplay/android-developer/answer/138000)). The founder still has a business sale to the store's company, often in another country: which document, which rate or reverse charge, which period, is a question for the accountant **before the first payout**.
- **Own or alternative billing:** the founder is the supplier and owes the VAT in the customer's country, unless a merchant of record sits in between: `payments-europe`, `startup-taxes-europe`.
- **Turnover** is not simply the payout. Commission is a cost. Bring a sample report to the accountant.

## 6. Other stores and own download

| Way | What it gives | What it costs in work |
|---|---|---|
| App Store or Play only | reach, trust, billing and tax done | rules, review, commission |
| Other marketplace on iPhone in the EU | freedom from part of the rules | notarisation by Apple still checks accuracy, function, safety and privacy. No Apple billing: own payment, refunds, VAT, support. Terms and commission of both |
| Download from own website on iPhone in the EU | direct relation | Apple sets conditions for the developer. A new company often does not meet them: read them |
| Android file from own site or other store | possible worldwide | developer verification, updates and safety are your job, warnings put people off |

For almost every first app: main stores first. Come back with real sales. Do not choose an alternative only to escape a rule that also exists in law (illegal content, gambling, medicine).
