# The first partner or sponsor

Load this for Track A. The cookbook article behind it has not yet been reviewed by a tax adviser; the tax notes below say what to ask, not what the answer is.

## 1. A reason for caution

Paul Graham writes in "Do Things that Don't Scale" that partnerships usually do not work for a young company: they cost more effort than they return. That is one investor's view from US startups, but the mechanism holds in Europe: a larger company's change of plans costs it nothing and costs the startup a quarter. So the unit of work here is a small trial with an end date, and the partner is never the only source of customers.

## 2. Partner or sponsor

| | Partner | Sponsor |
|---|---|---|
| What they do | Work with you on customers you share | Pay to have their brand next to your event, content or community |
| What they want | Something useful for their customers, a reason to call them | Access to an audience and a good association |
| What they ask for first | What you will do, and how little work it is for them | Who and how many they will reach |
| Money | Often none; each side brings something | An invoice |
| When it fits | From the first customers | When you have an audience you can count |

## 3. Mapping who shares the customers

1. Write the customer's path as a line of purchases. Made-up example for a clinic booking app: premises, equipment, accountant, website, booking calendar (you), reminders, card terminal, patient software.
2. Under each purchase, write who sells it in this country or region. Each of them knows your customers and does not sell what you sell.
3. Add the places customers gather: the trade association, the training provider, the regional chamber, the newsletter they read.
4. Strike: competitors; companies that sell a rival's product as a reseller; corporations whose first approval takes longer than your money lasts.
5. Choose three of similar size or slightly larger. For each, name the route to a person: a customer you share who will introduce you, an event they attend, someone you already know there.

Signs of a good first partner: they talk to your customers every week; your product removes a complaint they hear; one person there would own the trial.

## 4. The first conversation

Simon Squibb tells of losing a client by offering a jewellery brand advertising on beer mats: the offer suited someone else. Begin with questions.

- Where do your new customers come from today?
- What do your customers ask for that you do not do yourselves?
- Have you worked with a smaller company before? What went well and what got in the way?
- What would have to happen within three months for this to make sense to you?
- Who on your side would own this?

Listen for the answer to the last one. A partnership that is on nobody's task list dies after the first email.

**How you may make contact.** A partnership proposal promotes your company. Sent by email without consent, it counts as unsolicited advertising in some countries even when the recipient is a company: German law requires prior express consent for email advertising to any addressee (UWG section 7(2) no. 2). France allows a message to a professional about matters related to their job, with a way to object (CNIL). The six-country table is in `first-customers`. The safe routes everywhere: an introduction by someone you both know, a conversation at an event, a reply to their own public call for partners.

## 5. What you can offer when you have little

| Valuable to a partner | Sounds good, gives little |
|---|---|
| Knowledge their customers want, as a workshop or a guide | "Exposure" on a profile with 200 followers |
| A discount or a longer trial only for their customers | A logo on a page among ten others |
| Honest data after the trial, weak results included | Shares in return for a favour |
| Work their team has no time for | Exclusivity with no end date and no condition |

## 6. The trial in seven lines

Use the tool to produce the note:

```bash
python3 scripts/cookbook_tool.py run first-partner partner="..." shared="..." gain="..." give="..." need="..." measure="..." ends="..."
```

Field rules:

- `shared`: the customers both companies serve, as narrowly as you can say it (kind of company, size, region).
- `gain`: what the partner gets, in their terms. Not "access to our platform".
- `give`: what you do, with dates.
- `need`: what you ask for, including money if any, net of VAT.
- `measure`: one number both sides would read the same way ("at least 12 clinic owners attend").
- `ends`: a date. On that day either side can stop without giving a reason.

The note closes with four points to settle before starting: the contact person on each side, who holds the data of people who sign up and what they consent to, how each side may use the other's logo, and who invoices whom for what.

## 7. Pricing a sponsor

There is no price list for small events and mailing lists. Work out two numbers.

- **Floor:** what it costs you to deliver, your time included at a stated hourly rate.
- **Ceiling:** what the sponsor spends today to reach the same number of suitable people. Ask them directly what a conversation with such a customer costs them at a trade fair or through ads.

Worked example (made up). A workshop for 20 clinic owners in Munich costs the organiser €250 and 12 hours, about €610 at €30 an hour. An equipment supplier says a conversation with such an owner costs it about €50 at trade fairs, so 20 people are worth up to €1,000 to it. The two sides agree on €700 plus VAT and five minutes to present the equipment.

State the true size of the audience: people who came last time, subscribers who opened the last issue, not the size of the list. A sponsor who got 20 people instead of a promised 100 does not come back, and a figure you cannot support is a misleading statement to a business partner.

When you recommend the sponsor to your audience, say that it is advertising. Paid promotion in editorial-looking content without making that clear is always unfair towards consumers in the EU (Directive 2005/29/EC Annex I point 11), and the Commission's guidance treats payment in products or services the same as money. See `marketing-channel` for labelling by country.

## 8. What to put in writing

One page is enough for a trial. Copy `assets/partnership-terms-outline.md`. Clause by clause:

| Clause | What it should say | Default if the other side has no view | Lawyer needed when |
|---|---|---|---|
| Parties and contacts | Full company names, registration numbers, one named person on each side | | |
| Scope | Who does what, by when; what is not included | | A joint product or shared development appears |
| Money or services | Net amount, VAT treatment, payment date, who invoices | No money changes hands; each side bears its own costs | Commission on sales, revenue share, minimum volumes |
| People's data | Who is the controller of the list of participants or leads; what people are told and consent to; whether the other side receives any data | The side that collects the sign-ups is the controller; the list is not handed over; the partner may be introduced to people who ask for it | Both sides decide purposes together (joint controllers, GDPR Art. 26) or one processes for the other (Art. 28): see `data-processing-agreement` |
| Marks and content | Where each logo may appear, for how long; who approves copy before publication | Use only in materials for this trial, removed within 30 days after the end | A licence beyond the trial |
| Exclusivity | None | None. If they insist: one industry, one region, a few months, and a sales threshold below which it lapses | Always |
| Confidentiality | What each side must keep to itself and for how long | Prices, customer names and unpublished plans, for two years | Source code or trade secrets are shared |
| The end | End date; how either side stops early; what happens to materials, leads and logos | Either side may stop with 14 days' notice; no automatic renewal | Penalties or notice over three months |
| Law and disputes | Which country's law and courts | The law of the country where the trial takes place | The parties are in different countries |

**Commission or resale: use `assets/partner-agreement.html` and a lawyer.** Three things decide its shape.

1. **Is the partner a commercial agent?** A self-employed person with continuing authority to negotiate sales for you, or to conclude them in your name, is one (Directive 86/653/EEC, Art. 1(2)). Then notice of one to three months applies (Art. 15), and at the end the agent can claim an indemnity of up to one year's average pay, or compensation (Art. 17). You cannot contract out of this to the agent's harm before the end (Art. 19). Introductions alone do not make an agent; sending offers and agreeing discounts do.
2. **Does it apply to software?** The directive covers the sale of goods. In C-410/19 the Court held that software supplied for a fee with a perpetual licence can be a sale of goods. It did not decide on a subscription. National law can go further: ask the lawyer in the partner's country. National rules on the claim at the end: Poland, Civil Code Art. 764[3] and 764[5]; Germany, HGB § 89b; United Kingdom, SI 1993/3053, reg. 17.
3. **A reseller sets its own prices.** A fixed or minimum resale price is a hardcore restriction ([Regulation (EU) 2022/720](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R0720), Art. 4(a)). Recommended and maximum prices are allowed, unless pressure or incentives make them work like a fixed one.

If there is no written agreement, at least send an email summarising the seven lines and ask for a reply confirming it.

## 9. Tax: what to ask the accountant before signing

This section has not been reviewed by a tax adviser. Treat each line as a question to bring, with the draft terms and both companies' VAT status.

- **Sponsorship is payment for a service** (advertising). The European Commission describes a supply of services for consideration as a taxable transaction for VAT (VAT Directive Arts. 2(1) and 24). Ask: do I invoice, at which rate, and when is it due?
- **A swap** (your product for their promotion) usually has a value on both sides. The Commission page we opened does not address barter directly. Ask: do both sides invoice, and at what value?
- **A partner in another EU country.** For services between VAT-registered businesses the customer usually accounts for VAT under the reverse charge (Your Europe). Ask: does that apply to this service, and what must the invoice say? Check the partner's VAT number in VIES.
- **A partner in the United Kingdom or outside the EU.** Different rules. Ask before quoting a price.
- **A donation** is a separate matter. Ask whether it may come with a thank-you or a logo in your country without becoming advertising.
- **Small-business VAT exemption.** If you are below your country's registration threshold, ask what a sponsorship invoice does to that status.

## 10. Common mistakes

- **Exclusivity at the start.** It ties the startup to one company's plans. Refuse, or narrow it by industry, region, months and a sales threshold.
- **A partner as the only source of customers.** Their change of plans becomes your crisis.
- **Nobody owns it on the other side.** Get a name before the trial begins.
- **No end date.** A trial that never ends cannot be judged.
- **Handing over the participant list.** People signed up with you. Without their knowledge and a lawful basis, passing their details on is a data protection problem and a breach of trust.
- **Inflated audience numbers.** They surface on the day.
- **Hidden payment.** A recommendation you were paid for, in money or kind, is advertising and must look like it.
- **Starting with a corporation.** The first approval can outlast your runway. Start with a company your size.
