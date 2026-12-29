# Reviews, testimonials and customer logos

Load this in step 3. Before you rely on an article, open it (link here or `official-sources.md`) and note page and day. General information, not reviewed by a lawyer.

## Contents

1. What is banned outright
2. If you show reviews: what you must tell people
3. Asking for reviews the right way
4. Rewards
5. Testimonials: permission and accuracy
6. Logos and company names
7. Star ratings and structured data
8. Negative reviews
9. Founders, staff, friends, investors
10. Nothing yet? What to show instead

## 1. What is banned outright

Directive 2005/29/EC, Annex I, lists practices towards consumers that are unfair in all circumstances:

| No. | In our words |
|---|---|
| 23b | saying that reviews come from people who used or bought the product without reasonable and proportionate steps to check that |
| 23c | submitting false consumer reviews or endorsements, or having someone else do it, and misrepresenting reviews or social endorsements |
| 22 | posing as a consumer, or hiding that you act for a business |

The Commission's guidance (2021/C 526/01, section 4.2.4) reads this widely. "Customer reviews" as a heading can already count as a statement that they come from real customers. "Endorsements" include bought followers, likes and views. Misrepresenting includes showing only the good ones and deleting the bad ones, moving a review to a different product, giving people a pre-filled positive text, and pushing them during moderation to change what they wrote.

A review written by an AI model for a customer who never said it is a false review. So is a real customer's name under a sentence the founder wrote.

For the UK, Schedule 20 paragraph 13 of the Digital Markets, Competition and Consumers Act 2024 covers fake reviews, reviews that hide that they were rewarded, publishing reviews in a misleading way, and publishing without reasonable steps to prevent and remove such reviews. It covers everyone who publishes reviews or figures derived from them, including reviews first collected elsewhere.

These lists protect consumers. For companies as customers see `law-by-country.md`, section 8: misleading them with invented references is caught by other rules, and France applies its list to business customers as well.

## 2. If you show reviews: what you must tell people

Whoever gives access to consumer reviews must say **whether and how** they make sure that the reviews come from people who used or bought the product (Directive 2005/29/EC Art. 7(6)). According to the guidance this belongs where the reviews are shown, a clearly named link is enough, and it should also cover:

- whether all reviews are published, positive and negative;
- where they come from and how they are collected;
- how the average score is calculated;
- whether rewards or business relations influence them.

"We do not check" is an allowed answer for reviews that are not presented as coming from real customers. Then the page must say so plainly: the Estonian authority asks for a note that the reviews were written by people who were not checked.

Fill in `assets/review-policy.md`. Describe the present practice, not the intended one.

What is reasonable depends on size and risk. For a small SaaS company this is usually enough: only accounts with a paid order can review, one per account, the name is checked against the account, suspicious ones are looked at by a person, and there is an address for reports.

## 3. Asking for reviews the right way

- Ask **everyone** who used the product for a set time, not only those who seem happy. Asking "are you satisfied?" first and sending only the yes group to the review site distorts the result.
- Neutral question, no sample answers: "What did you use it for? What changed? What is missing?"
- Do not offer to write it. You may shorten a text, show the person the final version and get their agreement.
- Use the review site's own rules: many forbid any reward and any bulk collection from one device.
- A message asking for a review can count as marketing. Check the email rules in `first-customers` and the consent question in `consent-and-forms`.

## 4. Rewards

A discount, a free month, a voucher or a gift for a review:

- the reward must not depend on the review being positive;
- it is stated next to the review itself, not only in the policy: "Received one month free for an honest review";
- a payment for a positive text buys advertising. Do not call it a review (ACM says this in plain words);
- if the site you collect on forbids rewards, do not give any.

## 5. Testimonials: permission and accuracy

A quote with a name, photo, role or company is personal data. Get permission in writing before use, with `assets/testimonial-permission.html`. It states the exact text, the places, the duration, any reward, and how to withdraw. If you rely on consent, withdrawing must be as easy as giving it (GDPR Art. 7(3)), and the quote then comes down everywhere you control. Do not make the service depend on the permission.

Keep the proof of permission for as long as somebody could bring a claim, and write the reason into the form. The period comes from the national rule on limitation. In Poland that is Kodeks cywilny Art. 118, which has a general period and a shorter one for claims connected with running a business, and Art. 442¹ for unlawful acts: choose with the lawyer, not by copying the example.

Accuracy:

- Keep the original message. Shortening is fine if the meaning stays. Mark a translation: "translated from Polish".
- A result inside a quote is your claim too. "We doubled our revenue" needs the same proof as if you had said it.
- State what makes the person special: a pilot customer who did not pay, a relative, an investor, a former colleague. If you would rather not state it, do not use the quote.
- Old quotes about an old version come down or get a date.
- A health-related quote tells the world about someone's health (GDPR Art. 9). Ask a lawyer first, and see `regulated-product-check`.
- UK advertising code (CAP Code rules 3.47 to 3.50): hold evidence that a testimonial is genuine, contact details of the person, and permission.

## 6. Logos and company names

- A signed line from someone who may decide: contract clause, permission form or email from the company's address. Many large companies forbid it in their purchasing terms: read the contract.
- The relationship is real and current: a paying customer or a pilot named as such. One employee's free account is not a customer.
- Follow the company's logo rules. Remove it when the contract ends, unless agreed otherwise.
- "Customers include" and "Trusted by" show customers. Partners, suppliers, investors and universities where you once spoke go under an exact heading or nowhere.
- No permission? Describe without naming, only if nobody can work out who it is: "a dental practice with four chairs in Ghent". In a small market that can identify them.

## 7. Star ratings and structured data

- A star rating shows the average, the number of reviews, the source and a link. "4.9" from nine reviews says "from 9 reviews".
- An average over selected reviews is false.
- `AggregateRating` in the page's code tells search engines about ratings. It must match reviews that are visible to the visitor and real. Search engines have their own rules on ratings a company gives about itself: read them before using the markup. No reviews, no markup.
- A score from another platform is copied with its date, or loaded from the platform. A widget loads third-party code: `cookie-consent` and `data-map-and-vendors` have to know.

## 8. Negative reviews

Publish them. Remove only for reasons that apply to good reviews as well: not a customer, insults, personal data, another product. Write the reason down. Answer calmly, without revealing anything about the customer. Offering money for removal, or threatening a customer over an honest opinion, turns one bad review into a legal and public problem. If a review states false facts, use the platform's procedure first and a lawyer second.

## 9. Founders, staff, friends, investors

The people behind a company cannot review it. This holds for app stores, comparison portals, marketplaces, forums and comments under someone's post. They may recommend it openly: "I am one of the founders of X". Friends who paid and use it can give a quote with the relationship stated. The same applies to an agency or an AI agent posting for you: give it a written rule that it never poses as a user.

## 10. Nothing yet? What to show instead

True things that work with no customers:

- the stage and what you ask: "We are looking for five accounting practices for a free pilot in spring";
- who you are and why you know this problem, with real names and faces;
- the product at work: a two-minute recording or a demo with sample data;
- what happened in the first test, with the small number: "Three practices tried it for four weeks. Two stayed";
- what you do not do yet;
- a promise you can keep: "One of us answers within one working day".

A route to the first three testimonials: choose five people who used it at least four weeks; ask the three neutral questions on a call; write down their words; send the exact text with the permission form; publish what they approve, with name, role and date.
