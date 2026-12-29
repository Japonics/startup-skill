# Open source

Three outcomes: manufacturer, steward, or out. The licence alone decides nothing. What decides is who is responsible and whether money is made with the software.

## 1. What counts as open source here

Both are needed (Art. 3(48)): a licence that lets everyone use, study, change and share it, **and** source code that is openly available. A "source available" licence that bans competing use is not open source. Code given only to customers is not openly published. Such products follow the normal rules.

## 2. Decision table

| Situation | Result |
|---|---|
| You send patches to a project others are responsible for | out (recital 18) |
| A private person maintains a project and earns nothing with it | out: not made available commercially, and a natural person is no steward |
| Company publishes a library, no price, no paid edition, no service sold through it, no lasting support for users | out in most cases |
| Company or foundation supports such a project continuously so that others can build commercial products on it | steward (Art. 3(14)) |
| Free community edition and a paid edition by the same publisher | two products. Paid edition: manufacturer. Community edition: a company is its steward, a private person is out (guidance points 52, 53) |
| You charge for the software or for access to builds | manufacturer |
| You give it away and earn with your hosted service or shop that the software leads to | manufacturer (recital 15) |
| You require personal data for something other than security, compatibility or interoperability | manufacturer (recital 15) |
| Optional paid support, training or consulting, while everyone can download the software freely | not enough by itself to make it commercial (guidance points 55, 56). Recital 15 is stricter in tone: it names support priced above cost. Mark the point for the lawyer |
| A version you only get with a paid support contract | manufacturer (guidance point 57) |
| Donations | no, unless they work as a price: no donation, no download |
| Funding or grants for development | does not decide |
| Not-for-profit that spends all earnings on its not-for-profit goals | not treated as commercial, may be a steward (recital 18, guidance section 3) |

Edge cases are common here. Write down facts, not labels: who can merge and release, who pays, what a user must do to get a build, what the paid thing adds.

## 3. If you are the manufacturer

All normal duties. Two reliefs:

- An open-source product listed in Annex III may use self-assessment if the technical documentation is made public when it is placed on the market (Art. 32(5)).
- Vulnerability handling in the open is allowed and often easier to prove: issue tracker, advisories, signed releases.

## 4. If you are a steward

From the main date (Art. 24, Art. 71(2)):

1. A written cybersecurity policy that promotes secure development and the handling of vulnerabilities, and voluntary reporting. Keep it in the repository.
2. Cooperation with market surveillance authorities when they ask with reasons.
3. Reporting of actively exploited vulnerabilities to the extent you are involved in development, and of severe incidents that hit the systems you provide for development.

Steward reporting does not start together with the manufacturers' reporting: the Commission's [reporting page](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) and [ENISA's questions and answers](https://www.enisa.europa.eu/topics/product-security/vulnerability-services/eu-incident-response-and-cyber-crisis-management/single-reporting-platform-srp/frequently-asked-questions) place it on the main date. Confirm it there. Stewards are not fined under this regulation (Art. 64(10)(b)). No CE marking, no declaration.

## 5. Open source inside your product

This concerns nearly every founder. You stay responsible for the whole product, free components included (Art. 13(5)).

- **Check before you add it.** Is it maintained? How are security problems handled? Is a newer version out? Are there known vulnerabilities? How much of it is reachable in your product? Write the answer in two lines per direct component.
- **Report upstream.** If you find a vulnerability in a component, tell its maintainer, and share your fix (Art. 13(6)). The Commission guidance says: for the version you use, and not if the maintainer already knows.
- **No contract to lean on.** Open-source licences exclude warranty. A volunteer owes you no paperwork: do not send questionnaires to maintainers. Do the check yourself or pay for support.
- **Product liability:** the maker who integrates a free component answers for it (`product-liability-and-updates.md`).

Licences themselves: `ip-and-open-source`.
