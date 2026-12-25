# AI questions, sub-processors and insurance

Three parts of a questionnaire that change fastest and where small companies promise too much.

## Contents

1. AI: what they want to know
2. Finding out the truth before you answer
3. Wording for AI answers
4. Sub-processors and other suppliers
5. Insurance

## 1. AI: what they want to know

| Question behind the question | What to check |
|---|---|
| Does our text leave you? | Which provider gets it, in which country, on which contract |
| Will a model learn from it? | The clause in the provider's terms for *your* plan, and the setting |
| How long is it kept? | Storage period at the provider, including logs kept for abuse checks |
| Can we switch it off? | A setting per customer, or not |
| What if it is wrong? | Who reviews, what the user sees, what you test |
| Can someone trick it? | Input from documents and emails that gives the model orders (prompt injection), and what the model can do with tools |
| Does your team use AI on our data? | Support, coding assistants, meeting notes, translation |
| Are you covered by the AI Act? | Your role and the risk class: `ai-act-check` |

Expect three separate subjects: AI in the product, AI at your suppliers, AI in your own office. Answer each. The third one is forgotten most often and is where a "no" is usually false.

## 2. Finding out the truth before you answer

1. List all AI services from the vendor register, the code and the team's own accounts. Ask people, without blame, what they use.
2. For each, open the current terms for the plan you pay for. Free and business plans of the same product often differ on training. Note clause, date and link.
3. Look at the setting itself and keep a dated screenshot.
4. Check that the provider is in your list of sub-processors if customers' personal data goes there. If it is not, the "no" in the bank is false and your data processing agreement is probably breached. Fix that first (`data-processing-agreement`, mode D).
5. Test two attacks on your own AI function: a document that contains an instruction, and a question about another customer's data. Write down what happened.

## 3. Wording for AI answers

- **Product with AI**: "The function [name] sends [data] to [provider] in [country] to [purpose]. The provider's business terms exclude training on this data (clause [x], checked [date]). It keeps inputs for [n] days. The function can be switched off per customer: [yes / no]."
- **Product without AI**: "The product has no AI function today. If this changes, customers get [n] days' notice."
- **Office use**: "The team uses [tools] for its own work, on business plans with training switched off. Customer data does not go in, except [case]."
- **Accuracy**: "Results can be wrong. The interface says so, and a person confirms before [action]."
- **Injection**: "Text from outside is treated as data. The model has no right to [send, delete, pay] without confirmation. This lowers the risk. It does not remove it."

Never write "our AI is safe", "no hallucinations" or "fully compliant with the AI Act".

## 4. Sub-processors and other suppliers

Two lists that people mix up:

- **Sub-processors**: suppliers that process the *customer's personal data* on your behalf. The customer has a right to know and to object (GDPR Art. 28(2), (4)).
- **Other suppliers**: accounting, your own marketing, the bank. They do not belong in the customer's list. Name them only if asked about critical suppliers.

For each sub-processor: legal name, service, data, country of storage *and of access*, transfer basis, contract date. Publish the list with a date and a way to subscribe to changes. The notice period you promise must be longer than the time your own providers give you, or you will break it.

Concentration: "Our hosting, database and backup are with one provider" is honest. Add what you would do if it fails.

How a five-person company checks a supplier: agreement in place, country, second factor available, own security page or report, training on data, notice of incidents, way out. Fifteen minutes each, once a year, one line in the register. That is a vendor management process, and you may call it so.

If a supplier has an incident, the customer asks you, not the supplier. Know where each one publishes incidents.

## 5. Insurance

Customers ask for two kinds. They are often sold together:

- **Professional or IT liability**: pays others for loss through your mistakes.
- **Cyber**: pays your own costs after an attack or loss of data, such as experts, recovery and interruption, and often claims by others.

What to look at with a broker:

- Do *contractual* promises fall under it, such as penalties, guarantees, liability above the law? Often not. This is the link with `contract-review`.
- Exclusions: known weaknesses, missing security measures, war, payment by deception, fines.
- **Duties you confirmed in the application**: second factor, backups, updates. They must be true on the day of the attack.
- Sum per case and per year, own share, territory, claims from the United States.
- Duties after an incident: whom to call, within what time, before you hire anybody.

Answer with facts: kind, insurer, sum, validity. If you have none: "No. We are asking for offers and will decide by [date]." Do not agree to a sum in the contract before the insurer has offered it. The price is a cost of this customer, so put it into the offer.
