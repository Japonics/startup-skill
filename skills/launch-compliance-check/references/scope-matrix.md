# Which areas apply to which launch, and what blocks it

Load this for steps 1 and 6. The same table is built into the scanner: `python3 scripts/launch_scan.py --matrix`.

## Situations

Pick one base. Add the layers that apply and take the stricter level of the two.

| Key | Situation | Typical sign |
|---|---|---|
| landing | Page without data collection | text, pictures, an email link, no form, no statistics |
| waitlist | Waitlist or contact form | one form, nothing sold |
| b2b | B2B SaaS or API | accounts, contracts with companies only |
| b2c | B2C subscription | private persons pay for a digital service |
| shop | Online shop | goods or one-off digital products for private persons |
| marketplace | Marketplace or platform | other people sell or publish through you |
| ai | AI product (layer) | users talk to a model or receive what it generates or decides |
| app | Mobile app (layer) | distributed through an app store |

**Companies only, or also consumers?** "For companies" in the header does not make it so. If a private person can sign up and pay without anyone noticing, treat the launch as b2c, or add a real check: company name and tax number required at sign-up, prices and terms addressed to companies. In some countries a one-person business is protected like a consumer for part of its contracts (in Poland and France, for example), so ask the lawyer.

## The matrix

B blocks the launch if it fails. T blocks it only if the trigger is met. 30 means fix within 30 days. - does not apply.

| Id | Area | landing | waitlist | b2b | b2c | shop | marketplace | ai | app |
|---|---|---|---|---|---|---|---|---|---|
| L01 | Company identity and contact data | B | B | B | B | B | B | B | B |
| L02 | Privacy policy | T | B | B | B | B | B | B | B |
| L03 | Cookies, storage and banner | T | T | T | T | T | T | T | T |
| L04 | Required consents | - | B | B | B | B | B | B | B |
| L05 | Forms | - | B | B | B | B | B | B | B |
| L06 | Terms | - | - | B | B | B | B | B | B |
| L07 | Withdrawal, returns, refunds, complaints | - | - | T | B | B | B | T | T |
| L08 | Checkout and prices | T | T | B | B | B | B | T | T |
| L09 | Analytics | T | T | T | T | T | T | T | T |
| L10 | Only needed data, and where it goes | - | 30 | B | B | B | B | B | B |
| L11 | Plug-ins and embeds of other services | T | T | T | T | T | T | T | T |
| L12 | Reviews and testimonials | T | T | T | T | T | T | T | T |
| L13 | Promises | B | B | B | B | B | B | B | B |
| L14 | Numbers | T | T | T | T | T | T | T | T |
| L15 | Accessibility | 30 | 30 | 30 | T | T | T | 30 | T |
| L16 | AI disclosure | T | T | T | T | T | T | B | T |
| L17 | Email authentication | 30 | B | B | B | B | B | B | B |
| L18 | Rights to images, fonts, text and code | B | B | B | B | B | B | B | B |
| L19 | Children | T | T | T | T | T | T | T | T |
| L20 | Regulated activity | T | T | B | B | B | B | B | B |
| L21 | Security contact and basics | 30 | 30 | B | B | B | B | B | B |
| L22 | Local rules | B | B | B | B | B | B | B | B |

## Triggers

| Id | The trigger is met when |
|---|---|
| L02 | anything about a visitor is processed: server logs kept, an embed, statistics, an email address someone writes to. In practice nearly always. A page with an email link needs a short notice, not a ten-page policy |
| L03 | anything beyond what the page technically needs is stored on, or read from, the device |
| L07 | private persons can buy, or your contract promises refunds |
| L08 | a price is shown or money is taken |
| L09 | any statistics run, in the browser or on the server |
| L11 | the page loads anything from another company's host, fonts and videos included |
| L12 | a review, rating, quote, client logo or case study is shown |
| L14 | a number about users, savings, results or the market is shown |
| L15 | you provide an e-commerce service to consumers and you are not a microenterprise (fewer than 10 people and turnover or balance sheet of at most EUR 2 million, Directive (EU) 2019/882, Art. 3 and 4(5)). A product, unlike a service, has no such exemption. If the trigger is not met, treat the area as 30: people who cannot use the page cannot buy either |
| L16 | people talk to a machine, or see generated pictures, sound, video or text that could pass for real |
| L19 | the product is aimed at under-18s, or you know they use it |
| L20 | see the gate questions in `regulated-product-check` |

## What blocks a launch, and why

These stop the launch in every situation where the area applies:

1. **Nobody can tell who is behind the site**, or the company data is untrue. Without it no notice, contract or complaint works.
2. **Personal data is collected without a notice**, or the notice describes another product (a copied policy, placeholders left in).
3. **Tracking runs before the choice**, or a consent is pre-ticked, bundled with the terms, or needed for something it has nothing to do with.
4. **People can buy or sign up without terms they could read and save first.**
5. **A consumer can pay without seeing the total price, the main terms and an order button that says ordering means paying**, or has no way to withdraw where the law gives one.
6. **Invented reviews, invented numbers, or a promise the product does not keep.** These are not "marketing to polish later": each visitor from day one is misled.
7. **Other people's pictures, fonts or code without a licence.** The claim comes with the first visit of the owner, and old copies prove it.
8. **A regulated activity without an answer**, children's data without the rules for children, special categories of data without a basis.
9. **A mandatory item of local law in the first market**, such as the Impressum in Germany.
10. **`launch-readiness` says no-go** for a product with accounts, payments or customer data.

These can usually wait 30 days with an owner and a date: a nicer layout of the policy, an accessibility statement where the duty does not apply, a security.txt file, a form field that is useful but not needed (remove it today instead), the terms in a second language for a market you have not opened, proof files for claims you have already taken down.

## The smaller launch

When the answer is no-go, offer the version that can go up now:

| Take out | What falls away |
|---|---|
| the form, leaving an email address | L04, L05, most of L10 |
| statistics, video embeds, chat widget, remote fonts | L03, L09, L11 |
| the checkout, leaving "write to us" | L06 to L08 |
| reviews and numbers without proof | L12, L14 |
| a country | its rows in L22 |
| the AI feature | L16, and part of L20 |

Say what is lost by each cut, so that the founder decides and not the list.
