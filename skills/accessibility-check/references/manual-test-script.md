# Manual test script

Load this in workflow step 5. Seven tests, about forty minutes for three pages. Each test names what to do, what passing looks like and which success criteria it covers. Do them on the pages in scope, starting with the page that has the form.

If you, the agent, can drive a browser, do the tests and write down what you observed. If not, read one test at a time to the founder and record the answers. Never fill in a result nobody observed: write "not tested".

W3C's [Easy Checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) is the model for this kind of first review: quick checks that find the common problems and are not exhaustive.

## Test 1: Keyboard only (10 minutes)

Put the mouse away. Reload the page.

1. Press Tab repeatedly from the top. Can you reach every link, button and field, cookie banner included?
2. Is the first stop a "skip to content" link? (Not a failure by itself at this stage if the navigation is short, but note it.)
3. Does the order follow the page from top to bottom, left to right?
4. Open every menu, accordion, dialog and dropdown with Enter or Space. Close each with Escape. Does focus return to where it was?
5. Complete the main path: fill the form and send it, or go through sign-up, using Tab, Shift+Tab, Enter, Space and arrow keys only.
6. Did you get stuck anywhere with no way out except the mouse?

Pass: everything reachable, order sensible, nothing traps, the main path completes.
Covers: 2.1.1 Keyboard, 2.1.2 No Keyboard Trap, 2.4.1 Bypass Blocks, 2.4.3 Focus Order.
Usual culprits: the cookie banner, a chat widget, a custom dropdown, a date picker, a modal that lets focus wander behind it, clickable `div` elements.

## Test 2: Focus you can see (5 minutes, during test 1)

At every Tab stop: can you tell at a glance where you are?

1. Is there an outline, a ring or a clear change on links, buttons, fields, the logo, the menu items?
2. Is the focused element ever hidden behind a sticky header, a banner or a chat bubble?
3. Is the indicator visible on both light and dark sections?

Pass: always visible, never fully covered.
Covers: 2.4.7 Focus Visible, 2.4.11 Focus Not Obscured (Minimum), 1.4.11 Non-text Contrast for the indicator.
Usual culprit: a stylesheet line that removes outlines for looks.

## Test 3: Zoom and narrow screens (5 minutes)

1. Zoom the browser to 200% (Ctrl or Cmd and plus). Does any text get cut off, overlap or disappear? Can you still reach the menu and the form?
2. Zoom to 400% on a desktop window about 1280 px wide, or open the page on a phone held upright. Is there sideways scrolling for ordinary text? (Wide tables and maps are allowed to scroll.)
3. On a phone, pinch to zoom. Does it work?
4. On a phone, tap the smallest controls with a thumb: the close cross on the banner, icon buttons, links in the footer. Do you hit the wrong one?

Pass: readable and usable at 200%, no sideways scrolling at 400% or 320 px, pinch zoom works, small targets can be hit.
Covers: 1.4.4 Resize Text, 1.4.10 Reflow, 2.5.8 Target Size (Minimum).

## Test 4: Contrast with a checker (5 minutes)

The script only reads colours written in the page itself. Check the rest by hand.

1. List the text colours and their backgrounds: body text, grey secondary text, links, button text on the button colour, placeholder text, text over images, the footer.
2. Put each pair into a contrast checker (WebAIM's is free). Use the browser's colour picker to read the real values.
3. Body text and anything under about 24 px (or 18.5 px bold) needs 4.5:1. Larger text needs 3:1. Field borders, icons that carry meaning and focus rings need 3:1 against their surroundings.
4. Do not round. 4.47:1 fails.

Pass: every pair meets its ratio.
Covers: 1.4.3 Contrast (Minimum), 1.4.11 Non-text Contrast.
Usual culprits: light grey on white, white on a bright brand colour, placeholder text, text on photos.

## Test 5: Forms and errors (10 minutes)

1. Does every field have a visible label that stays when you type?
2. Are required fields marked before you send?
3. Send the form empty. Then send it with a wrong email and a short password. For each error:
   - Is it in text, next to the field, not only a red border?
   - Does it say which field and how to fix it?
   - Is what you typed still there?
   - With the keyboard: does focus move to the first error or to a summary, or are you left at the button with no clue?
4. Does the browser offer to fill in your name and email (autocomplete)?
5. Can you paste into the password and code fields? Does a password manager work?
6. Is there a time limit? Can you extend it?
7. On a purchase: is there a review step before paying, and does the pay button say that you pay?

Pass: labelled, errors in words by the field, input kept, login works with paste.
Covers: 3.3.1 Error Identification, 3.3.2 Labels or Instructions, 3.3.3 Error Suggestion, 3.3.4 Error Prevention, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication (Minimum), 1.3.5 Identify Input Purpose, 2.2.1 Timing Adjustable.
The wording of the messages is the job of `brand-and-interface-copy`. The order button wording is consumer law: `terms-of-service`.

## Test 6: Screen reader smoke test on a phone (10 minutes)

The aim is not to become a screen reader user in ten minutes. It is to hear whether the page says anything sensible.

iPhone: Settings, Accessibility, VoiceOver, on. Swipe right to move to the next item, double-tap to activate. Android: Settings, Accessibility, TalkBack. Same gestures. Learn how to turn it off before you start (ask the phone's voice assistant, or use the accessibility shortcut).

1. Open the page. Swipe right through the first screen. Do you hear the page title, the main heading and the navigation in a sensible order?
2. Do images say something useful, or "image", a file name, or nothing where something was needed?
3. Do buttons say what they do? Listen for "button" with no name.
4. Go to the form. Does each field announce its label? Type something wrong and send. Do you hear the error?
5. Is French or Polish text read with the right pronunciation, or with an English voice mangling it?
6. Open and close the menu and the cookie banner.
7. Hard mode, as the cookbook suggests: send the form with your eyes closed.

Pass: every control has a spoken name, the order makes sense, errors are announced, the language is right.
Covers: 1.1.1, 1.3.1, 2.4.6, 3.1.1, 4.1.2, 4.1.3.

On a desktop, NVDA on Windows is free and VoiceOver is built into macOS. Use them if the founder knows them. Do not let the lack of a desktop screen reader stop the phone test.

## Test 7: Motion, media and colour (5 minutes)

1. Does anything move, scroll or play by itself (carousel, video background, animated counters)? Is there a pause button? Does it stop within five seconds?
2. Does any sound start by itself?
3. Turn on "reduce motion" in the system settings. Do large animations calm down?
4. Does anything flash?
5. Do videos with speech have captions? Read thirty seconds of them: are they right?
6. Is anything shown by colour alone: a red border, a green dot for "available", links that differ from text only by colour?

Pass: movement can be stopped, no sound without asking, captions present and correct, colour backed by text or shape.
Covers: 1.2.2 Captions (Prerecorded), 1.4.1 Use of Color, 1.4.2 Audio Control, 2.2.2 Pause, Stop, Hide, 2.3.1 Three Flashes.
"Reduce motion" support belongs to a AAA criterion (2.3.3). Note it as good practice, not as a failure.

## Recording results

For each test and page: pass, fail or not tested; where exactly; a screenshot or the element's text if it failed. Then answer the cookbook scorecard's ten statements from what you saw and run the tool.

## What this script still misses

Complex widgets (rich text editors, drag-and-drop boards, charts), PDFs and other documents, emails the product sends, native mobile apps, cognitive load and plain language, and how real users of assistive technology experience the product. Say so in `findings.md` under "not tested".
