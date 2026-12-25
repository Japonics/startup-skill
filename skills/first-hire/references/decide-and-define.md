# Whether to hire, and what the role is

Load this in workflow steps 1 and 2.

## 1. What Y Combinator's circle says, and what changes in Europe

These are views from people who have watched many startups, mostly in the United States. Present them as views.

| Source | The idea, in our words | What changes in Europe |
|---|---|---|
| Paul Graham, "Default Alive or Default Dead?" (October 2015) | Ask whether the company reaches profitability on the money it has, at current costs and growth. Hiring too fast is, in his words, "by far the biggest killer of startups that raise money"; more people often hide the fact that the product is not yet good enough. He notes Airbnb waited four months after Y Combinator before its first hire. | A wrong hire costs more to undo here. Most European countries require notice, a reason, a set form and sometimes severance; the United States mostly does not. So the case for hiring late is stronger in Europe, and the trial period matters more. |
| Harj Taggar, "How to Hire Your First Engineer" (Y Combinator, 21 August 2018) | Write down what a good hire is before looking, with technical and non-technical criteria, and score everyone against them. For the first three hires use personal networks: list the best people you know, meet them, ask whom they would hire. Expect to spend a third of your time on it. Job boards bring volume, recruiters and agencies rarely work for a first hire. He ran a hiring marketplace and says so. | Networks are smaller and national. Contacting a stranger by email about a job is still a message to a private person: keep it individual and relevant, and tell them where you found their address. Agencies' fees and his dollar figures do not carry over. |
| Max Hodak, Startup School 2026 | One fixed process followed every time; many people's judgment averaged; every few weeks ask whether the team would vote to hire this person again. | The re-vote is a private question for the founder, not a poll about a colleague. Collecting colleagues' ratings of a named person is processing of employee data and, in some countries, a matter for employee representatives. |
| Max Junestrand, Startup School 2026 | Hire for the speed of learning, not for famous names on a CV. | Carries over as it is. |

The cookbook adds research: Paul Sackett and colleagues compared selection methods and structured interviews came out best, meaning the same questions and the same scoring for everyone. Even those are often wrong, so add a sample of real work.

## 2. Four checks before the ad

| Check | Pass | If it fails |
|---|---|---|
| The work comes back every week and the founder knows how to do it | The founder can describe a good result and has done the work | Do it yourself for a month first; you cannot manage what you cannot describe |
| The cause cannot be removed | Two weeks of logging show the work is not produced by a fixable fault | Fix the cause. Made-up example: a two-person company drowning in tickets logs them for two weeks, finds half are about logging in, fixes the login screen, and needs a half-time person for the rest |
| It is a job, not a project or a chore | Continuous, needs judgment, needs to be inside the team | One-off project: contract it out with a defined result. Simple repetitive work: try AI first (`ai-for-founders`) |
| The runway holds | With the full twelve-month cost the company still has the months it needs to reach its next proof point | Do not hire. Say what revenue or funding would change the answer (`runway-and-unit-economics`) |

Bad reasons to hire, to name when you hear them: an investor expects a bigger team; a competitor is hiring; the founder dislikes the work but cannot describe it; "someone who does everything".

## 3. The role sheet

Fill in `assets/role-sheet.md`. Rules:

- **Result after three months:** one sentence that two people would judge the same way. "Customers get a first answer within four working hours" passes. "Takes ownership of support" does not.
- **Every week:** three recurring pieces of work.
- **Needed on day one:** only what cannot be learned in the first months. Everything else goes under "will learn with us". Long requirement lists shrink the pool and invite bias.
- **Decides alone:** what the person may decide without asking, including a spending limit (`company-operating-system`).
- **Pay range and contract:** a real range. See `hiring-law-by-country.md` on pay transparency.
- **Place and hours:** where, and the shared hours.
- **Work sample:** the task, the time (two hours at most) and what it pays.

"A good fit" is not a criterion. Write the behaviour meant ("says so the same day when something will be late"). Unnamed fit becomes a way to hire copies of the founder, and it is how discrimination enters without anyone intending it.

## 4. The ad

```bash
python3 scripts/cookbook_tool.py run first-hire role="..." company="..." result="..." tasks="..." must="..." pay="..." place="..." test="..."
```

The tool's template states the three selection steps and promises a reply to every candidate. Keep both. If a field cannot be filled, it is too early to hire.

Wording checks before publishing: a job title that does not imply a sex or an age ("young team", "native speaker" where "fluent" is what the job needs); no requirement that is not on the role sheet; the pay range present.

## 5. Common mistakes

- **Hiring a copy of yourself.** The conversation is pleasant and the gaps stay the same.
- **Hiring ahead of the work.** The person arrives and there is nothing defined to do.
- **A senior title to make up for low pay.** It has to be taken back later.
- **A contractor because it is cheaper.** If it is a job in practice, the risk stays with the company (`contractor-or-employee.md`).
- **Skipping the runway check because the round "will close soon".** Graham's point: count on the money you have.
