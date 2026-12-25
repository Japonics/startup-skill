# Model providers and insurance: who pays you back

Read this before you promise a customer more than your suppliers promise you. Checked 2026-12-25.

## 1. What the public terms of model providers have in common

The business terms of several large providers were read for this skill: OpenAI, Anthropic, Google (Gemini API and Google Cloud), Mistral, Amazon Web Services, and Microsoft's page on its copyright commitment. They change often and differ by product and region. **Open the current version for the product and account you use. Do not quote from this summary.**

| Topic | The usual pattern | What it means for you |
|---|---|---|
| Output | the customer (you) evaluates and is responsible for the use of output | an error of the model is your problem towards your customer |
| Agents | newer terms say expressly that the customer is responsible for what an agent does with its tools, and that human confirmations must not be bypassed | your approval gate is also a duty towards the supplier |
| Indemnity | several offer a defence against claims that the service or its output infringes **intellectual property**, on business plans, with conditions | it is not cover for wrong orders, false statements or data loss |
| Conditions of that indemnity | safety filters on, no intended infringement, no use after notice; often excluded: your own application, combination with other things, fine-tuning data, trade marks | building a product around the model can take you outside it. Ask |
| Indemnity from you | you hold the provider harmless for claims about your application | a risk on top. Check that your insurance covers contractual liability |
| Limit of liability | typically the fees of the last 12 months | the fees may be small compared with the damage |
| Rules of use | passed down: no deception about AI, no high-risk decisions without a person, areas that are banned or need extra steps | put them into your own terms and excluded uses |
| Change of model | versions are retired at notice | plan re-testing, name it in the contract |
| Data | training on business data is off on many business plans, not on all consumer plans | check plan, setting, region, retention and the processing agreement |

### Questions to answer for each provider

1. Which legal entity, which law, which courts, which document version? Save a copy with the date.
2. May we use it for this product, in these countries, for these users?
3. What must our own terms and interface say?
4. What does the indemnity cover, with which settings, and what kills it?
5. What is the most we can get back in a year? Compare with our cap towards customers.
6. How long is notice before a model disappears or the terms change?
7. What are they allowed to do with prompts and output, and for how long do they keep them?

**The gap.** Write it as one sentence: "If the agent causes a loss of X, the customer can claim A from us, the provider returns at most B, the insurer pays C, and we carry the rest." If the rest would end the company, reduce the action map or the cap before you sign.

### Other suppliers in the chain

Tool servers, browser automation, connectors and marketplaces of agent tools have terms too. Check that the target service allows automated access with a user's account. Pin versions. Treat a third-party tool as untrusted: its description is text the model reads.

## 2. Insurance: what is known

- Insurers have begun to write exclusions for AI. In January 2026 a large United States standard-setter published optional exclusions for generative AI in general liability policies, and some insurers use wider ones, up to an "absolute" exclusion of anything arising from AI. *Source: trade press, December 2026, on the United States. No comparable public source on policies in the six countries was opened.*
- Consequence: silence in your policy is not cover. Nor is a broker's "should be fine". Ask for an answer in writing that names the agent.
- A policy covers what the wording covers. "Cyber" often means attacks and data, not a wrong order. Professional indemnity often means your advice or service to clients, with exclusions for penalties and for liability you took on by contract beyond the law. General and product liability often mean injury and property, sometimes not software or pure financial loss.

The list for the conversation is `assets/insurance-questions.md`. Prices are left out on purpose: get quotes from two or three brokers. Registers of insurance intermediaries: `specialist-review` skill.
