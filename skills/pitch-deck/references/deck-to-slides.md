# From the outline to slides

Load this in workflow step 9, when the founder asks for slides or a file. The Markdown outline is the source. Everything else is made from it, in the format asked for, and thrown away and made again when a fact changes.

Contents: 1. The two versions. 2. What goes on a slide. 3. HTML and PDF. 4. Another format. 5. Before it leaves.

## 1. The two versions

| | Sent | Presented |
|---|---|---|
| For | reading alone, on a phone | while the founder talks |
| Takes from the outline | heading, "On the slide", "Only when sent", Evidence as a small source line | heading, "On the slide" |
| Words | about 75 for a slide | about 30 |
| Speaker notes | never in the file | on a separate page for the speaker |

Facts are the same in both, because both come from one outline.

## 2. What goes on a slide

- One idea: the heading sentence at the top, then one picture, chart or table, or up to three points.
- One typeface, one accent colour with readable contrast, the same margins everywhere. No stock photos, no invented logos.
- A chart shows only figures from the outline, starts at zero for bars, and names the metric, the unit and the period. A forecast looks different from the past (dashed or lighter), is called a plan and has its assumptions next to it. Keep the bad month in.
- A market table multiplies and adds up. Uses of funds add up to the ask. Recalculate both.
- A picture of the product has a caption that says whether it is live or a design. Invented data in it is called invented.
- A customer's name, logo or a person's photo appears only with a recorded permission in the table at the top of the outline. Otherwise use the other wording, also in drafts.
- Company name, page number and the confidentiality line in the footer (`europe-and-law.md` section 5).

## 3. HTML and PDF

Make one HTML file with no external scripts, fonts or pictures: put images in as data URIs, so that it opens without a network and tells nobody who opened it.

- One `<section>` for each slide in the ratio 16:9, for example 1280 by 720 CSS pixels, with `overflow: hidden`.
- For the PDF: `@page { size: 1280px 720px; margin: 0 }`, `break-after: page` on each section, `print-color-adjust: exact`. Then print with a browser: `chromium --headless --no-pdf-header-footer --print-to-pdf=deck-send.pdf deck-send.html`.
- Text stays text, so that it can be searched and read aloud. Pictures have an `alt` text. Set the `lang` attribute.
- Nothing smaller than about 16 px in the sent version and 28 px in the presented one.

If only the text is needed for comments, `python3 scripts/document.py` in a neighbouring skill such as `b2b-contracts` turns a Markdown file into a plain PDF. It makes pages, not slides.

## 4. Another format

Use what the founder names: an online slide tool, a slide file for an office program, a form with fields. Use the tools you have and keep to sections 1 and 2. Correct facts in the outline first, layout in the slides, in this order: a change made only in the slides is lost the next time. If a programme prescribes a template, use theirs.

## 5. Before it leaves

- Look at every page as a picture. Does text run out of its box, is a word cut, can the smallest line be read on a phone?
- Compare each figure with the outline.
- Search the sent file for the speaker notes and for names without a permission. Neither may be there, also not in hidden text or file properties.
- Go through section 4 of `europe-and-law.md`.
