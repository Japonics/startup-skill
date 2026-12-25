# Stages and the evidence that moves you between them

Five stages, the same as on the front page of the [Startup Cookbook](https://japonics.io/startups/cookbook). A stage is defined by what has been proven, not by what has been built or how long the founder has worked.

## The gates

| Stage | The question it answers | You are still here if | Evidence that lets you move on |
|---|---|---|---|
| **Idea** | Does anyone have this problem, and will they pay? | fewer than five people you did not know before have confirmed the problem; nobody has given money, time or a signature | five or more problem conversations with strangers, written up; a test with a threshold set beforehand that was met; a named first customer segment |
| **Founders and company** | With whom, on what terms, in what form? | co-founders work on a spoken deal; nobody knows who owns what exists; there is no legal entity when one is already needed | founders' terms in writing (roles, split, vesting, leaving); IP held by or assigned to the company; a legal form chosen for a reason |
| **Build** | What is the smallest thing worth building, and who builds it? | nothing exists that a customer can use, not even a service done by hand | something a customer can use, with a written scope of what it leaves out; accounts, domain and code owned by the company |
| **First customers** | How do we reach ten people, and what do they teach us? | fewer than ten paying customers | ten paying customers, known by name; one channel that produced most of them; a first reading of retention |
| **Funding and growth** | Do we need money, from where, on what terms? | (the last stage) | not a gate: decide whether to raise at all, then how |

The first four questions are the stage quiz (`python3 scripts/cookbook_tool.py run stage-quiz answers=...`).

## How founders misplace themselves

- **Built first.** A working product with no confirmed demand is the idea stage with code. The next task is conversations, not features. Paul Graham's list of startup-killing mistakes reduces to one cause: not making something users want. Building does not answer that; users do.
- **Friends as evidence.** Friends and family confirm out of kindness. Count strangers.
- **Interest as demand.** "Sounds great" costs nothing. Count what people gave up: money, time, an introduction, a signature.
- **Company before reason.** Forming a company feels like progress. It is needed when there is money to take, a contract to sign, people to hire or liability to contain, not before.
- **Raising to find out.** Investment does not validate an idea. Sam Altman's playbook and Paul Graham both put users before fundraising; in Europe, where early rounds are smaller and slower than in the US, the gap between "we have a deck" and "we have money" is longer still.

## What the early stages should feel like

Three sources, each one person's view from the US venture world, agree on the order, and the cookbook's European articles keep it:

1. Get the first users by hand, one at a time, and make a small number of them very happy before thinking about scale (Paul Graham, "Do Things that Don't Scale").
2. Launch the smallest useful thing early enough to learn, and expect to change direction, though not every week (Paul Graham, "The 18 Mistakes That Kill Startups").
3. Before code, test by launching or, for business customers, by getting a written commitment; then one growth number, retention beside it, hiring late (Sam Altman, "Startup Playbook").

What changes in Europe: the first market is usually one country and one language, so "narrow" is narrower; consumer and data law apply from the first sign-up form, so a waitlist needs consent and a policy; and "take the first reasonable venture deal" assumes a supply of venture deals that most European founders at this stage do not have. Customers' money and grants are a larger share of early funding here.

## Things that jump the queue

Raise these before the weekly plan, whatever the stage.

| Signal | Why it cannot wait | Skill |
|---|---|---|
| Customers' data leaked, a break-in, a key made public, a lost laptop | hours count, and a legal deadline may be running | `incident-and-breach-response` |
| Under three months of company or household money | every other plan depends on it | `runway-and-unit-economics` |
| Co-founders with no written terms, or someone already drifting away | cheapest to settle before there is value to argue over | `founders-agreement`, `cofounder-conflict` |
| Code, design or name made by someone who has not assigned the rights | the company may not own its product | `ip-and-open-source` |
| Personal data collected with no privacy policy, or marketing email without consent | the duty starts with the first form | `privacy-policy`, `consent-and-forms`, `cookie-consent` |
| A site about to go live, or already live and never checked | documents, consents, claims and refunds are cheaper to fix before users see them | `launch-compliance-check` |
| Invented reviews, customer logos without permission, numbers nobody can prove | unlawful towards consumers across the EU, and it costs trust everywhere | `honest-marketing` |
| Selling to consumers with no terms and no withdrawal information | consumer law applies from the first sale | `terms-of-service` |
| Money, health, children, crypto, insurance, employment or another regulated area | a licence may be needed before launch | `regulated-product-check` |
| A customer's contract waiting for signature, or work for a customer with no contract | liability and ownership are fixed by that signature | `contract-review`, `b2b-contracts` |
| An investor or accelerator document waiting for signature | hard to undo | `cap-table-and-terms`, `accelerator-selection` |
| A deadline for a programme within four weeks | dates do not move | `grants-and-programmes`, `yc-application` |
| The founder is exhausted, not sleeping, or says they cannot go on | the founder is the company's scarcest resource | `founder-wellbeing` |
