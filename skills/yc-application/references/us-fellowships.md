# Other US routes for young founders: fellowships

An accelerator asks about the company. A fellowship asks about the person: what they have made, how fast they learn and what they would do with time and money. Most can be applied to with no company and some with no idea.

The word covers two different things: gifts with no equity, and ordinary investments under a friendlier name. Sort every programme into one of the two before anything else.

This file gives no amounts, percentages, ages, dates or cohorts. Open the programme's page before the founder writes a word, read the current terms there and say when you did.

## Contents

1. The programmes by kind
2. What a founder in Europe has to check
3. Choosing
4. What they look for
5. Writing the application
6. Tax, studies and status
7. Not only for the young

## 1. The programmes by kind

| Programme | Kind | What it asks in return | Who it is for | Where | Official page |
|---|---|---|---|---|---|
| Thiel Fellowship | Gift, paid over time | No equity. The fellow has to leave university | Young people under an age limit and without a degree, judged as individuals, with real progress on a concrete project | Anywhere | [FAQ](https://thielfellowship.org/faq) |
| Emergent Ventures | Gift, size set case by case | No equity mentioned on the page | People with an idea for improving something, teenagers included, worldwide | Anywhere | [Mercatus Center](https://www.mercatus.org/emergent-ventures) |
| Z Fellows | Short programme, with an optional small investment at a very high valuation cap | Nothing, or a very small stake if the investment is taken | Builders, solo or in a team, also with a job or studies | Mostly online, with a day in person in the United States | [zfellows.com](https://www.zfellows.com/) |
| a16z speedrun Alpha | Investment: a fixed part for equity, more money tied to the next round | Equity at once, pro rata rights | Software engineers who are students or recent graduates. The page has asked for authorisation to work in the United States | In person in San Francisco | [speedrun.a16z.com/alpha](https://speedrun.a16z.com/alpha) |
| South Park Commons Founder Fellowship | Investment: a fixed part for equity, more money tied to the next outside round | Equity at once | People set on building a very large company, with or without an idea | In person at one of its offices | [southparkcommons.com](https://www.southparkcommons.com/) |
| South Park Commons membership | Residency, neither gift nor investment | Time | People not yet sure they will start a company | At one of its offices | same |
| Entrepreneurs First, programme for young Europeans | Talent programme that can end in an investment | Read the terms on the page, or ask | Recent graduates without a co-founder or an idea | Partly in the United States | [EF Europe FAQ](https://www.joinef.com/faqs/europe/) |

Collect from each page, in this order: is a call open and until when (with the time zone); age or graduation limit; the sum and how it is paid; equity, instrument and later rights; weeks in person and where; work authorisation or visa help; rules on AI. Where the page is silent, write "not published" and ask the organiser in writing.

Y Combinator is described in `yc-facts.md`.

## 2. What a founder in Europe has to check

| Question | Why | Where the answer is |
|---|---|---|
| Can I take part without US work authorisation? | Some programmes require it outright. A programme that pays a salary, or invests in a US company the founder works for, raises the same question | The eligibility page, then an immigration lawyer |
| Must I be there in person, and for how long? | A gift usually lets the fellow stay at home. An investing fellowship usually means weeks in the United States | The page |
| Is it a gift or an investment? | A gift has tax consequences for the person. An investment needs a company, often a US one | The page, then the documents |
| Does an investment require a Delaware company? | Then everything in `apply-from-europe.md` on the flip applies | Ask before applying |
| Do I have to leave university? | Thiel requires it. Most others do not | The page, and the university's rules on leave |
| On what status do European participants enter the United States? | A tourist entry does not cover work | Ask the organiser in writing, then a lawyer |

## 3. Choosing

The cookbook's decision tool asks what the founder is looking for and narrows to one programme:

```bash
python3 scripts/cookbook_tool.py run us-fellowships
python3 scripts/cookbook_tool.py run us-fellowships answers=1,2
```

Check two things by hand after it answers: whether a call is open, and, for an investing fellowship in the United States, whether the founder may work there.

A plain rule when the tool is not to hand:

| The founder wants | And is | Look at |
|---|---|---|
| Money with no equity | under the age limit, no degree, willing to leave university | Thiel |
| Money with no equity | anyone else | Emergent Ventures |
| People and a short test, without leaving a job or studies | someone who builds | Z Fellows |
| Investment and a move to the United States | allowed to work there, a software engineer, a student or recent graduate | Alpha |
| Investment and a move to the United States | set on a large company, idea or not | South Park Commons, and Y Combinator |
| To stay in Europe | any | European routes in `accelerator-selection` and `grants-and-programmes` |

## 4. What they look for

All of these programmes read for the same thing: evidence that this person finishes hard things without being told to.

| Strong evidence | Weak evidence |
|---|---|
| A tool, app or device that strangers use, with the number | A list of courses and certificates |
| An open-source project other people contribute to | "I have always been interested in technology" |
| Research, a robot or an event done with the person's own money and time | A place in a contest with no word on what was made |
| A failure that was diagnosed and fixed, with the dates | A general statement of mission |

The cookbook's made-up example: Sanne, 20, from Utrecht, built a cheap smog sensor with a friend, and 40 schools mounted it. Her application gives the number of schools, the cost of one sensor and a winter fault fixed in two days. It leaves out the mission statement.

## 5. Writing the application

1. **One thing.** The hardest thing the founder has finished. The problem, their own part, the result.
2. **Three months.** What they will do next that can be shown at the end.
3. **The block.** What stands in the way: money, equipment, people or time. A fellowship exists to remove one block.
4. **A stranger's read.** If someone outside the field does not follow the first paragraph, rewrite it.
5. **Send and keep working.** Programmes that are open all year notice progress on the next application.

Rules on AI differ and matter here more than anywhere. Read each programme's rule first.

- **Emergent Ventures** has stated that it tests every submission and rejects any that used AI for more than proofreading. Confirm on its page. For this programme you do not draft, restructure or rephrase. You may ask questions aloud to help the founder think, and you may point out spelling mistakes in what they wrote. Tell the founder this limit before you start.
- **a16z speedrun** has asked that videos be recorded by the founders in their own voice, not a generated one.
- Where a page says nothing, the safe practice is the same: the founder writes, you question and check.

Reuse the founder's `answer-bank.md` for facts, never for pasted paragraphs. Fellowship forms ask about the person, and an answer written about the company will miss.

## 6. Tax, studies and status

These are where a fellowship goes wrong for a European. None is settled by this skill.

- **Tax.** A grant paid to a person may be taxable income in their country of residence, even when a US foundation pays it. It can also affect student benefits, scholarships and health insurance tied to student status. See a tax adviser at home before the first payment. Bring the award letter and the payment schedule. Ask whether the money is income, a gift or something else under national law, in which year it is taxed and whether it should go to the person or a company.
- **Studies.** Leaving university is hard to reverse in some systems and simple in others. Read the university's rules on leave of absence and readmission before accepting. Student status can also carry insurance, benefits or a residence permit: list what the founder would lose and check each at its source.
- **Minors.** A founder under 18 needs a parent or guardian for contracts and usually for travel.
- **Status in the United States.** Ask the organiser on what basis European fellows enter and work, and have an immigration lawyer confirm it for the founder's citizenship.

## 7. Not only for the young

Several of these programmes, and Y Combinator, set no upper age limit: check each page. A founder of 35 with a family reads the same pages. What changes is the cost of weeks abroad, which belongs in the decision.
