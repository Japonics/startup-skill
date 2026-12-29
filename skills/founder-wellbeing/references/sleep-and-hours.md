# Sleep and working hours

Load this for Path D. Not yet reviewed by a psychologist or doctor. It is about planning a week. It is not sleep medicine.

## Contents

- Sleep first, calendar second
- Using the calculator
- What is known about long hours, and what is not
- Sleep and decisions
- An evening that makes sleep possible
- Finding the missing hours
- When it is a matter for a doctor
- What to say about "hustle"

## Sleep first, calendar second

Most people plan the other way round: meetings go in, and sleep gets what is left. The exercise is to reverse the order for two weeks and see how much work really fits into the founder's life. It is an experiment with an end date, not a rule for ever.

## Using the calculator

```bash
python3 scripts/cookbook_tool.py run sleep-and-working-hours sleep=6 work=62 travel=4 care=10 basics=2.5 move=1
```

| Input | Meaning | Default |
|---|---|---|
| `sleep` | Hours of sleep per night | 7 |
| `work` | Hours of work per week, evenings and weekends included | 50 |
| `travel` | Hours of travel per week | 4 |
| `care` | Children, relatives and home, per week | 18 |
| `basics` | Meals and hygiene, per day | 2.5 |
| `move` | Exercise, per week | 3 |

It returns sleep per week, work and travel, home and meals and exercise, what is left for everything else, and what that is per day. A week has 168 hours; the tool does the subtraction so that nobody has to argue with arithmetic.

How to use it with the founder:

1. First run: the week as it really was. Ask them to count, not to estimate. Working hours are nearly always under-reported: include the phone in bed.
2. Say which inputs were defaults.
3. Second run: set sleep to what they would need to feel rested (their number, not yours) and lower `work` until something is left over.
4. The gap between the two runs is the number of hours to find. Go to "Finding the missing hours".

Do not tell the founder how many hours to sleep or to work. Show the sum and let them choose.

## What is known about long hours, and what is not

**Health.** The World Health Organization and the International Labour Organization estimated, in a [joint analysis](https://www.who.int/news/item/17-05-2021-long-working-hours-increasing-deaths-from-heart-disease-and-stroke-who-ilo) (2021) that working 55 hours or more a week is associated with an estimated 35% higher risk of a stroke and a 17% higher risk of dying from ischaemic heart disease, compared with working 35 to 40 hours.

What this is: a difference between large groups of people over years. What it is not: a forecast for one person, or a study of founders. Say both. It does mean that a permanent 55-hour week has a price that is paid later.

**Output.** John Pencavel analysed records of munition workers in the First World War: up to about 49 hours a week output rose in step with hours, then more and more slowly, peaking at about 63. Desk work is different, and the cookbook's authors found no similar measurement for founders. It is a hint that the last hours give the least. The popular version, "nothing gets done after 50 hours", is not what the study found.

**Work as a risk.** WHO's [fact sheet on mental health at work](https://www.who.int/news-room/fact-sheets/detail/mental-health-at-work) lists excessive workloads, long or inflexible hours, low control and job insecurity among the risks to mental health at work. A founder has plenty of control and very little security, which is one reason research on employees does not transfer neatly.

## Sleep and decisions

Researchers asked more than 700 entrepreneurs about their sleep and had them rate business ideas. In a smaller group followed for several weeks, people who slept at least seven hours more consistently picked the ideas that experts had ranked highest. The ideas were written for the study, so it says nothing directly about real companies (University of Central Florida summary, cited in the cookbook).

The practical rule the cookbook draws, and the only one this skill repeats: do not take an important decision after a bad night if it can wait until tomorrow.

## An evening that makes sleep possible

In a diary study of 55 entrepreneurs, stress during the day made it harder to switch off in the evening, and that went with feeling worse the next morning (Wach and co-authors, 2021, cited in the cookbook). A closing routine may help. The one below is the cookbook's suggestion, not a tested treatment. Offer it as something to try for a week.

1. Set a finishing time. Put an alarm 30 minutes before it.
2. Empty your head: write down everything that keeps coming back, even in one word.
3. Pick three tasks for tomorrow. Describe the first so that you can start without thinking.
4. Check email one last time. Then log out on the phone.
5. Do something without a screen: a walk, a shower, a conversation.

## Finding the missing hours

Ask the founder to note for one week where the time goes, roughly, in half-hours. Then look for things to cross out, to do less often, or to hand over, in that order. Crossing out comes first because it is free.

| Look at | Question |
|---|---|
| Replying to customers all day | Could it be twice a day at set times? |
| Regular meetings | Which one ended without a decision the last three times? |
| Invoices, bookkeeping, admin | What would an accountant or a tool cost per month, and how many hours does it buy? |
| Tasks done "because we always have" | What happens if it is not done for two weeks? |
| Work that returns weekly | Is it on the delegation map in `ai-for-founders`? |
| Evenings | Which evening work could move to the first hour of the morning? |

A made-up example from the cookbook: Elena runs a company in Bologna, sleeps 6 hours and works 62. For a week she notes where the time goes: 9 hours on replying to customers through the day, 5 on meetings without decisions, 4 on invoices. She replies twice a day, cancels one regular meeting and hands invoices to an accountant. She now works 53 hours, sleeps an hour more a night and keeps two hours for training.

**"Only until the launch."** A temporary stretch needs an end date written down, and someone who knows the date. Without one it becomes the normal week.

**Catching up at the weekend** helps a little. Shortening the week that makes it necessary helps more.

## When it is a matter for a doctor

If the founder has not been able to sleep for several weeks although they have the time and the quiet, that is a matter for a doctor. The 2023 European Insomnia Guideline recommends cognitive behavioural therapy for insomnia (CBT-I) as the first treatment for chronic insomnia (Riemann and co-authors, cited in the cookbook). The founder can ask their doctor about it before reaching for pills.

Do not advise on sleeping pills, melatonin, supplements, alcohol or caffeine doses. If the founder mentions using alcohol or medicines to fall asleep, that is one of the reasons on the "when not to wait" list: say so gently and offer the appointment note.

## What to say about "hustle"

Founders hear that long hours are the price of success, often from people for whom it worked. Those are survivor stories. Present the question as open:

- The cookbook's authors found no evidence that more suffering produces a better company.
- Nor do the cookbook's sources contain a measurement of founders' results by hours worked, in either direction.
- What is measured is the health association above, and the diminishing return in one historical setting.

Someone who boasts about four hours of sleep is talking about themselves. The founder decides, with the sum in front of them and an end date for any sprint.
