# Who owns AI output

Written in December 2026. Not yet reviewed by a lawyer. This is an unsettled area: one first-instance judgment and one agency report are cited below as what they are. Present them as such.

## Contents

1. Two questions, kept apart
2. What vendors' terms give
3. Copyright position: EU, UK, US
4. What raises or lowers the chance of protection
5. Logos and names: use a trademark
6. Code
7. Contracts with people who use AI for you
8. What to tell users of an AI product
9. Things not to do

## 1. Two questions, kept apart

| Question | Usual answer | Depends on |
|---|---|---|
| May we use this output commercially? | Usually yes | The vendor's terms for the account type, and whether the output reproduces someone else's protected work |
| Can we stop others from using the same or similar output? | Uncertain | Whether a human made creative choices that show in the result, and the country |

Founders ask the first and mean the second. Answer both.

## 2. What vendors' terms give

Read in December 2026; terms change, read them again on the day.

- **Anthropic, Commercial Terms** (page header: effective 17 June 2025): the vendor assigns to the customer its right, title and interest "(if any)" in outputs. It will defend a customer against third-party claims that paid use of the services or the outputs infringe intellectual property, with exclusions, among them: modifications made by the customer, combination with things the vendor did not provide, the customer's inputs, use the customer knows or should know infringes, patents practised in an output, and trademark claims based on use of an output in trade.
- **OpenAI**: the cookbook records that its EU terms pass to the user whatever rights the vendor has in output, and note that output may not be unique. We did not reopen those terms.

What this means: the vendor gives up its own claim. It does not, and cannot, promise that copyright exists in the output. And the indemnity does not cover the risk that matters most for a logo, a trademark conflict. Consumer plans have different terms: check which plan the work was made on.

## 3. Copyright position: EU, UK, US

| Where | Position in brief | Source |
|---|---|---|
| EU | A work is protected if it is its author's own intellectual creation, the result of free and creative choices. The prevailing view is that the author is a human. Using AI as a tool does not exclude protection where a person's creative decisions shape the result | Case law of the Court of Justice on originality; no EU statute on AI authorship |
| Germany, one case | Amtsgericht München, 13 February 2026, 142 C 9786/25: three AI-generated logos were not protected works under § 2 UrhG. The prompts were general or technical and left the design decisions to the AI, like a commission to a designer. The number of prompts, their length (one ran to about 1,700 characters), the effort and the cost did not matter. Choosing one of several suggestions was not enough. The claimant bears the burden of showing a creative work. The court said protection is conceivable where human input shapes the output so that it reflects the person's personality | The published judgment. First instance, one country |
| UK | Copyright, Designs and Patents Act 1988, s. 9(3): for a computer-generated literary, dramatic, musical or artistic work, the author is taken to be the person who made the arrangements necessary for its creation. How this applies to today's generators is not settled, and the provision has been under government review | legislation.gov.uk. Check for reform |
| US | Copyright Office, report Part 2 on copyrightability, 29 January 2025: existing law is sufficient; output is protected only where a human contributed enough expressive elements; prompts alone do not make the user the author; protection can cover human-authored material perceptible in the output and creative selection, arrangement or modification; using AI as an assisting tool does not bar copyright | Office announcement. An agency position, not a statute |

For other countries: ask a local lawyer whether there is any decision yet. Assume the EU principle.

## 4. What raises or lowers the chance of protection

From the cookbook, consistent with the Munich reasoning and the US report:

| More likely protected | Less likely protected |
|---|---|
| The person's own sketch, layout, text or photo that AI refined | One prompt, first result |
| Many rounds of deliberate choosing and rejecting with reasons tied to form | An idea only, no decisions about form |
| Redrawing, rebuilding, combining by hand afterwards | Output used unchanged |
| A dated record of those decisions | No trace of who did what |

The record is the cheap part. Fill it in when the work is finished, with the cookbook tool `who-owns-ai-output`, and keep the sketches, prompts and versions in one folder. An investor's or buyer's lawyer will ask.

## 5. Logos and names: use a trademark

Copyright in an AI logo is uncertain. A registered trade mark does not depend on who drew the sign: it protects the sign for chosen goods and services. So:

1. Search for similar marks and images first. A generator does not check registers.
2. Redraw the mark by hand in vector form. Better file, and a trace of human work.
3. Keep the record of origin.
4. Apply for the mark in the company's name. `ip-and-open-source` has the plan and the fees.

## 6. Code

- **People first.** Code written with an AI assistant by a freelancer still needs a written transfer of rights from the freelancer in the form their law requires. See `ip-and-open-source`.
- **Whose code is inside.** An assistant can reproduce a fragment of a licensed library. Run a licence scan before the first large contract or funding round.
- **What protects the company.** If the code could be regenerated in a weekend, copyright in it is not the moat. Customers, data, speed and the brand are.
- **Confidentiality.** Code and prompts sent to a consumer AI account may be used for training, depending on settings. Use a business plan for the company's code.

## 7. Contracts with people who use AI for you

Points to put to a lawyer for a contract with a designer, developer or agency (from the cookbook):

- the contractor states in writing which elements were made with AI and with which tool and plan;
- the contractor hands over sketches, prompts and source files with the result;
- the contractor confirms no third-party material was used without permission and no confidential data went into public tools;
- the parties agree what happens if a third party makes a claim;
- the transfer of rights covers whatever rights exist, and the price does not depend on copyright arising.

## 8. What to tell users of an AI product

If the startup's product generates content for users, its terms and interface should say, without overpromising:

- what the user may do with output (the licence or assignment the startup gives, passing on what its model vendor gives);
- that similar output may be generated for others and that the startup does not promise that copyright exists in it;
- that the user is responsible for checking output before relying on it, and for not asking for other people's protected works, a living artist's style as a substitute for their work, or a real person's likeness;
- that output is marked as AI-generated where Art. 50 requires, and that removing the marking may put the user in breach of their own duties as a deployer;
- what the startup does with users' inputs.

`terms-of-service` writes the clause. Do not copy a US vendor's wording about "ownership" into European consumer terms without a lawyer.

## 9. Things not to do

- Do not tell a founder "you own it" or "nobody owns it". Say what is known for their country and what is not.
- Do not treat the vendor's assignment as proof of copyright.
- Do not register AI output as a human-authored work where a registry asks about authorship, without disclosure. In the US that is a registration question for a US lawyer.
- Do not generate a competitor's mascot, a living artist's signature style or a real person's face, even if the tool allows it. A realistic synthetic image of a real person or event must also be disclosed (AI Act Art. 50(4)).
