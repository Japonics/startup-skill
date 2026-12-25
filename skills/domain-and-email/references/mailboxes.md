# Mail on the company's domain: service, mailboxes, setup

Written in December 2026. It gives no prices and no plan limits: both change. Open the provider's pricing page before quoting anything.

## Contents

1. Mailbox, alias, forwarding, group
2. Which service
3. The address plan
4. Setup in an hour, in order
5. Before the first customer writes
6. When someone leaves
7. What the mail service means for data protection
8. Mistakes seen often

## 1. Mailbox, alias, forwarding, group

| Thing | What it is | Costs | Use it for |
|---|---|---|---|
| Mailbox | Own password, own storage | One licence | A person |
| Alias | An extra address that lands in an existing mailbox | Nothing with most services; check how many aliases a user may have | contact@ for a team of one, a person's old address after a rename |
| Group or shared mailbox | One address delivered to several people | Usually nothing | contact@, invoices@, accounts@ once two people should see them |
| Forwarding | Mail is received and passed on to another mailbox | Nothing | A few weeks before real mailboxes exist |

Forwarding has a trap: the reply leaves from the private address unless sending is set up separately, and forwarded mail often fails SPF at the final mailbox. Treat it as temporary.

A team of three needs three mailboxes. contact@, invoices@ and jobs@ as three more mailboxes would double the bill for the same convenience. The `email-on-your-domain` tool shows the difference with the founder's numbers.

## 2. Which service

| Kind of service | Price page | Choose it when | Read before buying |
|---|---|---|---|
| Google Workspace | https://workspace.google.com/pricing | The team writes in Docs and meets in Meet | Monthly price against the price for a one-year commitment: commit only when the team is settled. What the lowest tier leaves out |
| Microsoft 365 for business | the business plans page on microsoft.com for your country | Customers send Word and Excel files with heavy formatting | Whether the price shown assumes yearly billing. Whether the plan includes the desktop programs |
| A mail-only service, some with a free plan (Zoho Mail is an example, https://www.zoho.com/mail/zohomail-pricing.html) | the provider's page | The budget is zero or small and mail is all you need | On a free plan: how many people and domains, whether an ordinary mail program can connect (IMAP), whether it is offered in the data region you need |
| Forwarding only (Cloudflare Email Routing is an example) | the provider's page | Receiving only, for a few weeks before launch | Whether the domain's DNS must be hosted there. It forwards; it is not a mailbox |

Compare the same four figures for each: price per person a month without a promotion, billing period, VAT included or not, and what the next tier up adds. Write them in the plan with the page and the day.

How to decide, in order:

1. What does the team already use for documents and calendars. Mail follows that, because the calendar invitations and shared files do.
2. What do the customers send. Offices that live in Word and Excel are easier to serve from Microsoft 365.
3. Where must the data sit. If a customer contract or the founder's own policy asks for storage in the EU, read the provider's data-region setting and its data processing terms before choosing, not after. Do not assume.
4. Budget. Zero budget is a real answer for two founders before the first invoice. Plan the move to a paid plan for the day the third person joins or the first customer contract is signed.

European providers exist as well (for example Proton, Infomaniak, mailbox.org, OVHcloud). If origin matters to the founder's customers, compare them on the same four points and read their prices at the source.

## 3. The address plan

Write it as a table in the plan: address, type, who receives it.

**People.** firstname@ in a small team. firstname.lastname@ if the team will grow past the point where first names repeat. Changing later is easy because the old address stays as an alias.

**Roles.** These should exist from the first day, each delivered to at least two people once there are two:

| Address | For | Why it matters |
|---|---|---|
| contact@ (or hello@, kontakt@) | The website and the footer | The legal notice needs a working email address |
| invoices@ | Suppliers and the accountant | Invoices stop depending on one person's inbox |
| accounts@ | Signing up to every tool the company uses | When the person who opened a tool leaves, the company can still recover it |
| dmarc@ | DMARC reports | Reports are machine files; keep them out of people's inboxes |
| privacy@ | Requests from people about their data | The privacy policy names it; it must be read |
| security@ | People reporting a vulnerability | Optional at the start, cheap to add |
| abuse@ and postmaster@ | Mail systems and other operators | Expected by convention; make them aliases |

Do not create noreply@ for anything a person might answer. A waitlist confirmation or an invoice that cannot be replied to throws away the best signal a young company gets: the reply.

## 4. Setup in an hour, in order

1. **Open the account for the company.** Company name, VAT number and invoice address from the start. Invoices from earlier months are hard to correct later.
2. **Confirm the domain.** The service gives a TXT record; paste it where DNS is hosted. This proves control and changes nothing else.
3. **Create the users and aliases** from the address plan before changing where mail goes.
4. **Change the MX records.** They tell the world where to deliver. Delete the old ones: two sets at once lose messages, because senders pick either. Lower the TTL of the old records a day earlier if the registrar allows it, so the change spreads quickly.
5. **Add a second administrator.** If the only administrator loses their phone, the company loses access to everything behind the mail.
6. **Require two-step verification** for every user. Prefer an authenticator app or a security key over SMS.
7. **Set up SPF, DKIM and DMARC** as in `spf-dkim-dmarc.md`. Without them some mail goes to spam from the first day.
8. **Accept the data processing terms** in the admin panel and note in the plan where they are (see section 7).
9. **Send tests** to Gmail, to Outlook.com and to a mailbox popular in the customers' country (GMX or Web.de in Germany, Orange or Free in France, WP or Onet in Poland, Seznam in Czechia). Reply from each. Check the spam folder, and in Gmail open "Show original".

## 5. Before the first customer writes

- A signature with the company's legal details. In several countries business emails are business correspondence and must carry the same details as letters: in the Netherlands the trade name and KVK number belong in emails (business.gov.nl). Other countries have their own rules for business letters, so check the home country. The `landing-page` skill has the list of company details per country; reuse it for the signature.
- The contact address on the website goes to a mailbox someone reads daily.
- A shared label or folder for customer mail, so that a holiday does not hide a conversation.
- The mail app on phones uses the provider's sign-in, not a saved password.

## 6. When someone leaves

In this order, because deleting first loses mail and files:

1. Change the password and end active sessions.
2. Move their files and shared documents to another owner.
3. Turn their address into an alias or forward it to a colleague, and set an automatic reply naming the new contact.
4. Reassign the tools that were registered with their address to accounts@.
5. Delete the user last, after a period the company has decided (and written into its privacy notice for staff).

Reading a former employee's mailbox is a data protection matter and differs by country. Decide the rule before it is needed and ask a lawyer if the mailbox was used privately as well.

## 7. What the mail service means for data protection

The mail provider handles personal data on the company's behalf: names, addresses and whatever customers write. That makes it a processor under GDPR Art. 28, and the company needs a data processing agreement with it. The large providers include one in their terms or offer it in the admin panel. What to do:

- Accept or download the agreement and record the date and where it is stored.
- Note where the data is stored and whether data leaves the EEA, and on what basis (the provider's documentation names it).
- List the provider in the privacy policy's section on recipients.
- Do not paste customer data into free mail accounts or personal mailboxes "just for now".

The `privacy-policy` and `data-processing-agreement` skills cover the rest.

## 8. Mistakes seen often

- **Six mailboxes for three people.** Roles are aliases or groups.
- **One administrator.** The most common way a small company locks itself out.
- **Old MX records left in place.** Some mail arrives at the old service and nobody reads it.
- **The newsletter sent from the main mailbox.** Ordinary mailboxes have sending limits and no unsubscribe handling. Use a mailing tool and a subdomain, see `bulk-sender-rules.md`.
- **Budgeting with the opening promotion.** New accounts are sometimes cheaper for the first months. Use the full price.
- **A private Gmail address on the website.** It tells the visitor the company may not exist next year, and it cannot be handed over.
