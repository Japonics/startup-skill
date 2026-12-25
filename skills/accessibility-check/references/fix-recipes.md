# Fix recipes

Load this in workflow step 7. Patterns for the faults that come up most. Adapt names and text to the site's language.

## The one-day plan

The cookbook's order, which matches the ranking rule: colours, keyboard, the form, the phone, images, screen reader. A realistic day for a brochure site with one form:

| Time | Work | Done when |
|---|---|---|
| 1 hour | Darken grey text, fix button and placeholder contrast | every pair passes the checker |
| 1 hour | Restore focus outlines, fix Tab order, make the banner and menu keyboard-usable | test 1 and 2 pass on the main path |
| 2 hours | Labels, required marks, error messages in words, autocomplete | test 5 passes |
| 1 hour | Phone: target sizes, zoom, reflow | test 3 passes |
| 1 hour | Alt text for every image that means something, `alt=""` for decoration, page titles, `lang` | script reports none |
| 1 hour | Screen reader pass over the main path, fix what it reveals | test 6 passes |
| rest | Statement, notes of what remains | files written |

A web app with custom components will not fit in a day. Say so and plan the main path first.

## Markup patterns

Language and title:

```html
<html lang="pl">
<head><title>Cennik: Nazwa produktu</title>
```

A labelled field with an error message that screen readers announce:

```html
<label for="email">Email address</label>
<input id="email" name="email" type="email" autocomplete="email"
       aria-describedby="email-error" aria-invalid="true">
<p id="email-error" role="alert">Enter an address with an @ sign, for example anna@example.com.</p>
```

Remove `aria-invalid` and the message when the field is valid. Mark required fields in the label text ("Email address (required)") and with the `required` attribute.

An icon-only button:

```html
<button type="button" aria-label="Close menu">
  <svg aria-hidden="true" focusable="false" ...></svg>
</button>
```

Images:

```html
<img src="calendar.png" alt="A weekly calendar with three free hours on Wednesday">
<img src="wave.svg" alt="">
```

A link that is only an image needs alt text that names the destination ("Home"), not the picture.

Skip link, first element in the body:

```html
<a class="skip" href="#main">Skip to content</a>
...
<main id="main">
```

```css
.skip { position: absolute; left: -999px; }
.skip:focus { left: 1rem; top: 1rem; background: #fff; padding: .5rem 1rem; }
```

Focus you can see, without the outline on mouse clicks:

```css
:focus-visible { outline: 3px solid #1a4fd6; outline-offset: 2px; }
```

Pick an outline colour with at least 3:1 against the backgrounds it appears on. Never ship `outline: none` without a replacement.

Focus not hidden under a sticky header:

```css
html { scroll-padding-top: 5rem; }  /* the header's height */
```

Zoom allowed:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Target size for small controls:

```css
.icon-button { min-width: 24px; min-height: 24px; padding: 10px; }
```

24 by 24 CSS pixels is the AA minimum. Larger is kinder on phones.

Status message announced without moving focus:

```html
<p role="status">Changes saved.</p>
```

Respect reduced motion:

```css
@media (prefers-reduced-motion: reduce) {
  * { animation: none; transition: none; scroll-behavior: auto; }
}
```

Use real elements. A `div` with a click handler needs a role, a tabindex, key handlers and a name before it equals a `<button>`. Use the button.

## Site builders

In Carrd, Framer and Webflow most of the list is settings, not code: alt text fields on images, heading levels on text blocks, form field labels, the page language in site settings, colours in the style panel. The cookbook's advice before buying a template: go through its preview with the Tab key, it takes two minutes.

What builders often get wrong, to test rather than assume: custom dropdowns and sliders, focus styles removed by the template, animations with no pause, forms whose error messages are colour only, embedded third-party widgets. We did not open the builders' documentation for this skill, so check the current settings names in the builder's help.

WordPress: the theme decides most of it. Check the theme's own accessibility notes and test the live site, not the editor.

## Third-party pieces

The cookie banner, chat widget, booking embed, payment form and video player are part of the page for the person using it. Test them in test 1 and test 6. If one fails, look for the provider's accessibility settings, then for another provider. Say in the statement which third-party parts have known problems.

## When an agency or freelancer builds the site

Put the requirement in the contract before work starts. Clause to adapt and show to a lawyer, from the cookbook:

```text
The site meets WCAG 2.2 level AA for the home page, the contact form and the purchase path.

Before acceptance, the contractor goes through these paths with a keyboard and a screen reader and hands over a list of known gaps.

Accessibility errors found within 90 days of acceptance are fixed like any other defect.
```

Ask for the test notes, not a badge. A scan score is not acceptance evidence.

Japonics builds software for startups, so read this section knowing that. The clause works the same with any contractor.

## Design choices that prevent most findings

- Body text at least 16 px, line height about 1.5, dark text on a light background or the reverse.
- One brand colour checked for contrast against white and against dark text before the logo is final. See `brand-and-interface-copy`.
- Labels above fields. Errors under the field in words.
- No information in colour alone.
- No autoplay.
- Native HTML controls unless there is a strong reason.
