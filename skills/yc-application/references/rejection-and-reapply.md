# After a rejection

Most applications to any selective programme are turned down, because places are few. One rejection says little about the company. What the founder does in the following weeks says a lot.

Sources: YC's [FAQ](https://www.ycombinator.com/faq) and [apply page](https://www.ycombinator.com/apply), Dalton Caldwell's 2018 talk, Paul Graham's [How to Convince Investors](https://paulgraham.com/convince.html) and [How to Raise Money](https://paulgraham.com/fr.html) (2013), Max Junestrand's Startup School talk and the a16z speedrun FAQ. Appeal routes for public grants come from the Startup Cookbook article "Rejected: what next", **not yet reviewed by a lawyer**.

## Contents

1. The first day
2. What a YC rejection tells you
3. Finding the reason yourself
4. Reapplying to YC
5. The reapplication log
6. Asking for a reason from other programmes and investors
7. Public grants: the clock is running
8. When the answer is not another application

## 1. The first day

Send nothing. Do not reply in anger, do not change strategy the same evening, do not post about it. The Legora founders took one day off after their rejection and returned to work. Tell the team plainly what happened.

Then run the cookbook decision tool. It separates accelerators, investors and grant bodies, because the next step differs:

```bash
python3 scripts/cookbook_tool.py run rejected-what-next
python3 scripts/cookbook_tool.py run rejected-what-next answers=1,2
```

## 2. What a YC rejection tells you

| Stage reached | Feedback | What it most likely means |
|---|---|---|
| Written application rejected | None. YC's FAQ says it gives no feedback without an interview | Unknown. Most often the reader could not see clearly what the company does, who can build it or what has been done. Sometimes the idea or stage did not fit that batch |
| Interview, then no | An explanation by email | The stated reason is the best task list available. Take it literally |
| Late application, silence for weeks | YC says it answers everyone, with no date for late applications | Nothing yet. Keep working |

Do not write to partners asking for feedback on a written application or looking for a way round. Caldwell says in his talk that attention-seeking does not help and that almost everyone accepted was a stranger to YC.

Be careful with offers that appear right after a rejection: paid "YC application coaching", an advisor who knows the partners, a programme sold as a route into YC. Caldwell warns about advisors who ask for money or equity against promises of access. Sam Altman wrote in 2016 that joining another accelerator in order to get into YC raises YC's expectations instead.

## 3. Finding the reason yourself

With no feedback, test the application against the usual causes. Go in this order, because the early ones are cheap to fix and the late ones are not.

| Test | How | If it fails |
|---|---|---|
| Could a stranger say what the company does? | Give the first two answers to someone outside the field. Ask them to explain it back | Rewrite the description. See `writing-the-application.md` section 4 |
| Was the form complete and the video to the rules? | Reread the copy YC emailed. Check every field, link and the video length | Fix the basics |
| Is it plain who builds the product? | Find the sentence that says so | Say it, or show a prototype the founders built |
| Is there progress per unit of time? | Compare what existed at the start and on the day of applying | This is the real work: ship, get users, talk to customers |
| Is the insight specific? | Could the sentence appear in a competitor's application? | Go back to customers. See `customer-interviews` |
| Do the founders know the customer? | Run drill questions 6 to 12 in `interview-drill.md` | The Legora lesson: learn the field, then return |
| Is the business one that venture capital fits? | Count the market from the bottom | If the honest count is small, YC is the wrong source of money. See `fundraising-strategy` |

Keep the reasons from every rejection, of every kind, in one file. The cookbook's rule of thumb: one opinion is noise, the same reason three times is information. Do not rebuild the company on a single comment.

## 4. Reapplying to YC

What YC says:

- A company may apply again. Many accepted companies had applied more than once: the FAQ gives the current share.
- Progress since the previous application is a strong positive signal (FAQ). Caldwell says readers look at the earlier application and are impressed when an unlaunched idea has become a launched product.
- Each application is filled in afresh. The old one is visible in the account for reference.
- One application per batch.

So the reapplication is not a second attempt at the same text. It answers one question: **what is different?**

The cookbook's test: return when you can finish the sentence "since the last application, ... has changed". Good endings: a product in use, paying customers, a co-founder who can build, a changed product after what customers said, a clear answer to the reason given after the interview. Not good: a nicer description, a new logo, a longer market section.

How to write it:

1. Put the change in the progress answer, with dates: "When we applied in [month] we had a prototype and no users. Since then: launched on [date], [n] practices active, [n] paying."
2. If the idea changed, say so and why. YC funds teams that change direction.
3. If a founder left or joined, say so. YC sees both applications.
4. Do not copy answers from the old application without rereading them. Numbers and facts have moved.
5. If the rejection came after an interview, address the stated reason directly, in one or two sentences, with what was done about it. Paul Graham's advice for later investors is the same: name what worried the earlier ones and say why it no longer holds, or why they were wrong.
6. Apply when the progress exists, even between deadlines. Late and early applications are read.

When to reapply: the next batch, if there is something new to say. YC runs several batches a year, so the gap can be a few months: read the next date on the apply page. The Legora team returned after about two months. If nothing has changed, skipping a batch costs nothing.

## 5. The reapplication log

Keep `startup/funding/yc/reapplication-log.md`. One block per application:

```text
Batch applied to:
Date sent:
Stage reached: written / interview
Reason given (their words) or our best guess after the tests in section 3:
State on that day: product, users, paying customers, revenue, team, months worked
One goal before the next application, with a number and a date:
Next application date:
```

When the next application is written, the "state on that day" lines of the two blocks side by side are the progress answer.

## 6. Asking for a reason from other programmes and investors

Outside YC it is reasonable to ask once, briefly, without arguing. The cookbook's note, adapted:

```text
Hello,

Thank you for the decision and for the time you gave our application. I am not asking you to reconsider.

We want to learn from it. What was the main reason, and what result would make it worth talking again?

If that is all right with you, I will send a short update in three months.

Best regards
```

Paul Graham's two rules for investors apply to programmes as well. Treat any answer short of a clear, unconditional yes as a no and keep going. And stay on good terms: someone who spent real time on the decision may have been close, and may invest later. He adds one thing not to do: do not ask an investor who said no for introductions to others.

Some programmes review each team once per application window (a16z speedrun has said so in its FAQ). The way back is then the next window, with something new.

## 7. Public grants: the clock is running

A grant refusal is different in kind: it is often a formal decision with an appeal route and a short deadline. This belongs to `grants-and-programmes`. If the founder arrives here with a grant refusal, do three things today and hand over:

1. Write down the date the decision was delivered and the last day to appeal. The letter says how the days are counted.
2. Read what may be disputed: the score itself, or only errors in procedure.
3. Ask for the full assessment sheet.

General periods from administrative law and programme rules, not reviewed by a lawyer. The decision letter decides: read its notice on remedies.

| Where | Route | Period |
|---|---|---|
| EU, European Innovation Council programmes | Request for review of the evaluation, procedure only, not the experts' judgement | 30 days in the rules read for the cookbook. Confirm in the result letter |
| `pl` | Protest in calls financed from EU cohesion funds | 14 days from notification under the act on the current EU budget period. Confirm in the letter |
| `de` | Objection (Widerspruch) to a formal decision (Bescheid) | generally one month (VwGO § 70); the notice at the end of the letter says which remedy applies |
| `fr` | Request to the body (recours gracieux) or the administrative court | generally two months from notification |
| `nl` | Objection (bezwaar) to an RVO decision | six weeks from the day after the date on the letter |
| `ee` | Challenge (vaie) to an administrative decision | generally 30 days (Administrative Procedure Act § 75) |
| `uk` | Innovate UK | no appeal against the decision or the feedback |
| `other` | Look for the notice on remedies at the end of the letter. If there is none, ask the body in writing the same day | varies |

The EIC Accelerator also limits how many times a company may be rejected before it is barred from applying again under the current programme. Check the count before resubmitting. A lawyer or grant adviser is worth calling on the first day when the error concerns law or procedure, or the amount is large.

## 8. When the answer is not another application

Say this plainly when the evidence points to it:

- **The company can grow without the programme.** Ask what the next three months look like with no outside money. If the list is "talk to customers, ship, sell", do that. It is also the best preparation for any later application.
- **The same reason has come back three times** from different readers. Then the application is not the problem. See `metrics-and-pmf` and the cookbook's [pivot or stop](https://japonics.io/startups/cookbook/pivot-or-stop).
- **Venture capital does not fit the business.** A good small company is not a failed big one. See `fundraising-strategy` for revenue, grants and loans.
- **The founder is applying everywhere.** Ten applications a month is a job with no customers. Pick two programmes that fit and return the time to the product.
- **The founder is not well.** Repeated rejection wears people down. If sleep, mood or health are suffering, say so and point to `founder-wellbeing`. Other founders who have been turned down and carried on are the people who help most here, and a peer group such as a [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle exists for exactly that conversation.
