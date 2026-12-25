# Legibility, versions for different readers, and the email

Load this in workflow steps 4, 6 and 7.

## 1. Three rules for every slide

From Kevin Hale's "How to Design a Better Pitch Deck" (Y Combinator, 2015), in our words. He wrote it for Demo Day talks in a large room; the rules carry over to a phone screen, which is a small room.

| Rule | Meaning | Checks |
|---|---|---|
| **Legible** | Readable by someone with poor eyesight at the back | Large type, bold, a plain font, strong contrast. The important text near the top. Do not let a screenshot dictate the text size: redraw it |
| **Simple** | One idea per slide | If a slide makes two points, split it or drop one. Cut nuance and caveats; they belong in the conversation |
| **Obvious** | Understood at a glance | Write the conclusion on the slide. Show the slide to a stranger and ask what it means: if they do not say your point at once, redo it |

Things Hale lists as distractions: too much text, heavy branding on every slide, pictures without captions, animations and transitions, jokes and memes, dense diagrams, video. The slides should not be the memorable part; investors back teams.

Paul Graham's older advice agrees: few words on a slide (he suggests under twenty for a talk), large type, never read from it. Geoff Ralston: build the story first and the slides second; one point per slide; pictures over text.

For a sent deck allow more words, since nobody is speaking: `scripts/deck_check.py` warns above 40 on a slide and above 20 with `--stage`.

## 2. File checks before sending

| Check | Pass when |
|---|---|
| Format | PDF. Not a link that needs a login, not a slide file that reflows |
| Phone | Every slide reads on a phone held upright, without zooming |
| Size | Small enough to open on mobile data; a few megabytes |
| File name | Company, "deck", month and year |
| Dates | Every number carries its month and year |
| Sensitive content | No customer personal data, no contract terms, no names of customers who did not agree, no credentials in screenshots |
| Metadata | Author and comments fields do not carry notes you did not mean to share |
| Links | Each opens in a private browser window |
| Last look | Read only the headings, top to bottom. Do they tell the story? |

Stop polishing after two days. The cookbook's advice: send it to the first three people and learn from what they ask.

## 3. The score

Run the cookbook scorecard on the finished outline, ticking only what is on the slides:

```bash
python3 scripts/cookbook_tool.py run pitch-deck answers=y,p,n,y,y,p,n,y,y,y
```

Ten answers, in the tool's order: first slide says what and for whom; headings alone tell the story; problem has a number or example; product is visible; progress numbers have dates and named metrics; market is customers times price; competition includes what customers use today; one reason per founder; the ask has amount, time and goal; reads on a phone. Score as an outsider would. Fix the weakest points first and report the score with the reasons, not as a grade.

## 4. Versions

One deck does not fit every reader. Change the order, the emphasis and the ask; never change the facts.

| | Accelerator | Business angel | Fund | Grant panel |
|---|---|---|---|---|
| Reads for | The founders, and how fast they move | Whether they believe you and can help | Whether this can become very large | Whether the project meets the call's criteria |
| Lead with | What you do, what you built in how many weeks | The problem you know first-hand and the first proof | Progress and the market step by step | The innovation, the need, the plan and the impact, in the call's own words |
| Market slide | Bottom-up, short | Home market is enough | Home market, then the route to several countries | As the call defines it; jobs, emissions or other impact if asked |
| Team slide | Early in the deck | Why you, and what help you want | Gaps and the first hires | Capacity to deliver: roles, partners, track record |
| Ask | The programme, not a round | A cheque size they can write and one thing you want besides money | Round size, use of funds, the next milestone | The grant amount, co-financing, milestones and deliverables |
| Leave out | Long market analysis | Fund vocabulary | Local detail that does not travel | Sales language; anything outside the eligible project |
| Check first | The programme's own instructions and limits | Whether they invest at your size (and any tax relief conditions: `fundraising-strategy`) | Cheque size and stage | The official template: many calls fix the structure and the page count |

Limits set by a programme change with the call. Read them on its page on the day you make the version, and write the link and the day at the top of the deck outline. What to look for:

- **EIC Accelerator, short application**: a form, a pitch deck and a video in which core team members explain the motivation. Look up the slide limit and file format, the length of the video, how many people may appear and the length of the form on the [EIC page](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en) and in the current work programme. `grants-and-programmes` handles the application.
- **Y Combinator**: written answers and a short founder video. Read the live form before preparing a deck for it (`yc-application`, `founder-video.md`).

For a stage or contest: cut to five to seven slides, raise the type size, and rehearse to the time limit. Ralston's Demo Day guide: say what you do at once, do not spend half the talk on the problem, end by telling the audience the three or four things to remember, one presenter, slow down, face the room.

Language: write the deck in the reader's working language. English across borders; the national language for a local angel network or a national grant, if the call requires it. Do not machine-translate numbers formats: check decimal commas and thousand separators.

## 5. The email the deck travels in

The email is the pitch; the deck is the appendix. Michael Seibel's structure (Y Combinator, 2016 and 2019): what you do, in plain words; the one or two strongest reasons to care; what you want. Readable in under a minute, from a company address with your name, no story of how the idea was born.

Shape:

1. Subject: company name and what it does in six or seven words. No "investment opportunity".
2. The one-liner.
3. The second sentence: proof with a date.
4. Why this reader: one checkable fact about them.
5. The ask: amount and purpose, and one small next step.
6. "Deck attached (10 slides, PDF)." Signature with a way to reach you.

Rules:

- Paul Graham suggests not sending a deck before a meeting, because being asked for one first can signal low interest; he also says to assume anything you send will be passed on. Many European funds and every angel network form ask for a deck up front. Follow the reader's stated process, and send only what you would accept being forwarded.
- Attach the PDF or give one link that opens without a login. If you use a tracked link, say so; do not track people silently.
- One follow-up after about a week with one new fact, a second later, then stop.
- The full outreach method, the investor list and the message builder are in `fundraising-strategy`. This skill writes the deck email only.

Save as `startup/funding/pitch/deck-email.md`.

## 6. Slides as files

The deliverable of this skill is the outline with speaker notes in markdown. If the founder asks for actual slides, use whatever the environment offers (a presentation skill or tool, or plain HTML or PDF), apply the three rules above, and keep the design plain: one typeface, two sizes, dark text on a light ground or the reverse, the heading sentence at the top, one picture or chart. Run `deck_check.py` on the outline first; a pretty slide with a label for a heading is still wrong. Do not add stock photos, invented logos or charts drawn from numbers the founder did not give.
