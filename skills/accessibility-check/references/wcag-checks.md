# WCAG 2.2 AA checks for a startup site

Load this in workflow step 6. WCAG 2.2 is a W3C Recommendation: https://www.w3.org/TR/WCAG22/. Levels: A is the floor, AA is what laws and contracts ask for, AAA is not required as a whole.

## What automation finds and what it does not

WebAIM's yearly study of the home pages of the million most visited sites finds detectable WCAG failures on the large majority of them, and the same six kinds lead the list. For the current shares open https://webaim.org/projects/million/ and name the year of the edition you read.

| Fault, most common first | WCAG | Found by `a11y_check.py` |
|---|---|---|
| Low contrast text | 1.4.3 | only for colours in inline styles and the page's own style block |
| Images without alternative text | 1.1.1 | yes |
| Form inputs without labels | 1.3.1, 3.3.2, 4.1.2 | yes |
| Empty links | 2.4.4 | yes |
| Empty buttons | 4.1.2 | yes |
| Missing document language | 3.1.1 | yes |

The same report warns that no detected errors does not mean a page is accessible. Automated tools see a part of the problems. Keyboard traps, focus that disappears, meaningless alt text, unreadable error messages and broken reading order need a person.

## The checks, in the order a small team should work

Each row: what to check, the success criterion and level, how it is found, the usual fix. "S" means the script reports it, "M" means a manual test from `manual-test-script.md`.

### Perceivable

| Check | Criterion | Found | Usual fix |
|---|---|---|---|
| Informative images have alt text that says what they tell; decorative ones have `alt=""` | 1.1.1 Non-text Content (A) | S for missing, M for meaning | Write the description a colleague would give on the phone. "A weekly calendar with three free hours on Wednesday", not "screenshot" |
| Icon-only buttons and links have a name | 1.1.1, 4.1.2 (A) | S | Visible text, or `aria-label` |
| Videos with speech have captions | 1.2.2 Captions (Prerecorded) (A) | M | Add a captions track or burned-in captions. Check automatic captions by reading them |
| Headings form an outline: one main heading, levels in order | 1.3.1 Info and Relationships (A) | S | Use real heading elements, not bold text |
| Fields are tied to visible labels | 1.3.1 (A), 3.3.2 Labels or Instructions (A) | S | `<label for>` with matching `id`. A placeholder is not a label |
| Fields for name, email, phone, address declare their purpose | 1.3.5 Identify Input Purpose (AA) | S (partly) | `autocomplete="email"` and so on |
| Colour is not the only signal | 1.4.1 Use of Color (A) | M | Add text or an icon to red borders, underline links in text |
| Text contrast at least 4.5:1; large text at least 3:1 | 1.4.3 Contrast (Minimum) (AA) | S (partly), M | Darken text. Large means about 24 px, or about 18.5 px bold. No rounding: 4.47:1 fails. Logos and disabled controls are excepted |
| Borders of fields, icons that carry meaning, focus indicators at least 3:1 against what is next to them | 1.4.11 Non-text Contrast (AA) | M | Darken the border or icon |
| Text can be zoomed to 200% without loss | 1.4.4 Resize Text (AA) | S for blocked zoom, M | Remove `user-scalable=no` and `maximum-scale` below 2; use relative units |
| At 320 px wide (or 400% zoom on desktop) content reflows without sideways scrolling | 1.4.10 Reflow (AA) | M | Responsive layout; no fixed widths |
| Nothing breaks when line height and spacing are increased | 1.4.12 Text Spacing (AA) | M | Avoid fixed-height text boxes |
| Content that appears on hover or focus can be dismissed and stays while pointed at | 1.4.13 Content on Hover or Focus (AA) | M | Tooltips close on Escape and do not vanish when the pointer moves onto them |

### Operable

| Check | Criterion | Found | Usual fix |
|---|---|---|---|
| Everything works with the keyboard alone | 2.1.1 Keyboard (A) | S for `div` with `onclick`, M | Real `<button>` and `<a href>` elements |
| Focus can always leave a component | 2.1.2 No Keyboard Trap (A) | M | Fix dialogs, cookie banners, embedded widgets |
| Anything that moves, blinks or auto-updates for more than five seconds can be paused | 2.2.2 Pause, Stop, Hide (A) | M | Add a pause control or stop the animation |
| Nothing flashes more than three times a second | 2.3.1 Three Flashes or Below Threshold (A) | M | Remove it |
| A way to skip repeated navigation | 2.4.1 Bypass Blocks (A) | M | A "Skip to content" link as the first focusable element, plus landmarks |
| Each page has a title that names it | 2.4.2 Page Titled (A) | S | "Pricing: Product name" |
| Focus order follows the visual order | 2.4.3 Focus Order (A) | S for positive `tabindex`, M | Order the markup; never positive `tabindex` |
| Link text makes sense with its context | 2.4.4 Link Purpose (In Context) (A) | S | "See prices", not "click here" |
| Headings and labels describe their content | 2.4.6 Headings and Labels (AA) | M | Rewrite |
| The focused element is visibly marked | 2.4.7 Focus Visible (AA) | S (weak signal), M | Restore the outline, or style `:focus-visible` |
| The focused element is not hidden by sticky headers, chat widgets or the cookie banner | 2.4.11 Focus Not Obscured (Minimum) (AA), new in 2.2 | M | `scroll-padding`, or make the overlay dismissible first |
| Any dragging has a single-pointer alternative | 2.5.7 Dragging Movements (AA), new in 2.2 | M | Add buttons for reorder, sliders with step buttons |
| Touch and click targets are at least 24 by 24 CSS pixels, or spaced so 24 px circles do not overlap | 2.5.8 Target Size (Minimum) (AA), new in 2.2 | M | Padding on icon buttons and close crosses. Links inside sentences are excepted. Aim higher on phones |
| The visible label is part of the accessible name | 2.5.3 Label in Name (A) | M | Do not give a button showing "Send" an `aria-label` of "Submit form" |

### Understandable

| Check | Criterion | Found | Usual fix |
|---|---|---|---|
| Page language is set | 3.1.1 Language of Page (A) | S | `<html lang="pl">` |
| Passages in another language are marked | 3.1.2 Language of Parts (AA) | M | `lang` on the element |
| Nothing unexpected happens on focus or on input | 3.2.1, 3.2.2 (A) | M | No auto-submit on select change |
| Navigation and names are consistent across pages | 3.2.3, 3.2.4 (AA) | M | Same order, same labels |
| Help (contact link, chat) sits in the same place on every page | 3.2.6 Consistent Help (A), new in 2.2 | M | Keep it in the header or footer everywhere |
| Errors are identified in text and say which field | 3.3.1 Error Identification (A) | M | Message next to the field, not colour alone |
| Errors suggest how to fix them | 3.3.3 Error Suggestion (AA) | M | "A German IBAN has 22 characters, this one has 21". Wording: `brand-and-interface-copy` |
| Legal or financial submissions can be reviewed, corrected or reversed | 3.3.4 Error Prevention (Legal, Financial, Data) (AA) | M | A review step before paying |
| People are not asked to type the same thing twice in one process | 3.3.7 Redundant Entry (A), new in 2.2 | M | Prefill or offer "same as billing address" |
| Login does not depend on memory or puzzles alone | 3.3.8 Accessible Authentication (Minimum) (AA), new in 2.2 | M | Allow paste and password managers, offer a magic link or passkey, avoid puzzle captchas without an alternative |

### Works with assistive technology

| Check | Criterion | Found | Usual fix |
|---|---|---|---|
| Custom controls expose name, role and state | 4.1.2 Name, Role, Value (A) | S for names, M | Prefer native elements. If ARIA is used, test it with a screen reader |
| Status messages (saved, error, items in cart) are announced without moving focus | 4.1.3 Status Messages (AA) | M | `role="status"` or `aria-live="polite"` on the message container |

4.1.1 Parsing was removed in WCAG 2.2. Duplicate ids still matter when a label or an ARIA attribute points to them, which is how the script rates them.

## Ranking rule

1. **Blocks the main path.** Someone cannot send the form, sign up, pay or close the cookie banner. Fix this week.
2. **Makes the main path hard.** Low contrast on body text, missing focus indicator, vague errors.
3. **Elsewhere on the site.** Same faults on pages off the main path.
4. **Polish.** Heading level skips, missing autocomplete.

Within a rank, order by effort: minutes first.

## How to write one finding

```text
F3  Email field has no label (high)
Where: /signup, the first field
Who it stops: screen reader users hear "edit text" with no name; everyone loses the hint once they type
WCAG: 3.3.2 Labels or Instructions (A), 4.1.2 Name, Role, Value (A)
Found by: script, confirmed with VoiceOver
Fix: add <label for="email">Email address</label> above the field and id="email" on the input. Keep the placeholder as an example only.
Effort: 10 minutes in the form settings
```

## Things not to recommend

- **Overlay widgets** that promise accessibility by adding a script and a toolbar. They do not change missing labels or keyboard traps in the page's own code. Fix the source. This is the cookbook's position and ours.
- **ARIA as a first resort.** A wrong `role` is worse than none. Native HTML elements come with keyboard behaviour and names.
- **A separate "accessible version"** of the site. It falls out of date and tells some customers they belong elsewhere.
- **Declaring conformance** from an automated score.
