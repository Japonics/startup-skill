# Company brand and founder brand

Knowledge checked on 2026-12-24. Load this in workflow step 10.

## 1. Two brands, two jobs

- **The founder's brand** answers "who is behind this, and do they know their field". It works from the first day, because a person has a history and a name.
- **The company brand** answers "what can I expect every time". It forms slowly, from repeated customer experience. A logo is only its mark.

At the start, speak as a person: people trust a person sooner than a new name. But keep everything of value in the company's hands, so that one person leaving, or getting tired, does not stop sales.

Simon Squibb's advice, as one founder's view: start a brand with values and refusals (whom and what the company turns down), and know that a public face helps to sell and makes the company depend on one person. Peter Steinberger's view: getting attention was harder than building the product, so start earlier than feels natural. He had years of experience and a large audience first; do not measure a new founder against his results.

## 2. The scorecard

```bash
python3 scripts/cookbook_tool.py run company-and-founder-brand answers=y,p,n,y,n,p,y,n
```

Eight statements, answered for today, not for plans. For each "n" or "p" write an owner and a date in `brand-split.md`. Fix in this order, because the first ones are the hardest to repair after someone has left:

1. Domain, website and email registered to the company (see `domain-and-email`).
2. The mailing list and its consents held by the company.
3. A company profile where customers are, with two people who can log in.
4. A written rule on who posts for the company and on which topics.
5. Posts about the founder's own product clearly labelled.
6. Someone besides the founder who can explain the product to a customer.
7. Three sentences on what the company believes and refuses.
8. A customer who recommends the company by its name.

## 3. Who publishes what

| Content | Founder's profile | Company profile and site |
|---|---|---|
| What you are learning, what failed | Yes | Rarely |
| Product changes, outages, prices | In brief, with a link | Yes, the full version |
| Customer stories | A comment | Yes, with the customer's written consent |
| Political views and beliefs | The founder's decision, with the team and customers in mind | No |
| Job openings | Yes | Yes |
| Technical support | Send people to the company | Yes |
| Anything a customer may rely on (terms, guarantees, dates) | Link only | Yes, and only here |

Put longer pieces on the company site first, then a summary and a link on the profile. A post is gone in two days; a page on the company's own domain keeps working and can be found by search.

## 4. What must belong to the company

| Asset | Why | How to check |
|---|---|---|
| Domain and DNS | Whoever holds it holds the website and the email | The registrant is the company, the login is a company account with two administrators |
| Mailing list and consents | A consent given to one sender does not pass to another by itself. Contacts gathered on a private profile or private inbox stay with the person | Every sign-up goes through the company's form, which names the company as the sender and records what was agreed to and when |
| Reviews and testimonials | They are evidence; a screenshot from a private chat is not | Written consent says where the review will appear and under which name |
| Photos, video, texts | Without an agreement, the author holds the copyright | A written licence or transfer from whoever made them, including co-founders and freelancers (`ip-and-open-source`) |
| Social accounts of the company | Tied to a private phone number, access leaves with the phone | A company email and a shared authenticator, two people with access |
| The CRM | "How we met" and the conversation history are the company's memory | Conversations are logged in the CRM, not only in a private inbox |

Worked example (made up). Two co-founders in Rotterdam run an app for clinics. One writes on LinkedIn and most enquiries come from his profile. After a year he leaves. With him go the profile, a private inbox full of customer conversations and 600 followers. Had every post linked to the company's form, the contacts gathered with consent would have stayed.

## 5. When the founder does not want to be visible

Showing a face is not compulsory. One of these is enough; pick one and keep it for a quarter. Regularity matters more than format.

1. **Work notes.** Once a week, three sentences on what customer conversations taught you, without names.
2. **Answers.** No posts of your own; answer questions where customers already ask them.
3. **Showing the work.** A sketch, a screenshot, a before and after.
4. **Other people's stories.** Talk to customers and publish their experience, with consent.

If the profile is to be the main source of customers, treat it as the 90-day channel and run the bet on it.

## 6. Posting about your own company is advertising

In the EU, commercial intent must be identified where it is not already obvious from the context (Directive 2005/29/EC Art. 7(2)). The European Commission's Influencer Legal Hub treats people who regularly promote products as traders and has pointed to poor labelling of people's own brands. In practice:

- When recommending the company's product to consumers from a private profile, say plainly that it is your company, in the language of the audience, where it is seen at once.
- The same applies to employees, friends and advisers who get anything in return for a post: money, products, a discount, shares.
- Country detail (which word to use) is in `eu-marketing-rules.md`. The United Kingdom is checked separately: its advertising regulator states that owners, employees, shareholders and directors posting about their brand are advertising.

## 7. A posting rule for two or more founders

Write five lines into `brand-split.md` and into the how-we-work page (`company-operating-system`):

1. Who posts for the company, and on which topics.
2. Which topics need a second pair of eyes before publishing (prices, security, legal claims, competitors, customers by name).
3. That every post about the product links to a company page or form.
4. What happens to accounts, content and contacts when a founder leaves (also put it in the founders' agreement: `founders-agreement`).
5. Days without posting.

## 8. Common mistakes

- **Pretending to be bigger.** "Our team of experts" when there are two of you comes out at the first meeting. A small company where the founder answers the phone is an advantage.
- **Posts written entirely by AI.** Readers spot smooth sentences with no detail from life. A draft can help; the specifics must be the founder's.
- **Customers' names and photos without consent.** Ask in writing and say where they will appear.
- **A face around the clock.** A brand that can only be kept up by exhausting one person will not last. If this is already the case, see `founder-wellbeing`.
- **A company account on a private phone number.** Access is lost with the number.
