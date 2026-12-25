# The self-serve first run

Load this at step 5. The texts are in `assets/first-run-texts.md`. Voice, labels and error messages follow `brand-and-interface-copy`; checkboxes and consents follow `consent-and-forms`; screens have to work with a keyboard and a screen reader (`accessibility-check`).

## 1. The order

1. **Ask for as little as possible.** E-mail and a way to sign in. Every other field needs a reason the customer would accept. Postpone the rest until it is used.
2. **One question that changes something.** "What do you want to do first?" with three answers, each leading to a different start. If the answers lead nowhere different, leave the question out: it is a survey, and it needs a purpose in the privacy policy.
3. **Straight to the work.** The first screen after sign-up is the first step towards first value, not a dashboard full of zeros.
4. **An empty state that says what to do.** What will be here, why it is worth it, one button. An example they can open and delete, marked as an example.
5. **First value, and say so.** One calm sentence that names the result: "Invoice 2027-014 is with Anna Nowak. We will tell you when it is paid."
6. **The next step that makes it a habit.** One, tied to their week: a repeat, a reminder, a colleague.
7. **A person within reach.** On each step of the first run, a visible way to write to somebody who answers, with the hours.

## 2. Patterns

| Do | Not |
|---|---|
| A checklist of three to five real steps, the first already done by signing up | A progress bar at 20% that counts "watch our video" |
| Help at the point of need, next to the field | A tour of nine bubbles over a screen the person has not used |
| Defaults that work for most, shown and changeable | A settings page before the first result |
| Let people skip, and return to the same place | A wall that hides the product until the profile is complete |
| Save what was typed when something fails | "Session expired" and an empty form |
| Ask for a permission (notifications, contacts, microphone) when the feature needs it, with the reason | All permissions at the first start |
| Ask to invite a colleague after first value | Upload the address book, or send invitations nobody confirmed |

An invitation is sent to someone who gave you nothing. Let the user type the address, show the message before it goes out, send it once in the user's name, put no advertising in it, and do not add the address to any list.

## 3. Honest by design

The first run is where pressure creeps in. Not acceptable: a trial that needs a card without saying above the button what will be charged and when; a ticked box; a close button that cannot be found; "No thanks, I like losing money" as the way to refuse; a counter that is not real; an upgrade screen in front of something the customer already paid for. Consumers are protected against practices that mislead or press them (Directive 2005/29/EC, Art. 5 to 9). The way out during a trial is as visible as the way in: `references/cancellation-and-win-back.md`.

## 4. Test it

Give the product to three people from the target group who have not seen it. One sentence of instruction: "You want to [job]. Please start." Do not help for ten minutes. Note the time to first value, the first hesitation and what they expected there. Repeat after each change. Do it once on a phone with a slow connection, and once with a wrong file, a mistyped address and an expired link: the first run fails there more often than on the happy path.

Then compare the new customers with those before, using `scripts/activation.py` on two periods. With small numbers the count and what people said count for more than the percentage.
