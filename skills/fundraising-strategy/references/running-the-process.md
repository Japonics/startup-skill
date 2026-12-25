# Running the round

Load this in workflow steps 4, 7 and 8. The method is Paul Graham's "How to Raise Money" and Geoff Ralston's "A Guide to Seed Fundraising" (Y Combinator, 2016), retold in our words, with what changes in Europe marked. Both write from US venture practice. Treat their numbers as reference points, not rules.

## 1. Two modes

Graham's first rule: a company is either raising or not. Raising takes over the founder's head and stalls growth, so do it in a short, defined period and finish.

| Mode | What you do | What you refuse |
|---|---|---|
| Not raising | Build, sell, send updates to people who asked | Meetings "to get to know each other" with investors. Reply that you are heads down and will write when the round opens |
| Raising | One founder runs it full time for a fixed period; the others keep customers and product moving | Anything that is not customers, product or the round |

Outside the raising period Graham would take only money that needs no convincing and no negotiation. In Europe even that money needs paperwork (see `money-in-europe.md` section 6), so "effortless" is rarer here.

Europe note: set the period by the calendar. August and the second half of December are slow in most countries. A period of eight to twelve weeks of active talks, not counting the paperwork afterwards, is an assumption to plan with, not a statistic.

## 2. How much: three plans

Do not fix one number. Graham advises several plans for different amounts; Ralston says the same and adds that each plan must show the company succeeding.

| Plan | Money | What it buys | Result an outsider can check | Who it is for |
|---|---|---|---|---|
| A: no round | 0 | Nothing new; costs cut to revenue | Break-even by a date | Yourself. It is also your bargaining position |
| B: small | The founder's figure | One or two people or one market step | For example 60 paying clinics in 12 months | Angels, a small fund |
| C: large | The founder's figure | A team and a second country | For example two countries, a named revenue level | A fund that leads rounds |

Sizing rules from the canon, with the European translation:

- **Months.** Ralston: fund 12 to 18 months, enough to reach the next milestone that makes the company fundable again. In Europe add the months the close itself takes; money that arrives in month four of your plan is three months late.
- **Bottom-up.** Count people times monthly cost times months, then add other costs. Graham and Ralston both use one flat monthly cost per engineer, set for the United States. Do not copy it: use the real loaded cost in the founder's country from `runway-and-unit-economics`.
- **Dilution.** Rules of thumb from the canon. Ralston: about 10% is excellent, most seed rounds sell up to 20%, avoid more than 25%. Graham: under about 15% in the first small phase, no more than about 25% in the next, and more than about 40% sold in total before a first large round makes that round hard. These are US reference points. European early rounds can be smaller in money for a similar share; if an investor asks for 30% for a small sum, show the founder what remains after two rounds with `cap-table-and-terms` before answering.
- **Start low.** Graham: name a lower target than you hope for, because reaching most of a small target reads as momentum, and you can always take more. Do not lie about the plan; give plan B and keep plan C ready.
- **Enough is a decision.** Too much money sets a valuation the next round must beat by a wide margin, and people are the cost that is hardest to undo.

Write the three plans into `startup/funding/round-plan.md`. A plan is done when each line has a cost, a month and a result.

## 3. Valuation and price

- At this stage no formula gives a value; interest sets it (Ralston). Priorities in Graham's order: get the money you need, then good investors, and valuation third at best.
- The first investor who commits sets the price for the rest. If later investors get better terms, give the earlier ones the same.
- Postpone the price question until an investor says they want in: "Do you want to invest? Then let us talk about terms."
- A lower price closes faster. A round that will not close at one cap may close at a lower one.
- Deferring the price with a convertible instrument is common. In Europe the instrument is national: see `cap-table-and-terms` before promising anyone a "SAFE".

## 4. The stages and what counts as progress

Know the steps between the first meeting and money in the bank. They differ for an angel and a fund.

| Step | Angel | Fund |
|---|---|---|
| 1 | Message or introduction | Message or introduction to a partner, not an associate |
| 2 | One or two conversations | First call, then a meeting with one partner |
| 3 | Decision, often alone | Partner meeting; sometimes references and customer calls |
| 4 | Short document; in some countries a notary | Term sheet, then due diligence |
| 5 | Money | Long-form documents, signing, notary and register where required, money |

Rules for reading where you are:

- **Ask at the end of every meeting:** what happens next, what do you need from us, who else decides, by when. A vague answer means no for now.
- **Judge by actions.** Introductions made, references called, a document sent: these are progress. Praise is not.
- **Everything short of a clear yes is a no.** Silence after two reminders is a no. Move on and keep them on the update list.
- **A commitment is confirmed in writing**, with the amount and the terms. Count the money when it is in the bank. Graham notes that even well-known investors sometimes back out.
- **"We will join once you have a lead"** means no, unless the round becomes sought after. Speak to such investors last.
- **Associates who write first** rarely decide. Ask for the partner.

## 5. Parallel, ranked, with honest deadlines

- Talk to investors at the same time, not one after another. Parallel talks save weeks and create the only pressure that is fair: other real interest.
- Rank by expected value: your estimate of the chance of a yes times the cheque. `scripts/investor_list.py` does the sorting from the founder's own estimates.
- The first commitment is the hardest and often half the work. Friends and family usually do not count as that signal.
- Take acceptable offers when they come. Do not gamble a real offer against a possible better one. As the round fills, raise your bar.
- Deadlines: if an investor sets one, a few working days is reasonable only if you have already been talking to others; anything shorter is pressure. If you set one ("we close on the 30th"), it must be true.
- Never invent other investors' interest. Graham calls it risky and most founders cannot carry it off; in a small national market people simply check.
- Keep the company growing during the round. Report one new number in each follow-up.

European translation: a "lead" matters more often here. Many angels and small funds want someone to set terms and do the checks. Find the lead early, ask them plainly whether they will set the terms, and let followers rely on their work.

## 6. In the room

From Ralston's guide and Graham's "How to Convince Investors":

- The aim of a first meeting is a second meeting.
- Say what the company does in the first sentence, in words a relative would understand.
- Let the investor talk at least as much as you. Listen for the real objection.
- Stick to what is true. Confidence that rests on facts you know reads as strength; bluffing reads as bluffing. When you do not know, say how you would find out.
- Investors look for three things: founders who seem likely to get there despite obstacles, a market that could be large, and some evidence so far.
- Be ready for "why now": what changed that makes this possible today.
- Deal with past rejections openly. Say what the worry was and why you think it is wrong or what you changed.
- Do not negotiate in the meeting. "I will come back to you after I have talked to my co-founder and our lawyer" is a complete sentence.
- Do not ask an investor for a non-disclosure agreement for a pitch. Keep customer names and contracts for later.
- If you are new to this, say so and ask how their process works. Nobody penalises that.

## 7. Closing

1. Written commitment with amount and terms.
2. Term sheet or the short instrument. Hand over to `cap-table-and-terms` and a lawyer before signing anything, including a letter of intent.
3. Due diligence: see `data-room-and-updates.md`.
4. Existing owners sign what the law requires. Book the notary where one is needed.
5. Money arrives. Shares are issued or the instrument is signed. Register entries follow.
6. Tell everyone who was in talks that the round is closed, and thank those who said no.

Only then update the runway.

## 8. When to stop

- The list is exhausted and new names are weaker than the ones who said no. Graham's image is air in the straw: stop pulling.
- Three or more investors gave the same reason. That reason is the work for the next quarter.
- The company's numbers went flat because of the round.
- A date you set in advance has passed.

Stopping is a decision: write it in `startup/decisions.md` with the reasons heard, switch to plan A, and name the proof that would reopen the round. If the peers a founder needs at that moment are other founders who have been through it, Founders Dojo (https://japonics.io/startups/founders-dojo) is the place for that conversation.

## 9. Behaviour that follows you

Ralston's list, shortened: never lie, never break a verbal agreement, answer quickly, take a no without argument and leave the door open. Markets in most European countries are small enough that every investor knows the others. Being pleasant to deal with is part of the method.
