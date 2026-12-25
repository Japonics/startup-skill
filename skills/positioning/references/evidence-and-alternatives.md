# Evidence and alternatives

Load this for steps 1 and 2. It tells you what counts as evidence, where to find it, and how to get from raw notes to a short list of real alternatives.

## Contents

1. What counts as evidence
2. Where the evidence is
3. Questions that surface the alternative
4. Reading the answers
5. When the alternative is "nothing"
6. Phantom competitors
7. Evidence table format
8. A worked example (made up)

## 1. What counts as evidence

Rank what you have. Use the highest rank available for each field of the sheet and say which rank it is.

| Rank | Kind | Example | Weight |
|---|---|---|---|
| 1 | Behaviour with money or effort | paid, renewed, cancelled, switched, built their own spreadsheet, hired someone for it | strongest |
| 2 | Behaviour without money | used it three weeks running, forwarded it to a colleague, asked for a date | strong |
| 3 | A specific account of the past | "last month two patients did not show and we lost the afternoon" | good |
| 4 | An opinion or a prediction | "I would use that", "this is interesting" | weak; never the only support for a field |
| 5 | The founder's belief | "clinics hate their software" | an assumption; mark it |

Friends, family and investors are rank 4 at best whatever they say. Count them separately.

## 2. Where the evidence is

Ask the founder for these before asking them to remember:

- interview notes and recordings (`startup/interviews/`);
- emails and chat threads with prospects and customers: the first message they sent, their questions before buying, their reason for leaving;
- the "problem in the customer's words" and "not now" columns of the pipeline (`startup/sales/pipeline.csv`);
- support messages and feature requests;
- the search terms that brought visitors, if `web-analytics` is set up;
- reviews of the alternatives on public sites, read for the complaints and the praise. Public reviews are evidence about the alternative, not about the founder's product.

Strip names, email addresses and anything that identifies a person before copying a quote into a file. Keep the role and the type of company.

## 3. Questions that surface the alternative

If the founder has conversations coming up, give them these. They follow the approach Gustaf Alströmer teaches at Y Combinator (ask about how the job is done today and what is hard about it, and keep the idea out of the conversation until the end) and the cookbook's customer-conversation article.

- How do you handle this today? Walk me through the last time.
- What did you use before that? Why did you change?
- What have you tried that did not work?
- If this stopped working tomorrow, what would you do the next morning?
- Who else did you look at? What did you think of them?
- What does the current way cost you in a month: hours, money, mistakes?
- What would have to be true for you to change how you do this?

For existing customers add:

- What were you using the week before you started with us?
- What would you go back to if we closed?
- How do you describe us to a colleague? (Write the answer down word for word. It is often the category.)
- What nearly stopped you from choosing us?

Do not ask "who are our competitors?" or "would you use this?". People answer the first with whatever brand they have heard of and the second with a polite yes.

## 4. Reading the answers

- **The alternative is what they would do, not what exists.** A clinic that has never heard of the three funded startups in the founder's deck is choosing between a notebook and you.
- **One customer, several alternatives.** A company may use a spreadsheet for one part of the job and an agency for another. Record both and note which part the product replaces.
- **Different groups, different alternatives.** If freelancers compare you with a free tool and agencies compare you with an employee, you have two candidate positionings. Do not average them. Carry both to step 4 and choose.
- **The alternative carries a price anchor.** Whatever it costs today (a salary, an agency fee, a licence, lost hours) is the number the customer will hold your price against. Record it for `pricing`.
- **Switching has a cost.** Ask what moving away from the alternative involves: data migration, retraining, a notice period, a relationship. A value that does not exceed that cost will not move anyone.

## 5. When the alternative is "nothing"

April Dunford notes that the status quo is often the real competitor and that many business deals are lost to no decision at all. Three different situations hide behind "nothing":

| What "nothing" means | Sign | Consequence |
|---|---|---|
| They do it by hand and it mostly works | "we manage" | The value must be large and obvious; small savings will not move them |
| They live with the damage | they can tell you what it cost last month | A real opening: position against the cost of the damage |
| They do not have the problem | they cannot recall a recent case | Not a customer. Leave them out of the segment |

If most people the founder has talked to are in the third row, say so before anything else. The problem is the positioning's foundation and it is missing. Send the founder to `idea-validation`.

## 6. Phantom competitors

A phantom competitor is a company the founder worries about and customers never mention. Listing it pulls the wording toward a fight nobody is watching. Rules:

- Put it in a "watching" list in the sheet with the date.
- Move it into the alternatives the first time a prospect brings it up unprompted.
- Never write public copy against it.

The reverse error also happens: the founder says "we have no competitors". Then the alternative is the manual way or doing nothing, and that is what the sheet records.

## 7. Evidence table format

Use this in the sheet. One row per piece of evidence, shortest faithful wording.

| # | What was said or done | Who (role, company type, country) | Source and date | Rank | Supports |
|---|---|---|---|---|---|
| 1 | "We lose about ten hours a month to no-shows" | owner, physiotherapy clinic, 4 staff, be | call notes, 2026-11-12 | 3 | problem, cost |
| 2 | Keeps bookings in a paper diary and phones patients the day before | same | observed on site | 1 | alternative |

"Supports" names the field of the sheet. A field with no row is unknown.

## 8. A worked example (made up)

A two-person team in Lyon built a tool that reads supplier invoices for small restaurants. Their deck listed four accounting-software companies as competitors.

Notes from seven conversations showed something else. Five restaurant owners handed a shoebox of invoices to an external bookkeeper once a month and learned their food cost six weeks late. One typed invoices into a spreadsheet on Sundays. One did nothing. Nobody mentioned any of the four companies.

Alternatives in the sheet: (1) the bookkeeper and the monthly shoebox, (2) a Sunday spreadsheet. The four companies went to the "watching" list. The cost of alternative (1), in the owners' words: "I find out in March that January was bad." That sentence, not a feature list, became the starting point for the value.
