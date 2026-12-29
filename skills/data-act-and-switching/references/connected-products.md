# Connected products and the apps that run them

Chapter II of Regulation (EU) 2023/2854. First check the exemption for micro and small companies: `scope-and-exemptions.md`, section 3. If it frees you, note why and when it ends. If a larger company has you make or design the device for it, the exemption does not apply.

## 1. Is it one?

- **Connected product** (Art. 2(5)): obtains, generates or collects data about its use or surroundings, can communicate it by cable, radio or on the device, and its main function is not storing, processing or transmitting data for someone other than the user. Sensors, machines, wearables, smart home, vehicles, medical devices. Not: prototypes. Servers and routers mostly not.
- **Related service** (Art. 2(6)): a digital service, software included, without which the product could not perform one of its functions, or which is added later to extend or change them. The FAQ (question 10) looks for a two-way exchange and an effect on the product. An app that sets the temperature: yes. A dashboard that only analyses exported data: usually not.

## 2. Which data

| In | Out |
|---|---|
| raw and pre-processed data on use, performance, environment, with the metadata needed to understand it | conclusions and scores you derived with real additional investment |
| data you can get without disproportionate effort | content: films, music, pictures made to be looked at |
| personal and non-personal | data from before the regulation started to apply (Art. 50), says the FAQ (question 4) |

## 3. Duties

1. **Design** (Art. 3(1)): devices and their related services placed on the market after the day in Art. 50, third paragraph, make data accessible to the user by default: easily, securely, free, in a structured, commonly used, machine-readable format, and directly where relevant and technically feasible. Direct access is a preference with room for judgement (FAQ 22). If you choose indirect access, write down why. It counts per device, not per model: units placed after that day are caught even if the model is old. If the day is ahead, put it into the development plan.
2. **Tell before the sale** (Art. 3(2), (3)): `assets/connected-product-notice.md`. The seller gives it, so your retailers need it from you. The service provider has its own, longer list. Two notices, or one with two parts.
3. **Give access on request** (Art. 4(1)): without undue delay, free, same quality as you have, where possible continuously and in real time. A simple electronic request is enough. Ask only what you need to know that this person is a user (Art. 4(5)).
4. **Pass data to a third party** the user names (Art. 5): free for the user. The third party may have to pay you a reasonable compensation (Art. 9): for small companies and non-profit research no more than your direct costs. Companies designated as gatekeepers under the Digital Markets Act cannot be such a third party.
5. **Have a contract for your own use** (Art. 4(13)): you may use non-personal data only on the basis of a contract with the user. No contract, no product statistics from it. Do not use it to learn about the user's business to its harm, and do not pass it on beyond what the contract needs (Art. 4(14)).
6. **No dark patterns** (Art. 4(4)).

Personal data: the GDPR comes first. If the user is not the person the data is about (company car, rented flat, family), you need a legal basis before handing it over (Art. 4(12), 5(7)). `privacy-policy`, `data-map-and-vendors`.

## 4. Protecting yourself

| Worry | Tool | Condition |
|---|---|---|
| Trade secrets | agree confidentiality measures; withhold or stop if they are refused or broken (Art. 4(6), (7)); refuse in exceptional cases if serious economic damage is highly likely (4(8)) | mark which data is secret before; reasons in writing; notify the authority |
| Security of the device | restrict by contract if access could undermine legal safety requirements with serious harm to people (4(2)) | notify the authority if you refuse |
| A copycat | data may not be used to build a competing **device** (4(10), 6(2)(e)) | competing services are allowed, that is the point of the law |

A general "all data is our trade secret" fails. Prepare the list of secret fields before the first request.

## 5. Contract with the user

Model terms of the Commission exist for user and data holder (Recommendation (EU) 2026/2394, Annex II): start there with the lawyer, or build the points into your terms. For consumers: consumer law too. Terms that take these rights away do not bind the user (Art. 7(2)).

## 6. If you are the third party

A repair, analytics or energy startup can live from this law: the user asks, the maker must deliver. Then you use data only as agreed with the user, delete it when no longer needed, do not profile beyond need, do not pass it to gatekeepers, do not build a competing device (Art. 6). Bring: the user's written request, a technical wish list, an answer on trade secret measures. Ask for a price with its calculation (Art. 9(7)). Disputes: certified dispute bodies (Art. 10) or the authority.

## 7. Together with the Cyber Resilience Act

Access must not open a hole. The export interface goes into the risk assessment of `cyber-resilience-act`. The rights of deletion and secure transfer there (Annex I Part I (2)(m)) fit with the access here: build one function.
