# Running the bet: thresholds, rhythm, numbers, verdict

Knowledge checked on 2026-12-24. Load this in workflow steps 4 to 7.

## 1. Why the thresholds are written first

A threshold set after the result adapts itself to the result. The founder who sees three enquiries at day 60 will find a reason why three is good. Written on day one, the same three is a fact to act on. This is the single most useful discipline in the skill; do not let the bet start without it.

## 2. Setting thresholds from the founder's own numbers

Work backwards from what the channel must deliver to be worth keeping.

1. **What a customer leaves per month** (price minus the cost of serving them). From `startup/pricing/` or ask.
2. **What the quarter costs.** Money plus hours times 13 weeks times an hourly rate. If the founder has no rate, use what it would cost to hire someone to do this work, and mark it as an assumption. The cookbook calculator defaults to €30.
3. **Customers needed for the cost to pay back within a year.** Quarter cost divided by (monthly margin times 12), rounded up. The one-year limit is the cookbook's rough guide.
4. **Enquiries needed.** Customers needed divided by the share of enquiries that become customers. Use the founder's own history. If there is none, assume one in four and mark it.
5. **Spread over the quarter.** The first month is for finding out whether anyone suitable responds, so its threshold is low. A workable split of the enquiry total: about 15% by day 30, 45% by day 60, 100% by day 90.

Worked example (made up). A two-person company in Lyon serves clinics. Margin per customer €70 a month. Plan: €500 and five hours a week at €30. Quarter cost: 500 + 5 × 13 × 30 = €2,450. Pay back within a year needs 2,450 ÷ (70 × 12) = 2.9, so 3 customers; the founders set 6 to leave room. With one enquiry in four converting, 6 customers need 24 enquiries. Thresholds: 4 enquiries by day 30, 11 by day 60, 24 by day 90, and 6 paying customers by day 90.

If the arithmetic shows the channel cannot pay back even at the best plausible result, say so before the quarter starts. That is a finding, not a failure.

## 3. The stop rule

Write it as one sentence with a number, a date and the action: "Fewer than 4 enquiries from clinic owners by 31 March: we stop this channel and test the runner-up." Also write the one early exit: "If by week 3 we find that clinic owners are not present in this channel at all, we stop at once."

What does not trigger a stop: silence in weeks one to three, a bad week, a competitor's announcement, boredom.

## 4. The weekly rhythm

| Period | Work | What to read |
|---|---|---|
| Days 1 to 30 | Four attempts, each with a different topic, offer or audience slice | Does anyone suitable respond, and to which attempt |
| Days 31 to 60 | Repeat what drew a response and do it twice as well; drop the rest | Enquiries above the first month |
| Days 61 to 90 | Hold the pace; write the process down so someone else could run it | Cost per customer, and how many hours could be handed over |

Each week, one fixed slot of 20 minutes:

1. Fill in the log: hours, money, attempts, enquiries from the right people, new paying customers, one note.
2. Ask every new enquiry and customer "how did you find us?" and record the answer in their own words. This is often more accurate than analytics, which lose people who block tracking or switch devices.
3. Decide one thing to change next week, at most. Changing three things makes the week unreadable.

"Enquiry from the right people" needs a definition in the bet: who counts (for example, an owner or manager of a clinic with two to ten staff, in the target country) and what counts (a reply, a call booked, a form filled; not a like, not a follow).

## 5. Decision rules at day 30 and day 60

| Situation | What it means | Action |
|---|---|---|
| At or above the threshold | The channel responds | Continue; double the attempt that worked |
| Below, but the right people responded to one attempt | The channel may work, the message does not yet | Continue; rewrite the offer with `positioning`; keep the threshold |
| Below, and only the wrong people responded | Audience mismatch inside the channel | One more month with a narrower target; if unchanged at day 60, stop |
| Nothing, and the customers are not there | Wrong channel | Stop now; record why; test the runner-up |
| Enquiries arrive but nobody buys | The problem is after the channel | Stop spending on reach; look at the offer, the price, the sales conversation (`pricing`, `first-customers`) |
| Customers arrive and leave within a month | A leaky product | Pause the channel; go to `metrics-and-pmf` |

Do not lower a threshold during the run. If the founder wants to, record the request and the reason in `startup/decisions.md` and keep the original number next to the new one.

## 6. The verdict at day 90

Run the calculator with the real quarter:

```bash
python3 scripts/cookbook_tool.py run one-marketing-channel money=<spent> hours=<per week> rate=<per hour> enquiries=<total> customers=<total> margin=<per month>
```

Read three numbers: cost per customer with time included, the share of enquiries that became customers, and months until the cost pays back. In the cookbook's made-up example the cost per customer looked like under €85 on money alone and about €410 with time; the decision changes with the second number.

Then write the verdict, first line first:

- **Keep and hand over.** Pay back within a year, at least five customers, and the process is written down. Next: see how many hours someone else can take without losing enquiries. Only now consider a second channel.
- **Keep and fix one thing.** The channel brings the right people but too few or too slowly. Name the one fix and give it one more month with a new written threshold.
- **Stop.** State what was learned about where customers are and are not. Start the runner-up's 90 days, or return to `first-customers` if no candidate is left.

A quarter with fewer than five customers is too small a sample to calculate from; say so and judge on what the conversations showed.

## 7. Reading the log with the script

`scripts/channel_log.py` reads `weekly-log.csv` and prints cumulative enquiries and customers against the thresholds, the full cost so far, and which rule from section 5 applies. It reads a local file and sends nothing anywhere.

```bash
python3 scripts/channel_log.py startup/marketing/weekly-log.csv --day30 4 --day60 11 --day90 24 --rate 30 --margin 70
```

CSV columns: `week,date,hours,money,attempts,enquiries,customers,note`. One row per week. Dates as YYYY-MM-DD. The script does not judge whether enquiries came from the right people; the founder does that when filling in the row.

## 8. Common mistakes

- **Switching after three weeks.** The first month is for learning which attempt draws a response.
- **Counting likes.** Enquiries and customers decide. The rest is weather.
- **Leaving the founder's time out.** The channel then looks five times cheaper than it is.
- **No definition of "the right people".** Then every student and competitor who writes in counts as progress.
- **Changing three things in one week.** Nobody can tell which change mattered.
- **Adding a second channel at the first good week.** Wait until the first runs without daily attention.
