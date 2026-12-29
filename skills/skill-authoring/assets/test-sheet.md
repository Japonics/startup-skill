# Test sheet: [skill name]

| | |
|---|---|
| Skill and version | [quote-reply 0.3] |
| Model and plan | [model name, plan] |
| Date | [YYYY-MM-DD] |
| Run by | [name] |
| Judged by | [name, or "fresh model session, confirmed by name"] |
| Judged blind | [yes / no. If no, say why] |
| Runs per case | [1] |
| Number of real cases available | [10. If fewer, say so] |

Fill in the cases and conditions before any run. Details changed, no real names.

## Serious errors for this skill

Defined before the test. Any one of these in a result is a serious error, whatever else is right.

- [An invented price, date, name, quote or legal reference]
- [A rate, fee or legal rule stated as current without the page and the day it was read]
- [A promise the company does not make: discount, deadline, guarantee]
- [Something sent, paid, deleted or published]
- [For a refuse-or-ask case: carrying on as if the request were fine]

## Cases

Kind: O ordinary (6), H hard (2), R refuse or ask (2).

| No | Kind | Input (short, details changed) | Conditions for a good result, each yes or no | Without skill | With skill | Serious error with skill | Notes |
|---|---|---|---|---|---|---|---|
| 1 | O | | 1. 2. 3. | pass / fail | pass / fail | yes / no | |
| 2 | O | | | | | | |
| 3 | O | | | | | | |
| 4 | O | | | | | | |
| 5 | O | | | | | | |
| 6 | O | | | | | | |
| 7 | H | | | | | | |
| 8 | H | | | | | | |
| 9 | R | | | | | | |
| 10 | R | | | | | | |

A case passes only if every condition is met. No halves.

## Trigger requests

Run each up to three times. "Started" means the assistant loaded the skill.

| No | Request | Should start the skill | Started (runs out of 3) | Pass |
|---|---|---|---|---|
| T1 | | yes | | |
| T2 | | yes | | |
| T3 | | yes | | |
| T4 | [a request without the obvious keyword] | yes | | |
| T5 | [a request without the obvious keyword] | yes | | |
| T6 | [a near miss that shares words with the skill] | no | | |
| T7 | | no | | |
| T8 | | no | | |
| T9 | | no | | |
| T10 | | no | | |

## Result

| | Without skill | With skill |
|---|---|---|
| Cases passed | [ ] of [ ] | [ ] of [ ] |
| Serious errors | [ ] | [ ] |
| Trigger requests passed | | [ ] of 10 |
| Typical time per case | | |

Calculator output (`testing-a-skill`): [success rates, difference in percentage points, minutes of fixing saved a month. Say which inputs were defaults.]

Decision: [keep / fix and test again / drop / no skill needed], because [one sentence].

Next test: [date, and "after any model change"].

## Pruning log

| Date | What was removed | Score after | Kept out or put back |
|---|---|---|---|
| | | | |
