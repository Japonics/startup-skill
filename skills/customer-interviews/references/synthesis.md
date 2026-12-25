# Synthesis: from notes to a decision

Load this in steps 6 and 7. It covers what to write after a call, how to weigh what people said, the grid, the rules for reading it, when to stop, and how an AI agent should and should not help.

## What a statement is worth

Sort everything the person said or did into four kinds before it goes in the grid.

| Kind | Examples | Worth |
|---|---|---|
| Compliment | "great idea", "I would use that", "keep me posted" | nothing. Do not record as support |
| Opinion or prediction | "I think practices would pay", "we will probably need this next year" | a lead for a question, not evidence |
| Fact about the past | "three slots stayed empty last week", "we hired a temp for it in March" | evidence |
| Commitment | gave more time, made an introduction, showed the spreadsheet, asked to be the first to try it, offered to pay | the strongest evidence a conversation can give |

Eric Migicovsky's lecture names the first two as the data to throw away: compliments, and what he calls fluff, meaning generic statements and hypotheticals. Rob Fitzpatrick's book makes the same point about commitments: what a person gives up, whether time, an introduction or money, says more than what they say.

## The note

Five minutes, immediately after the call. Use `assets/interview-note.md`. The fields that matter most:

- **One word-for-word quote.** Their words, not a tidy version. These become the language of the landing page later.
- **Last time.** The event, with a date if they gave one.
- **Workaround.** What they do today, with what, and who does it.
- **Three numbers.** Cost of one occurrence, frequency, who decides on spending. Mark each "their count", "their estimate" or "not given".
- **Surprise.** What the founder did not expect. Often the most useful line.
- **Gave.** Time, introduction, document, nothing.
- **Founder's talking share.** A rough fraction.

Empty fields stay empty. An agent must not fill them in from what would be plausible.

## The grid

One row per person, the same columns for everyone. Copy `assets/synthesis-grid.md`.

| Code | Role, organisation, size | Friend? | Last time it happened | Workaround | Cost per occurrence | Frequency | Who pays | Tried before, why not enough | Quote | Gave | Surprise |
|---|---|---|---|---|---|---|---|---|---|---|---|

Read each column from top to bottom:

- **Workaround column.** Are the workarounds alike? Three similar ones are the pattern you are looking for.
- **Cost and frequency.** Multiply them per person. Is the monthly cost of the problem in the same range across people?
- **Who pays.** Is it the person you talked to?
- **Tried before.** The tools and services named here are the competitors. Pass the list to `market-and-competitors`.
- **Gave.** How many gave more than polite time?
- **Friend column.** Does the pattern hold without the friends?

## Rules for the reading

Apply in order. State the rule you used.

| What the grid shows | Reading | Next step |
|---|---|---|
| Three or more people told the same story in their own words, each with a workaround and a cost | the problem is real for this group | `idea-validation`: set a threshold and test whether anyone pays |
| Stories match, but the person who pays is someone else | right problem, wrong interviewee | five conversations with the payer |
| Every story is different | the group is too wide | narrow by the attribute that separates the strongest story from the rest, then five more |
| One strong story, the rest shrug | a segment inside the group | find five more like the strong one |
| Pleasant conversations, no workaround, no cost anyone can name | it does not hurt enough | ask the same group what does cost them time and money, or return to `startup-ideas` |
| The pattern holds only among friends | not evidence yet | five strangers |
| People describe a different, bigger problem than the one asked about | follow it | rewrite the learning goals and the script around that problem |
| Fewer than three conversations | too early to read | keep going. Report what was heard, not what it means |

The "three in their own words" rule is the cookbook's. It is a practical convention, not a statistical result.

## How many is enough

No study gives the right number, and the sources disagree in emphasis. Migicovsky says to begin with one, three or five and improve as you go. Gustaf Alströmer speaks of drawing conclusions after five or ten. The cookbook says five in one narrow group, then read everything in one go.

Working rule: stop when two conversations in a row add nothing new to the grid. If that has not happened after ten in one narrow group, the group is still too wide or the questions are too loose.

Do not use the count as a goal. "We did thirty interviews" with no pattern is thirty conversations in the wrong group.

Michael Seibel of Y Combinator warns from the other side: hundreds of interviews and surveys can become a way to avoid putting something in front of a customer, and people learn most about a solution once they can see one. Interviews establish the problem. They do not design the product. When the problem pattern is there, move on.

## Distortions to check before believing the result

| Distortion | How it shows | Check |
|---|---|---|
| Friends and family | everyone is supportive | read the grid without them |
| The founder talked | notes are full of reactions to the idea | talking share above a third in the notes |
| Leading questions | everyone "agrees" it is a problem | reread the script for "would", "do you think", "is it annoying" |
| Only the willing | people who agreed to talk care more than those who did not | note how many were asked and how many refused, and why if known |
| The loudest story | one vivid quote stands in for the pattern | count how many people said something similar |
| Wanting it to be true | the synthesis is more confident than the notes | every claim carries "n of N" |
| Hearing a solution | "they want an app that..." | rewrite as what they did and what it cost |

## How an AI agent may help with synthesis

Useful, with coded notes that contain no names or contact details:

- putting notes into the grid without changing the wording of quotes,
- grouping similar workarounds and counting them,
- listing contradictions between people,
- pointing out which learning goal has no evidence yet,
- drafting the synthesis with "n of N" on every claim.

Not allowed:

- writing quotes, or "typical" customers, that are not in the notes,
- estimating what people would have said,
- simulating interviews. The Pew Research Center tested model-generated respondents against its own surveys of Americans in 2026 and found an average gap of about 12 percentage points across nearly 300 questions, with some answer options never chosen by the model at all and common views exaggerated into near-unanimity. That last failure is exactly what a founder hoping for agreement does not need,
- receiving names, emails, phone numbers or recordings in a prompt.

If the founder pastes raw material with identifying details, remove them in your working copy, say so, and suggest they keep the original only in the private list or delete it.

## Writing the synthesis

Keep it to one page. Outline in SKILL.md. Rules:

- Lead with the reading and the rule behind it.
- Every claim has a count: "4 of 6 keep a paper list".
- Quotes are exact and carry the code, never the name.
- Numbers carry their status: their count, their estimate, assumed.
- One section on who is missing: the payer, a size class, a region, people who refused.
- End with the decision, the date and what would change it.

## Worked example (made up)

Six conversations with owners of physiotherapy practices with one or two therapists in the Netherlands. Two were friends of the founder.

| Finding | Count |
|---|---|
| Had an empty slot from a late cancellation in the past week | 5 of 6 |
| Keep some kind of waiting list | 4 of 6 (3 on paper, 1 in a messaging group) |
| Actually phone people from it | 1 of 6 |
| Named a cost per empty slot | 5 of 6, between €40 and €55 (their own prices) |
| Decide on spending alone | 6 of 6 |
| Pay for booking software today | 4 of 6 |
| Offered an introduction | 3 of 6 |

Reading: the first rule applies. Five of six told the same story, and it holds without the two friends (3 of 4). Surprise: the waiting list exists almost everywhere and nobody has time to use it, so the problem is the phoning, not the missing list. Missing: practices with a receptionist, who may have that time. Next: `idea-validation`, with the four who already pay for booking software as the first people to see an offer.
