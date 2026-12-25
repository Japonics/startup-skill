# The one sentence

Load this in workflow step 1. Everything else in the deck hangs on this sentence: it is the title slide, the first line of the email and the second sentence of the video. Examples marked "made up" are invented for illustration.

## What it has to do

A stranger reads it once and can say back what the company makes, for whom, and what problem it removes. Kevin Hale of Y Combinator calls this making the idea legible: understandable by people who know nothing about the business. His test is whether the reader could reproduce the company from the sentence. If ten people would build ten different products from it, it is not a description yet. ("How to Pitch Your Startup", Startup School talk.)

The sentence does not have to impress. Michael Seibel's version of the rule: say what you do in the simplest terms, without setting up the problem first, so the listener becomes curious enough to ask the next question. ("How to pitch your company", 2016.)

## Build it from three nouns

Hale's method, in our words: find the three nouns and add as little as possible.

| Noun | Question | Made-up example |
|---|---|---|
| The thing | What are you making? A noun a person can picture | an app that messages the waiting list |
| The customer | Who uses or pays for it? | physiotherapy clinics |
| The problem | What goes wrong for them without it? | cancelled visits that stay empty |

Pattern: **(Company) is (the thing) that (does what) for (customer)**, or **(Company) helps (customer) (get result) by (the thing)**.

Made up: "Kalendo fills cancelled visits in physiotherapy clinics by offering the slot to the next patients on the waiting list."

Then cut. Every adjective and adverb has to earn its place. Technology words (AI, blockchain, IoT) describe how, and Hale's rule is to lead with what, not why or how.

## What makes a sentence fail

Hale's list of what muddies a description, with our examples (all made up):

| Fault | Example | Repair |
|---|---|---|
| Abstract nouns | "We transform the relationship between people and information" | Name the thing: "a search box that answers questions from your company's documents" |
| Jargon | "An omnichannel CDP for mid-market D2C" | Words the customer's neighbour knows |
| Preamble | "In a world where clinics struggle with..." | Start with the company name and the verb |
| Empty praise | "innovative", "next-generation", "world-class" | Delete; nothing is lost |
| Several ideas braided together | "A marketplace and a CRM and a payments tool for..." | One idea. The rest is for the meeting |
| Defence in advance | "Unlike other tools which..., and even though..." | Say what you do; objections come later |
| Mission instead of product | "Sharing knowledge about data science" | What would a customer click on? |
| Odd capitals | "A Decision Support System" | Ordinary sentence case |

`scripts/deck_check.py` flags the commonest empty words in the outline.

## "X for Y"

Comparing to a known company saves words: it borrows a business model and a behaviour. Hale's three conditions for using it:

1. X is a household name that everyone agrees is a success.
2. It is clear why Y wants what X does.
3. Y is a large market in its own right.

European caution: a US household name may mean little to a regional grant panel or a local angel, and a comparison to a company the reader dislikes backfires. If any condition fails, describe the product directly. Paul Graham's older advice points the same way: begin with a narrow, concrete description and widen it later; a broad one sounds like nothing.

## Two tests

1. **The email test** (Seibel). Write two sentences about the company and send them to a clever friend outside the field. Ask them to tell you what the company does in their own words. If they ask a clarifying question first, rewrite. Email matters because you cannot add explanations.
2. **The five-second test** (the cookbook's scorecard). Show the title slide for five seconds to someone outside the field and take it away. Ask what the company does and for whom.

As an agent you cannot run these for the founder. Give them the two sentences and the instruction, and record the answers when they come back. You can run a weaker version yourself: restate the sentence without looking at the brief and list every question you would have to ask. Each question is a missing noun.

## The second sentence

The second sentence carries the single strongest reason to keep reading. Seibel's list of what counts: it has launched, it is growing, the market, who the founders are, an insight others lack. Pick one, with a number and a date.

Made up: "Four clinics pay us, and in November 2026 they recovered 38 visits between them."

If there is no proof yet, the second sentence is what the founders know that others do not, and how they know it: "Ines phoned patients for five years at a reception desk; an hour a day went on this." Do not fill the gap with market size.

## Language

- Write it first in the founder's own language, then in the language of the reader. Translate the meaning, not the words: "fills cancelled visits" should sound like what a clinic owner says in that language.
- In English for an international reader: short words, no idioms.
- One sentence means one sentence. If it needs "and" twice, it is two ideas.

## Deliverable

`startup/funding/pitch/one-liner.md` with: the sentence; the second sentence; the three nouns; the versions rejected and why; the test results (who was asked, what they said back) or "not yet tested".
