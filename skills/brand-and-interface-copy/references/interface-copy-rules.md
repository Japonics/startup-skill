# Interface copy rules

Load this in workflow steps 6 to 9. All product examples are made up.

## Why it matters: two stories from the first Macintosh

Susan Kare tells Y Combinator about two mistakes. The confirmation button was first labelled "Do It". People read it as "Dolt" and felt insulted, so it became "OK". The screen for a serious crash carried a playful drawing of a bomb, on the assumption that hardly anyone would see it. A user called, afraid her computer would explode.

Two rules follow. The author knows the intention and the user sees only the text, so read every label as a stranger. And error screens are seen by real people in a bad moment, when nobody enjoys a joke. This is one designer's account, not a study. Nielsen Norman Group's guidelines reach the same point from usability research: no humour in errors, no blame.

## The voice sheet (step 6)

Six lines, in `brand-basics.md`:

```text
We talk to: [who, in their own job title]
We address them as: de [du / Sie], fr [tu / vous], pl [Ty / Pan, Pani / impersonal], nl [je / u], en you
We always: [say what happens next] [use the customer's word for the thing] [give numbers]
We never: [joke in errors] [blame] [use our internal names]
Glossary: the thing the customer pays for is called ... ; the person using the app is ... ; (ten terms)
Fixed labels: save = "..." ; delete = "..." ; cancel = "..."
```

One thing, one name. "Customer", "contact" and "patient" for the same record is the most common source of confusion. Fix the ten terms and use them in the app, the emails and the help pages.

## Buttons

Rules:

1. Name the action and its object: verb plus noun. The result is visible before the click.
2. The label on the button matches the title of what it opens or does.
3. On anything that deletes, sends, publishes or charges, never a bare "OK" or "Yes".
4. The safe choice is the default in a destructive dialog. Nielsen's advice: highlight the most common choice unless it is dangerous, and then make people choose it deliberately.
5. Follow the platform's order of confirm and cancel. On the web, pick one order and keep it.
6. One primary button per screen.

| Before | After | Rule |
|---|---|---|
| OK (when deleting) | Delete invoice | action and object |
| Submit (contact form) | Send message | say what goes out |
| Yes / No ("Cancel subscription?") | Cancel subscription / Keep subscription | each button says its result |
| Continue (last step of checkout, consumer) | Order and pay | the law decides this one, see below |
| Click here | See prices | names the destination |
| Get started | Create free account | says what happens |

## Errors

A message in four parts (the cookbook's builder, tool id `interface-copy`):

1. **What failed**, in terms of what the person was doing. A module's name means nothing to them.
2. **Why**, if it helps. The error code in small print for support.
3. **What happened to their data and money.** This is what people fear most.
4. **What now.** One action, and a button that does it.

Nielsen Norman Group's guidelines (2023), in our words. Visibility: put the message next to the field it concerns; use more than colour; match the weight of the message to the seriousness; do not validate before the person has finished typing. Communication: plain words; say precisely what is wrong; offer a fix; no blame and no jokes. Efficiency: catch likely mistakes before sending; keep what was typed; offer the likely corrections; explain briefly how the thing works if that prevents the next error.

WCAG 2.2 makes part of this a requirement: errors identified in text (3.3.1) and a suggestion for fixing them where one is known (3.3.3).

| Before | After | Rule |
|---|---|---|
| Invalid data | A German IBAN has 22 characters, this one has 21 | say what to fix |
| Error 500 | This is our mistake. Your changes are saved. Try again in a minute. (Small: code 500) | what happened to the data, what now |
| Oops, something went wrong | We could not send the invoice. The bank did not answer in time. Nothing left your account. | name the action, no joke |
| Fill in all fields correctly | Add a phone number so the courier can reach you | which field, why |
| Password invalid | The password needs at least 12 characters. Yours has 8. | precise, no blame |
| Payment failed | The card was declined. Try another card or pay by bank transfer. | offer the way out |
| An illegal value was entered | Use numbers only, for example 1200 | plain words, an example |

**Privacy exception.** "We do not know this address. Check for a typo or create an account" is helpful and tells anyone who has an account. On services where that is sensitive (health, dating, finance) write: "If an account exists for this address, we have sent a link." Decide per product and write the decision in the deck.

## Confirmations of destructive actions

Say what will be lost, in numbers, and whether it can be undone.

| Before | After |
|---|---|
| Are you sure? | Delete the project and its 12 files? This cannot be undone. |
| Delete account? Yes / No | Delete your account and all 48 invoices? You can export them first. Buttons: Export invoices / Delete account / Keep account |

Where undo is possible, prefer doing the action and offering "Undo" over asking first.

## Success and status

Short, impersonal, specific: "Invoice sent to anna@example.com", "Changes saved". The impersonal form also avoids gendered endings in languages that have them. Mark status messages so screen readers announce them (`accessibility-check`).

## Empty states

A new person sees the app empty. Nielsen Norman Group gives the empty state three jobs: say what the status is (nothing here yet, not broken, not loading), teach what the area is for, and give a direct way to fill it.

| Before | After |
|---|---|
| No results | There are no customers yet. Add the first one. [Add customer] |
| No data | This week's appointments will appear here. [Add appointment] |
| Nothing found | No invoices match "Kowalski". Check the spelling or clear the filters. [Clear filters] |

An empty search result and an empty new account are different states. Write both.

## Waiting

When something takes more than a few seconds, say what is happening and how long: "Importing 340 customers, about a minute. You can keep working." If it can fail halfway, say what is already safe.

## Onboarding

- Ask only what is needed to reach the first useful result. Each extra field loses people.
- One instruction per screen, placed where the action is.
- Say why you ask for anything personal: "Phone number, so the courier can reach you".
- The first screen after sign-up is an empty state: use the pattern above.
- Do not explain the interface before the person has a reason to care. Show the next step.
- Permission prompts (notifications, location, contacts): explain the benefit in your own words before the system dialog appears, and accept a no.

## Emails the product sends

- **Subject** says what happened and to what: "Invoice 2027/014 is paid", not "Notification".
- **Sender** is a name people recognise and an address that accepts replies, or says clearly where to reply.
- **First line** repeats the fact. Then one action, as a link with words that describe it.
- **No surprise.** Use the same terms as the app.
- **Plain text version** that reads well. Many people see only that.
- Password resets and sign-in links: say who asked, how long the link works, and what to do if it was not you.
- Marketing content does not belong in transactional email. Mixing them raises consent questions: `privacy-policy`.

## Declines and persuasion

A decline button that shames ("No thanks, I prefer losing money") damages trust. Offer a neutral "No thanks". The same goes for hiding the cancel route, pre-ticked boxes and countdowns that reset. Law restricts such designs: Directive 2005/29/EC (Art. 5 to 9) towards consumers, Regulation (EU) 2022/2065 (Art. 25) for online platforms, Directive 2011/83/EU (Art. 22) for pre-ticked extra payments. Leave the patterns out; `honest-marketing` has the checklist.

## The button whose text the law decides

When a consumer places an order that has to be paid for through a website or app, Directive 2011/83/EU Art. 8(2) requires that the consumer explicitly acknowledges the duty to pay. If the order is placed with a button, the button must be labelled in an easily legible way only with the words "order with obligation to pay" or an equally unambiguous wording. If the trader does not comply, the consumer is not bound by the contract or order. The same paragraph requires the main characteristics, total price and duration to be shown directly before the order is placed. Art. 8(3) asks for delivery restrictions and accepted means of payment to be stated at the latest at the start of the ordering process.

National wording. Open the article of each country sold to before the button text is final, and note page and day in the copy deck. Not reviewed by a lawyer.

| Country | Article | Wording |
|---|---|---|
| pl | [Consumer rights act](https://api.sejm.gov.pl/eli/acts/DU/2026/1244/text.pdf), Art. 17(3) | The act gives "zamówienie z obowiązkiem zapłaty" as the model. "Kupuję i płacę" is shorter and says the same |
| de | [BGB § 312j(3)](https://www.gesetze-im-internet.de/bgb/__312j.html); without it no contract, § 312j(4) | The act gives "zahlungspflichtig bestellen" as the model |
| fr | Code de la consommation, Art. L. 221-14, on [Légifrance](https://www.legifrance.gouv.fr/); explained by [Service-Public](https://entreprendre.service-public.gouv.fr/vosdroits/F23455) | "Commande avec obligation de paiement" or a similar phrase that leaves no doubt |
| nl | [BW Art. 6:230v(3)](https://wetten.overheid.nl/jci1.3:c:BWBR0005289&boek=6&artikel=230v) | The authority ACM's checklist: "Bestellen" alone is not enough, "Bestel en betaal" is |
| ee | [Law of Obligations Act](https://www.riigiteataja.ee/public-api/api/v1/en/akt/525112025001/blob-html) § 62²(3) | The act requires the words for "order with obligation to pay" or an equally clear phrase. Settle the Estonian wording with someone who knows local consumer law |
| uk | [Consumer Contracts Regulations 2013](https://www.legislation.gov.uk/uksi/2013/3134/regulation/14), reg. 14 | The regulations give "order with obligation to pay" as the model |
| other | the national act for Directive 2011/83/EU | In the EU the rule comes from Art. 8(2). Find the words in the national act that implements the Directive |

"Next", "Confirm", "Continue" and "Complete order" do not say that money is owed. If the founder wants wording of their own, a lawyer should see it together with the whole order screen.

Directive (EU) 2023/2673 requires an easily accessible function for withdrawing from contracts concluded online (Art. 11a of Directive 2011/83/EU, through national law). The labels per country and the page are in `returns-and-refunds`.

This rule concerns consumers. A button in a business-only product is not covered by it, and clear wording still helps.

## Read-through checklist per screen

- What is this screen for, in one glance?
- Does each button say what it does?
- If something fails here, does the person learn what to do?
- Is anything said twice, or said with two names?
- Is there a joke, an exclamation mark or blame in a bad moment?
- Would this still fit if it were a third longer?
- Would a translator understand it from the string alone?
