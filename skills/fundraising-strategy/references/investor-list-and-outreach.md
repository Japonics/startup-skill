# The investor list and the first message

Load this in workflow steps 5 and 6.

## 1. A list built from evidence

Aim for about 30 names before the first message (the cookbook's working number). Each row needs a source you can open, not a memory.

| Column | Where the evidence comes from | Reject the row when |
|---|---|---|
| Cheque size | The investor's own site, a published FAQ, a portfolio founder | The smallest cheque is above your round |
| Stage | Their last five new investments, not their slogan | All recent deals are two stages later |
| Geography | Countries of recent investments; a sentence on their site about your country | They have never invested in your country or legal form and will not say they would |
| Thesis | What they wrote or said in public about your field | The fit is "they invest in technology" |
| Recent activity | Date of the latest new company | Nothing new for about 18 months (ask before you cross them out) |
| Conflict | Portfolio page | They back a direct competitor |
| Path | Who can introduce you, by name | none: then it is a cold message |
| Chance | Your honest estimate in per cent | |

Fill `assets/investor-list-template.csv` (delete the made-up example rows), save it as `startup/funding/investor-list.csv` and run:

```bash
python3 scripts/investor_list.py startup/funding/investor-list.csv --ask 400000
```

The script blocks rows without evidence, with a cheque above the round or with a competitor in the portfolio, warns about stale activity, and ranks the rest. It reads one local file and sends nothing.

Do not invent rows. If you have web access, research each name and record the page you opened. If you do not, give the founder the empty columns and the places to look: `money-in-europe.md` section 5.

Mix by size of round (a judgement, not a rule):

| Round | Usual mix |
|---|---|
| Small: a few angels can fill it (example: €100,000) | Angels and angel networks at home; one or two very early funds |
| Middle: too large for angels alone (example: €500,000) | A lead (a small fund or a lead angel) plus angels |
| Large: needs a fund that leads (example: €2 million) | Funds that lead, across Europe; angels fill the rest |

## 2. Warm or cold

Y Combinator's partners disagree in print, which is useful:

- Paul Graham ("How to Raise Money", written for companies leaving YC) says the best path is an introduction from an investor who has just committed, then from founders the investor has funded. He would not ask an investor who said no for introductions.
- Michael Seibel ("How to email early stage investors", 2016) tells founders not to spend time hunting for warm introductions and to write directly, briefly and from a company address.

Both hold. An introduction from a portfolio founder works best where you have one. Where you do not, a short honest cold message beats three weeks of networking. In smaller European markets a word from a founder the investor backed carries a great deal, and it is reachable: write to that founder first with one specific question (see `help-and-credits.md`).

Forwardable request for an introduction: write the message so the introducer can forward it unchanged. Two sentences on what you do and the proof, one on why this investor, and the ask. Never ask someone to vouch for more than they know.

## 3. The cold message

Seibel's structure in our words: what you do, in plain language; the one or two strongest reasons to care; what you want. He adds: keep it readable in under a minute, write from a company address with your name, a deck is optional and in a common format if attached, leave out the story of how the idea came, and do not send a string of quick follow-ups. In a later talk (2019) he lists what an investor looks for in such a message: the problem, the solution, whether it has launched, growth, market, co-founders and whether they are technical, and any insight others lack.

One difference in his advice: he says not to ask for a meeting and to let the investor choose the next step. The cookbook's template ends with a request for 20 minutes. Use the investor's own stated preference where they publish one; otherwise ask one small, clear thing.

Build the message with the cookbook tool (`european-funds-and-angels`):

```bash
python3 scripts/cookbook_tool.py run european-funds-and-angels person="Anna" company="Pallido" does="counts pallets in a warehouse from a phone photo" proof="9 paying warehouses in Belgium, [amount] a month, up from [amount] in six months" fit="you invest in logistics tools and have Benelux companies in your portfolio" ask="[amount] to enter Germany and hire two salespeople"
```

(The values are an invented example.) Then check the draft:

| Check | Pass when |
|---|---|
| First sentence | Says what the product does, with a noun for the thing, the customer and the problem |
| Proof | A number with a date and a named metric; money received, not "interest" |
| Fit | A fact about this investor that you can link to, not flattery |
| Ask | Amount, purpose, and one small next step |
| Length | Five or six sentences; reads on a phone without scrolling twice |
| Truth | Nothing the founder could not show a document for |
| Language | The investor's working language. English across borders, the local language to a local angel if the founder writes it well |
| Attachment | A PDF deck under a few megabytes or none; no customer contracts, no personal data |

Honest means: no "we are closing next week" unless you are, no "several funds are interested" without names you could give, no rounded-up revenue.

### Follow-up

- One reminder after about a week with one new fact. A second after another week or two. Then stop: the cookbook treats silence after two reminders as a no.
- A no with a reason is valuable. Ask one question: "What would you need to see to look again?" Write the answer in the list.
- Ask whether you may send a short update every month or two. The made-up example in the cookbook: a team told "too early" asks for specifics, hears "20 paying customers and one abroad", sends monthly updates, and gets a second meeting five months later with 21 customers.

## 4. Waves

Graham says to talk to everyone in parallel and to see the least likely last. The cookbook says to write to five at a time and improve the message after each round. Combine them:

1. Wave 1: five names from the middle of the ranking. Send, wait a few days, fix what the replies show.
2. Waves 2 and after: the rest within about two weeks, so that conversations run in parallel and decisions fall in the same fortnight.
3. Keep the top five for wave 2, when the message has been tested.

## 5. Rules for contacting people

An email to a named partner at a fund, at the business address they publish, about investing in a company is ordinary business correspondence. It still involves personal data (a name and a work address), so:

- Use addresses the investor published for this purpose or that an introducer gave you with consent.
- Do not buy lists. Do not scrape private addresses.
- Keep the investor list as a working file, not a marketing database, and delete rows you no longer need.
- National rules on unsolicited electronic messages differ and some are strict about messages to individuals. If the founder plans volume, or the recipients are private persons, check with `first-customers` (which holds the outreach rules) or a lawyer.

## 6. Mistakes that cost a round

- Writing to 200 funds with one text. Thirty researched names beat that.
- A fund asked for a sum far below its smallest cheque.
- Sending the deck before anyone asked, with customer names in it.
- Accepting a fee to present.
- Treating friendly meetings as progress.
- Letting the sales numbers go flat for two months.
- Giving away 30% for a small sum early: the next round becomes hard. Model it with `cap-table-and-terms`.
- Signing under foreign law without a lawyer on both sides of the border.
