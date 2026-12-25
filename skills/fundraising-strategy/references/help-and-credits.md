# Asking for help, advisers with equity, and cloud credits

Load this in workflow step 10, or whenever the founder asks for a mentor, an adviser or "free credits".

## 1. Asking for help

"Will you be my mentor?" asks a stranger for an open-ended commitment, so the easy reply is none. One specific question can be answered on the spot. This is Simon Squibb's advice in the cookbook, and it matches Michael Seibel's advice on writing to investors: say what you do, why it is worth a minute, and what you want.

### Three roles, three requests

| Who | What they give | What to ask for | What they get |
|---|---|---|---|
| Mentor | Experience, an outside view | One question, then another | News of how it turned out |
| Adviser | Regular work on one subject | A defined role for a few months | Pay or a small share, in writing |
| Investor | Money, contacts | An opinion first, then a decision | Shares |

Look for people who passed the founder's current stage recently and remember the details. The cookbook quotes Sam Altman's comparison to a flight instructor who comments on one manoeuvre, and Blake Scholl's habit of calling whoever has done the thing before. Both are one person's view from a Y Combinator event; the test is cheap.

### The request

Steps:

1. Write the problem in one sentence.
2. Ask who has done it: friends, customers, founders nearby.
3. Find something the person said in public about it. That is the reason to write.
4. Ask for an introduction if someone can make one.
5. Write to three people. One reply is a good result.

Build the text with the cookbook tool (`asking-for-help`):

```bash
python3 scripts/cookbook_tool.py run asking-for-help name="Anna" why="In a podcast you talked about selling to clinic chains" context="We help clinics fill cancelled visits and have 4 paying customers" tried="Three chains asked for a pilot, each wants it free" question="Should we agree to a free pilot, and if so, for how long?" me="Ines Costa, website address"
```

(Example values are the tool's own, made up.)

| Easy to answer | Hard to answer |
|---|---|
| "Three chains want a free pilot. Agree, or ask for a deposit?" | "I would love to benefit from your experience." |
| "Is this slide about the market clear?" | "What do you think of my startup?" |
| "Who in the industry should we ask about the certificate?" | "Can we grab a coffee?" |

Checks before sending: one question only; shows what the founder already tried; no confidential detail; cannot be answered by a search engine; not a sales offer in disguise (if it is one, say so and follow the outreach rules in `first-customers`).

### The update afterwards

The rarest and most effective step: write back and say what happened. Four sentences: what they advised, what you did, the result, thanks and an offer to return the favour. Then help others the same way without counting.

### Peers

Some questions are better put to founders at the same stage than to someone senior: "is this normal", "how did you find your accountant", "what did the fund really ask". Founders Dojo (https://japonics.io/startups/founders-dojo) is Japonics' free peer group for that: small Circles of founders without competitors, online. Japonics runs it, so this is not a neutral recommendation; national founder communities and alumni groups of accelerators do the same job.

## 2. An adviser who is to get shares

- Work together for a month or two first. An adviser who wants shares at the first meeting is selling a name, and a name on the website does not sell the product.
- Write down the role, the hours, the period and what happens when it stops.
- Let the shares be earned over time (vesting), with nothing in the first months.
- Put it in the cap table the day it is agreed. A spoken "you will get 2%" comes back at the first investment.
- Size: Paul Graham's "equity equation" gives the test. Giving up a share n is worth it only if the person makes the company worth more than 1/(1 - n) times what it was. For 2% that is about 2% more valuable; ask honestly whether this adviser does that. Graham wrote it for investors and employees; applying it to advisers is our extension.
- The form of the grant (shares, options, a contract for future shares) and its tax differ by country.

Specialist trigger: show a lawyer any contract that gives an adviser shares or options. Bring the cap table, the role description and the agreed percentage. Ask about the form of the document, tax, and taking the rights back when the work ends. This topic in the cookbook is general information and not legal advice.

When advice conflicts, ask each person which example it rests on. The founder decides.

## 3. Cloud credits without an investor

A credit is an amount the provider takes off the bill. It cannot be withdrawn or passed on, and after the expiry date it is gone. The large tiers in the advertisements are for companies backed by a fund or an accelerator.

Amounts, validity and conditions change without notice, so none is given here. Open the programme page, read the tier for companies without an investor and write down five things with the link and the day: amount, validity and when it starts, conditions on the company, what the credits do not cover, and what happens to the bill at the end.

| Programme | What a company without an investor can expect | Conditions of this kind to check | Official page |
|---|---|---|---|
| AWS Activate | A tier for self-funded startups; larger tiers need a partner code from an investor or accelerator | Company age and funding stage, account on a paid plan, website | [AWS credits](https://aws.amazon.com/startups/credits) |
| Google for Startups Cloud | A start tier for young companies with a working first version; larger tiers need equity funding | Company age, plan to seek venture funding, no agencies or consultancies | [Google Cloud for startups](https://cloud.google.com/startup) |
| Microsoft for Startups | A first credit, then more after business verification, each with a short life | New to the cloud account, verification, a card | Search for it on microsoft.com (not opened for this skill) |
| Cloudflare for Startups | Credits by tier, for a limited period and without extension | Company age, technology product, live website, no agencies or resellers; some services excluded | [Cloudflare startups](https://www.cloudflare.com/startups/) |
| MongoDB for Startups | Database credits by stage, valid from activation of the code | Company age, one product of its own, no agencies | [MongoDB startups](https://www.mongodb.com/solutions/startups) |
| NVIDIA Inception | Training, discounts and partner offers, not a cash-like credit | Registered company, a use for its technology | [NVIDIA startups](https://www.nvidia.com/en-us/startups/) |

Which to apply for first: run the decision tool with the founder's answers.

```bash
python3 scripts/cookbook_tool.py run cloud-credits answers=1,1,1,1
```

Rules that matter more than the amount:

- **Validity beats size.** An invented example: a credit of 5,000 valid for six months against a monthly bill of 120 uses 720 and loses the rest; a credit of 1,000 valid for a year covers eight months.
- **Apply just before deploying**, with a live website and email on the same domain, on a company account, not a developer's private one.
- **Ask what the bill will be when credits end.** If it is more than a few per cent of revenue, choose something simpler. Set a budget alert on day one and ask what happens after the limit: an alert usually only sends a message.
- **The first application can close the door to a better one.** If the founder is about to join an accelerator, ask for its partner code first.
- **Agencies and software houses are excluded** by Google, Cloudflare and MongoDB. Apply for a separate product with its own site.
- **Credits are not cash.** Do not put them in the runway. They pay no salaries.
- **Not everything is covered.** Google excludes other companies' products; services outside the programme go straight to the card.

Disclosure, as in the cookbook: Japonics is a software house and builds systems in the cloud, so it earns on such projects. None of the providers paid for the cookbook article or this skill.
