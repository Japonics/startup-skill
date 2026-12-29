# Special cases

Load this in workflow step 2 when a form or feature touches children, sensitive data, AI, recordings, pictures or a mobile app. Most of these end with a lawyer: say so early.

## Contents

1. Children and parents
2. Sensitive data (GDPR Art. 9)
3. AI: training on user content
4. AI: recording and transcribing meetings
5. Voice, face and other biometrics
6. Mobile permission prompts
7. Tracking on iOS
8. When consent is the wrong tool

## 1. Children and parents

**When it matters.** The product is aimed at children, or children are likely to use it whatever the terms say. "Only for adults" in the terms does not settle it if the product looks made for children.

Ages per country are in `law-by-country.md`, section 4. The steps:

1. **Avoid consent where possible.** Collect only what the service needs, no marketing, no profile, no advertising tags. Then little is left that needs a consent.
2. **Ask age neutrally**, before any other data: "In which year were you born?" with an empty field. Not "I confirm I am 16" ticked in a hurry. Do not explain which answer opens the door. Keep the result ("under/over"), not the date, if that is enough.
3. **Below the age:** collect only the parent's email, for one purpose. The parent gets a message naming the child's request, the data, the purpose, and a button. Unanswered requests and the child's data are deleted after a few days.
4. **Verify in proportion** (Art. 8(2), "reasonable efforts"). Low risk: a confirmation by the parent's email. Higher risk (public profile, chat, location): a stronger method, chosen with a lawyer. Do not collect copies of identity documents.
5. **France:** child and parent both agree below 15. CNIL says one parent is enough as a rule, and the other can object.
6. **Speak to the child** in words of their age. Two texts: one for the child, one for the parent.
7. **At the age threshold** ask the young person directly. The parent's consent does not carry on forever.
8. **Withdrawal** works for the parent and for the child.
9. **No marketing to children** based on their profile. If the product is an online platform open to minors, the Digital Services Act Art. 28 bans advertising based on profiling them. Lawyer.

## 2. Sensitive data (GDPR Art. 9)

Health, sex life and orientation, religion or belief, political opinions, trade union membership, racial or ethnic origin, genetic data, biometric data used to identify someone.

- **"Needed for the contract" is not an exception** in Art. 9(2) (EDPB 99). A nutrition app that needs an allergy still needs explicit consent or another ground from the list.
- **Explicit** means the person makes a statement: "I agree that [company] uses the information about my allergies to plan my meals." A general "I agree" is not enough. Typed confirmation or a second step by email strengthens it (EDPB 93 to 98).
- One statement per purpose. Marketing based on health data: no. The German authorities see no ground besides explicit consent, and we recommend never.
- **Inferred data counts.** Buying a product, booking a clinic or joining a group can reveal health or belief. A calendar title can.
- **Free text fields** collect it by accident. A line beside the field: "Please do not include health information." If it still arrives, delete it or handle it as sensitive.
- Some countries add conditions (Art. 9(4)). In Poland an employer may use a candidate's sensitive data only if the candidate offers it.
- Check first whether the product is regulated: `regulated-product-check`. A data protection impact assessment (Art. 35) is likely. Lawyer before launch, always.

## 3. AI: training on user content

First separate three things, because founders and terms mix them:

| Use | What it is | Usual ground |
|---|---|---|
| Running the feature: the user's text goes to a model and an answer comes back | the service | contract. Say which provider processes it. No consent box |
| Keeping content to check quality and abuse | your own purpose | legitimate interests with a short period, or a choice |
| Training or fine-tuning a model on user content | a new purpose | consent, or legitimate interests after a documented test. Both open to challenge |

- **Default in this skill: off.** A setting "Use my content to improve our models", off, with one sentence on what is used and what is not. Say so in the product, not only in the policy.
- **Legitimate interests is possible but heavy.** EDPB Opinion 28/2024 describes three steps: a legitimate interest, necessity, balancing against people's rights and what they expect. A model trained on unlawfully collected data can make later use unlawful too. Lawyer.
- **Business customers:** you are their processor for the content. Using it for your own training makes you a controller for that use and needs the customer's agreement (GDPR Art. 28(3)(a), 28(10)). A person's tick inside the customer's account cannot give the customer's permission. Link: `data-processing-agreement`, `terms-of-service`.
- **Other people in the content.** A user's upload contains names of people who agreed to nothing. The user's consent does not cover them. This is the usual reason not to train on raw content.
- **Sensitive content:** explicit consent of the person it is about. In practice, exclude it.
- **Withdrawal:** future training stops and the source data is deleted from the training set. Say honestly that an already trained model may not forget. If you cannot remove the influence, say it **before** the person agrees.
- **No trade:** a better plan for those who agree may be an allowed incentive or a penalty for the others. EDPB 48 puts the burden on the company. Lawyer.
- The provider's own training on what you send is a separate question: read its terms and turn it off. Record in `data-map-and-vendors`.
- Telling people that they talk to an AI, and marking generated content: `ai-act-check`.

## 4. AI: recording and transcribing meetings

Two laws at once: GDPR, and criminal or civil law on the confidentiality of speech. In Germany recording the non-public spoken word without permission is a crime ([StGB § 201](https://www.gesetze-im-internet.de/stgb/__201.html)(1)). In France it is a crime to record words spoken in private or in confidence without the speaker's consent (Code pénal Art. 226-1). Other countries draw the line elsewhere, some let a participant record: table in `customer-interviews`. The safe rule for a startup that talks across borders: **everyone says yes before the recording starts.**

1. Say it in the invitation: who records, with which tool, why, how long it is kept.
2. At the start, before pressing record: "I would like to record and transcribe this call so I can write notes. [Tool] processes it, I delete it after [period]. Is that all right for everyone?" Wait for each answer.
3. Start recording, repeat the question in one sentence, so the answer is in the file.
4. Someone joins later: ask again.
5. One "no": no recording and no bot. Notes by hand. The conversation continues as planned: no detriment.
6. Do not let an assistant join meetings by itself. Switch off auto-join.
7. Live transcription without a stored sound file still processes speech. Whether national criminal law covers it is a question for a lawyer. Ask all the same.
8. Interviews with customers: `customer-interviews`. Applicants and employees: the yes is rarely free. Lawyer, and works council where one exists.

If the **product** records (a note-taker, a call centre tool), your customers carry these duties towards the other side. Build the announcement, the pause, the refusal and the deletion into it.

## 5. Voice, face and other biometrics

A recording of a voice is personal data. It becomes biometric data under Art. 9 when it is processed technically to identify a person: a voiceprint that recognises who speaks, a face template for login. Then: explicit consent and an equal alternative without it (a password, a card). Labelling "Speaker 1, Speaker 2" within one file is a different thing from recognising the same person across files. Lawyer for both. Cloning a voice or a face needs a separate written release that names each use.

## 6. Mobile permission prompts

The system prompt controls access to a sensor. It does not tell the person who the company is, the period or the recipients, so it does not replace the Art. 13 notice. Where the use needs consent, it does not replace that either.

1. Ask **in context**: camera when the person presses "Scan", location when they press "Near me". Never a series on the first start. Android's developer guide says the same.
2. Before the system prompt, one own screen or sentence: what, why, what happens without it (M1). No fake system design, and "Not now" as easy as "Continue".
3. Ask for the least: approximate instead of exact location, while using instead of always, one photo through the picker instead of the library.
4. **Refusal:** the rest of the app works, the feature explains itself and offers a way by hand (type the address).
5. Do not ask again and again. After a refusal show a line in settings.
6. Contacts: these are other people's data. Let the person pick one contact. Never upload the address book.
7. Push messages: the permission allows notifications. Marketing by push needs its own choice in the settings: treat it like email marketing.
8. Make the store's privacy form, the policy and the real behaviour of all SDKs agree. Apple says the developer answers for all code in the app, third-party SDKs included.

## 7. Tracking on iOS

Apple's rule ([App Tracking Transparency](https://developer.apple.com/app-store/user-privacy-and-data-use/)) covers linking data from your app with data from other companies' apps, sites or offline sources for advertising or its measurement, and sharing with data brokers. It needs the system prompt with a purpose text.

- **Two layers.** Apple's prompt satisfies Apple. The ePrivacy rule and the GDPR ask for more information and for a choice per purpose. A "yes" at Apple is not enough for a German or Polish authority, and a "no" at Apple ends tracking even if your own banner got a yes. Track only when **both** are yes.
- **Order:** your own explanation, then the system prompt. The explanation must not push. Apple forbids making features depend on the answer or rewarding it.
- **A "no" is final** for other methods too: hashed email addresses, phone numbers and device fingerprints may not replace the identifier.
- **EU version.** Apple offers an alternative form of the prompt in the EU, and in some countries it is the only one. Read on Apple's page which form applies to each country and system version you ship to, and check your explanation screen against it.
- **Best answer for most startups:** no cross-company tracking, no advertising SDK, no prompt. Say that first.
- Analytics inside your own app are not "tracking" in Apple's sense, but reading identifiers from the device is still covered by the ePrivacy rule: `cookie-consent`, `web-analytics`.

## 8. When consent is the wrong tool

- **Imbalance:** employer and employee, landlord and tenant, school and pupil. The yes is rarely free (EDPB 21 to 24).
- **You would do it anyway.** If the answer "no" changes nothing, do not ask.
- **A legal duty.** Invoices do not need permission.
- **A hidden price.** "Free, if you agree to everything": the consent is doubtful and the offer misleading. See `honest-marketing`.
- **Transfers outside the EEA:** consent under Art. 49(1)(a) is for occasional cases, not for a standing vendor. Use the Chapter V tools: `privacy-policy`.
