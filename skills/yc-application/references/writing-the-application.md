# Writing the application, part by part

The form belongs to Y Combinator and changes between batches. This file does not list its questions. It describes what each part is for, what a reader takes from it and how to review the founder's answer. Open the live form at [ycombinator.com/apply](https://www.ycombinator.com/apply) for the wording and the length limits.

The method is YC's own, from Paul Graham's essay [How to Apply to Y Combinator](https://www.ycombinator.com/howtoapply), Dalton Caldwell's Startup School talk [How to apply and succeed at YC](https://www.ycombinator.com/library/6t-how-to-apply-and-succeed-at-y-combinator) (2018), Michael Seibel's [How to pitch your company](https://www.ycombinator.com/blog/how-to-pitch-your-company/) (2016) and Paul Graham's [How to Convince Investors](https://paulgraham.com/convince.html) (2013), put in our own words. These are the views of the people who run the programme. They describe what persuades YC, which is not the same as what makes a company good.

## Contents

1. Who reads it and how
2. Your role: editor, not author
3. The parts of the form
4. The one-sentence description
5. Progress and numbers, stated honestly
6. The founders
7. Insight, competitors and the obstacle
8. Money, shares and legal facts
9. Other ideas and the odd question
10. The video
11. Why applications fail
12. The last pass

## 1. Who reads it and how

- A partner reads many applications in a sitting. Paul Graham's essay speaks of about a hundred a day in the busy period, and of a reader who has already seen fifty that day when yours opens.
- Each partner reads alone, so the application has to work without anyone explaining it.
- The reader first wants to know what the company makes, to have something to hang the rest on. Then they look at who the founders are. If the founders look promising they go on to the video, the demo and the routine answers.
- The reader is on the founder's side. Caldwell says readers look for evidence that the team is serious and moving, not for reasons to reject.
- Paul Graham's central claim is that the most common failure is not a weak company but an unclear text. In his words, the goal is to be understood, not to sell.

Two consequences shape everything below. The first sentence of each answer carries the answer. And every sentence that could appear in another company's application is noise.

## 2. Your role: editor, not author

The founder writes. You question, check and cut. The reasons are practical:

- **A partner will ask about every line.** An interview is a few minutes of fast questions on what the application said. A founder who did not write the sentence cannot defend it.
- **Text written by a model reads like every other application.** The cookbook's advice, and ours: use a tool to correct English and to find unclear sentences. The content stays the founder's.
- **Invented or rounded-up progress is the one thing that ends a relationship with an investor.** A small true number is fine. YC funds ideas with no numbers at all.

What you do:

1. Interview the founder for raw facts and write them down in their words.
2. Ask the question a partner would ask about each claim: "how many, since when, how do you know".
3. Mark each statement as known, assumed or unknown.
4. Offer cuts and reorderings. Show the before and after.
5. Fix grammar and spelling in English without changing the voice. Keep the founder's short, plain sentences. Do not add adjectives.
6. Refuse to write a number, a customer, a title or an achievement the founder has not given you. If a part has no true answer yet, write "none yet" and what the team will do about it.

If the founder asks you to "just write it", produce a skeleton of their own facts in the order a reader needs, with gaps marked, and ask them to rewrite each part in their words.

## 3. The parts of the form

The table groups what the form has asked for in recent years, as described in YC's own essay and talks. Treat the grouping as assumed until you have the live form open: parts are added, merged and reworded between batches.

| Part | What the reader wants from it | How to review the answer |
|---|---|---|
| Company basics: name, a very short description with a tight character limit, link, where the company and founders are | To file the company in their head in five seconds | The short description names the thing and the user. No slogan. |
| What the company makes | A picture clear enough that they could rebuild a rough version | See section 4. No problem statement before the product. |
| Demo or product link, login if needed | Proof that something exists | The link works from a private window. Test account included. No sign-up wall. |
| Founders: who they are, who builds, how they met, how long they have worked together | The kind of team this is and whether someone can build the product | See section 6. It must be obvious who writes the code or does the science. |
| Progress: how far along, how long working on it, users, revenue, growth | The ratio of work done to time spent | See section 5. Dates on every number. |
| The idea: why this, what the founders know about it, who needs it | Whether the founders understand something others miss | See section 7. One specific insight. |
| Competitors and what the founders understand that they do not | Whether the founders know the field | Names, including "a spreadsheet" and "nothing". Never "no competition". |
| How the company makes or will make money, and how big it could get | One simple model and a count from the bottom up | Customers times price per year. One model, not three. |
| Equity, investment so far, legal structure | Whether there is a hidden problem | See section 8. The same facts as the register. |
| Other ideas the team considered | A second chance for a strong team with a weak idea | See section 9. Do not leave it empty. |
| Something surprising or clever the founders did, and what they have discovered | Whether these are people who find a way | See section 9. A true story with a result. |
| The one-minute founder video | How the founders talk and whether they like each other | See section 10. |

For a first pass, the cookbook builder arranges the founder's seven raw facts in reading order:

```bash
python3 scripts/cookbook_tool.py run y-combinator-application company="..." does="..." user="..." proof="..." insight="..." founders="..." risk="..." --out draft.txt
```

Empty fields come back as a list of what is still missing. That list is the work.

## 4. The one-sentence description

The test, from Paul Graham: how close could the reader come to rebuilding the product from the sentence alone? "A platform that transforms healthcare scheduling" scores zero. "Software that phones patients on a waiting list when a physiotherapy appointment is cancelled" scores high.

**How to get there with the founder**

1. Ask them to describe what a user does, step by step, from opening the product to getting the result. Seibel's advice when the short version will not come: walk through the user's path.
2. Take the nouns and verbs from that description. Throw away every adjective.
3. Write: `[Company] is [a thing a stranger can picture] that [does what] for [whom]`.
4. If a known product is a fair comparison, use it: "X for Y" works when X is something everyone knows and the comparison is true. Paul Graham's point is that sounding derivative costs nothing.
5. Prefer the narrow, true description of what exists today to the broad description of the vision. The vision goes later.
6. Run the email test, also Seibel's: send two sentences to a clever friend outside the field and ask them to explain the company back. Their words show what was understood. Their questions show what is missing.

**Words to cut on sight:** platform, solution, ecosystem, revolutionary, innovative, next-generation, AI-powered (unless followed by what the model does), disrupt, empower, synergy, world-class, cutting-edge, game-changing, holistic, end-to-end. `scripts/yc_check.py lint` finds them.

**Three lengths.** The form has a very short description and a longer one. Other programmes ask for 50 or 150 words. Write all three in `answer-bank.md`. The first sentence is the same in each. The longer versions add proof, not adjectives.

**In Europe.** Write for a reader who does not know the country. "ZUS", "Steuerberater", "mutuelle" and "KRS" mean nothing in San Francisco. Say "the Polish social insurance office" or "tax advisers in Germany, who by law file most company returns". One clause, then move on. Name the country: a reader will otherwise assume the United States.

A made-up example of the path from first draft to usable sentence:

| Version | Text | What is wrong or right |
|---|---|---|
| First | "An AI-driven platform revolutionising compliance for European SMEs." | Nothing a reader can picture. |
| Second | "We help small companies with e-invoicing." | Better. Which companies, what help? |
| Third | "Fakturo checks every invoice a Polish small business issues against the national e-invoicing system before it is sent, and fixes the errors that get invoices rejected." | A stranger can picture it. Country named. One clause explains the system. |

## 5. Progress and numbers, stated honestly

Seibel's measure: progress is what was done compared with the time it took. A team that built and launched in six weeks with three users shows more than a team with thirty users after two years. So every figure needs its date and the start date needs to be true.

**Rules** (all figures in the examples are made up)

| Rule | Good | Not acceptable |
|---|---|---|
| A number, a unit and a date | "11 clinics active in the week of 14 December" (example, add the year) | "strong traction" |
| Paying is not the same as using | Example: "4 pay EUR 50 a month, 8 use it free" | "12 customers" |
| Recurring is not the same as one-off | Example: "EUR 200 monthly recurring, plus one EUR 3,000 pilot fee in October" | "EUR 3,200 revenue" presented as monthly |
| A grant is not revenue | Example: "EUR 40,000 grant from [body], no equity" under funding | grant money in the revenue line |
| A letter of intent is not a sale | "2 signed letters of intent, not binding" | "2 enterprise customers" |
| A waiting list is not users | "310 emails, 40 answered our survey" | "310 users" |
| Growth needs its base | "from 3 to 11 active clinics between September and December" | "growth of several hundred per cent" |
| The founder's own salary or consulting income is not company revenue | leave it out or name it as consulting | counting it as revenue |
| Currency as earned | Example: "EUR 200 (about USD 2xx on the day)" if the form wants dollars | silent conversion at a kind rate |

Caldwell names the hidden-salary case and the "revenue but not launched" puzzle among the things that make a reader stop trusting an application.

**No numbers yet.** Say so and give what exists: how many people with the problem the founders talked to, what they learnt, what was built, when the first user is expected. YC funds teams with only an idea.

**A weak number.** State it as calmly as a strong one, then the reason and the next step. A made-up example: "2 of 9 pilots converted. The seven that did not all needed an integration with one booking system, which ships in January." A reader finds the weak number anyway. Hiding it turns a product problem into a trust problem.

**Where each number comes from.** In the answer bank, note the source next to every figure: the billing export, the analytics view, the bank statement. A partner will ask, and all founders must give the same value.

**Other people's data.** Customer names only with their consent. No personal data of users in the application or the demo account.

## 6. The founders

Paul Graham calls the question about each founder's most impressive achievement the most important one in the form. What counts is how hard the thing was, not what category it falls in.

- **One or two sentences per founder, one achievement each.** Something built, won, fixed or carried through. It may be outside work: a tool with real users, a competition final, a difficult rescue of a failing project.
- **Not this startup.** The reader already knows about it.
- **Specific enough to check.** A made-up example of the level of detail: "Rewrote the routing engine of a logistics company so that 400 drivers' daily plans compute in 40 seconds instead of 6 minutes." Not "experienced engineer".
- **Translate European credentials.** A US reader may not know the school, the national olympiad or the employer. Say what the thing is and how selective, with the real counts: "one of [n] finalists of the national informatics olympiad out of about [m] entrants".
- **Who builds.** Caldwell's first piece of advice to applicants: make it plain that at least one founder can make the product, whether that is code, hardware or science. If nobody on the team has the usual background, the proof is a working prototype the founders made themselves.
- **The team as a unit.** Seibel lists what an investor wants to know: how many founders, whether one is technical, how long they have known each other, whether all are full time, and whether the shares are split roughly evenly. Answer each in a clause.
- **Full time.** If someone is working out a notice period or finishing a degree, give the date.

Refuse to inflate. If the founder cannot name anything hard they finished, ask about school, sport, a side project, the army, a family business. If there is truly nothing, the honest application says less, and the better use of the next three months is to build something.

## 7. Insight, competitors and the obstacle

**Insight.** Paul Graham: easy to use and well designed is not an insight. Seibel: an insight is something specific the founders know about the problem that others do not, learnt from customers, from the data or from having lived it. Ask the founder:

- What did you believe before the first ten conversations that turned out wrong?
- What do incumbents get wrong, and why do they keep getting it wrong?
- Why now: what changed in the last two years (a law, a price, a technology, a habit) that makes this possible? Paul Graham's essay on convincing investors treats "why now" as the sign of an external wave.

European examples of "why now" that are real when true: a new obligation with a date (e-invoicing mandates, the Accessibility Act, the AI Act), a public register opened as an API, a payment rule, a staffing shortage with public numbers. State the law and the date, not "regulatory tailwinds".

**Competitors.** Name them. Include what people do today without software. Then one sentence on what the founders understand that those companies do not. "No competition" tells the reader the founders have not looked or the market does not exist.

**The obstacle.** Paul Graham's advice is to name the hard part yourself, with a plausible way through. A reader who spots an obstacle the application ignores concludes the founders have not seen it. One obstacle, one plan, two sentences.

**Market size, from the bottom.** Count customers and multiply by a yearly price. For a European company say which countries the count covers and what the path beyond the first country is: language, law and sales channel change at each border, and a US reader will ask. The shape of a good answer, in an invented example: "38,000 physiotherapy practices in Germany, Austria and Switzerland at EUR 600 a year is EUR 23m. The same product needs a new insurer integration per country." The founder gives their own count and its source.

## 8. Money, shares and legal facts

These parts are read for hidden problems. The right answer is the plain truth, matching the documents.

- **Share split.** Give the percentages. If one founder holds far more than the others, say why in one sentence. If the split has not been agreed, agree it before applying: Caldwell notes how many teams discover while filling in the form that they never had the conversation. See `founders-agreement`.
- **Vesting.** If there is none, say so and say the team will adopt it.
- **Money raised.** Amount, instrument, from whom, on what terms. Grants listed separately with their conditions.
- **Legal structure.** "Polish sp. z o.o. registered last year, two shareholders, no parent company. We understand YC needs a parent in one of the countries it lists and have taken tax advice on the swap" is a strong answer. So is "no company yet".
- **Anyone else with a claim.** Former co-founders, a university, an employer, an agency that wrote the first version. Disclose and say what is being done.
- **Other accelerators.** List them. YC expects more progress from a team that already had one.
- **Where the founders will live.** Say whether the team will be in San Francisco for the batch and where it expects to be afterwards.

## 9. Other ideas and the odd question

**Other ideas.** YC sometimes funds a team for an idea other than the one it applied with. Paul Graham says readers turn to this answer when they like the founders and doubt the idea. Give one to three real alternatives the founders have thought about, a sentence each, ideally in a field they know. An empty answer wastes a second chance.

**The question about beating a system.** The form has asked for a time a founder found a clever way around an obstacle outside computing. Paul Graham writes that a good answer has rescued weak applications. What works: a true, specific story with a result, legal and not at anyone's expense. What does not: a generic story about working hard, or anything that amounts to deceiving people. If the founder has no such story, a plain short answer is better than an invented one.

**What have you learnt or discovered.** A place for the single most interesting fact from customer conversations. Jessica Livingston's advice for interviews applies here too: specific details from the field, even ones only an insider would care about, beat generalities.

## 10. The video

Requirements are in `yc-facts.md`. How to make a good one:

1. Write four bullet points: who we are, what we are building, why us, one fact that shows progress or character. No script.
2. Sit together, close to the camera, facing a window. A phone on a stack of books is enough. Quiet room, no music.
3. Each founder speaks. The one who will lead the interview says what the company does.
4. Record five takes without stopping. Choose the one that sounds like talking to a friend. Small slips are fine.
5. Check the length: one minute. Caldwell describes twenty-minute videos and product demos pasted in place of the founders as common ways to waste the reader's goodwill.
6. Founders in different cities: he suggests waiting a few days to be in one room if possible, because a missing co-founder makes the reader wonder why. If it is not possible, record a video call, which YC allows.
7. Show the take once to someone who does not know the company and ask them to say what it does.

Accents are not a problem. Unclear sound is. Speak a little slower than feels natural and say the company name and the key number clearly.

## 11. Why applications fail

From the sources above, in order of how often the authors mention them:

1. **The reader cannot tell what the company does.** Jargon, a paragraph on the problem before the product, a vision in place of a description.
2. **The form is not filled in properly.** Empty answers, missing links, no founder profiles, typos. Caldwell is blunt that this is common and treated like a careless job application.
3. **The video ignores the instructions.** Too long, a demo, a founder missing.
4. **Nobody on the team is shown to be able to build the product.**
5. **Facts are obscured.** Launched or not, paying or not, who wrote the code.
6. **No sign the team is serious.** The application reads as written on a whim.
7. **Marketing language and inflated claims.** Paul Graham calls them noise.
8. **An obvious obstacle is not mentioned.**
9. **The founders' achievements are generic.**
10. **The answer about other ideas is empty.**

Caldwell's view is that an application which follows the instructions, is clearly written, shows who can build the product and shows the team is serious already stands well above the rest, because so many miss one of the four.

Mistakes specific to Europe:

- Local terms and institutions left unexplained.
- A market counted for one small country with no path beyond it, or "Europe" counted as one market.
- Grant income shown as revenue.
- Prizes and competition wins listed as progress. They are not customers.
- A formal, defensive tone. American readers expect plain statements in the first person: "we built", "we sell", "we do not know yet".
- Submitting in the last hour, which in Europe is before dawn.

## 12. The last pass

1. Run `python3 scripts/yc_check.py lint startup/funding/yc/application-draft.md` and fix what it finds.
2. Read every answer's first sentence alone. Does each one answer its question?
3. Read it aloud. Cut every sentence that adds nothing. Paul Graham: every unnecessary word weakens the rest.
4. Check every number against the answer bank and its source.
5. Check every link and the demo login from a private browser window.
6. Give the text to one person outside the field. Ask them to tell you what the company does, who it is for and what is hard. Fix what they could not say.
7. All founders read the final version and agree with every figure, including the share split.
8. Submit at least a day before the deadline and check that the confirmation email arrived.
