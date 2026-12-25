# A skill, a saved prompt, or neither

Load this at Step 1. It decides whether to write anything at all.

## Three levels

| Level | What it is | Enough when | Cost to keep |
|---|---|---|---|
| Saved prompt | A paragraph the founder pastes each time | The task comes up less than weekly, or one person does it | Nothing. It lives in a notes file |
| Skill | A folder with `SKILL.md` that the assistant loads when the task appears | The task returns weekly or more, the same corrections repeat, more than one person does it | A test every quarter and after each model change |
| Agent with a skill | The assistant finds the input and runs the skill by itself | The skill has passed its test for a month and a mistake is cheap and visible | Spending limit, logs, a person approving anything that leaves the company |

Move down one row only when the row above works. A skill written for a task that changes every week is rewritten every week.

## Decision rules

Write a **skill** when all four hold:

1. The founder has done the task by hand, with AI in an ordinary chat, at least three times and was satisfied with the corrected result.
2. The corrections repeat. If every case needs a different correction, the founder is still learning the task.
3. The result can be checked faster than it can be produced. If the founder cannot tell a good result from a bad one, they need to learn to judge first.
4. A wrong result is seen by a person before it has an effect.

Give a **saved prompt** when the task is rare or personal. Use this outline, in the founder's own words. It is the cookbook's delegation outline:

```text
Goal: why I am doing this and who will read it.
Data: the text or figures to use. Do not use other sources without marking them.
Result: length, format, language, an example of a good answer.
Limits: what must not be changed, promised or guessed.
If something is missing: list your questions instead of inventing an answer.
Done when: the condition that tells me the result is good.
```

Say **not for AI** when the task is a decision the founder signs for: a price, a hire, a dismissal, the final wording of a contract, a reply to an angry customer, a statement to an authority. A skill may prepare the material for such a decision. It does not make it.

## Signs a founder wants a skill for the wrong reason

- "So I never have to think about it again." A skill needs an owner and a test date.
- "Because everyone has dozens." Each installed skill adds its description to every conversation. Unused ones cost attention and widen what can go wrong.
- "To make the assistant smarter in general." Skills hold procedures and facts for one task. General quality comes from the model.
- "To talk to customers for me." See `ai-for-founders`: customer conversations and promises stay with a person, and EU transparency rules require that people are told when they are dealing with an AI system unless it is obvious (Regulation (EU) 2024/1689, Art. 50). Send that question to `ai-act-check`.

## Good first skills for a small company

These are suggestions, not a catalogue. Pick the one the founder dislikes most and does every week. Garry Tan of Y Combinator gives the same advice in his Startup School 2026 talk; it is his view, from someone who also promotes his own agent tools.

| Skill | Input | Output | The line it must not cross |
|---|---|---|---|
| Support reply | The customer's message, the product notes | A draft reply | No refund, discount or deadline promised; complaints go to a person |
| Quote or proposal | Notes from the call, the price list file | A draft proposal | Every price comes from the dated price list; nothing is sent |
| Invoice checker | An invoice as text, the order | A list of mismatches | It flags, it does not approve or pay; totals are computed by a script |
| Call summary | Notes or a transcript, made with the other person's knowledge | Facts, quotes, one next step with a date | No needs the customer did not state |
| Weekly update | The week's notes and numbers | A draft update | Numbers copied from the source sheet, never recalculated in prose |

## Europe: what changes

The skill format is the same everywhere. What differs is the content worth putting in a skill.

- **Local facts are the reason to write one.** A model usually knows general business advice. It is much less reliable on your country's invoice fields, complaint deadlines, forms of address and your own price list. That is the content a skill should carry, in a dated file. This is the working assumption behind this collection, and the baseline run in Step 3 tests it for each skill.
- **Language.** Write the skill in the language the output is in, or state the output language as a rule. Test cases must be in that language: a skill tested in English and used in Polish or German has not been tested.
- **Personal data.** A skill that reads customer messages processes personal data. The rules on which plan and which agreement are in `ai-for-founders`. The skill file itself must contain no personal data: Anthropic's documentation says skill definitions are kept under its standard retention policy and are not covered by zero data retention arrangements (confirm on the current page).
