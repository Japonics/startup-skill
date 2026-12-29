# Reporting under Art. 14

Applies to manufacturers of every product in scope, including those sold years ago (Art. 69(3)). It starts earlier than the rest of the act: read the day in [Art. 71(2)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847), second subparagraph. This page explains. The working procedure is `assets/reporting-procedure.md`. During an incident use `incident-and-breach-response`, which also covers the GDPR and customers.

## 1. Two triggers

| Trigger | Definition | Example | Not |
|---|---|---|---|
| **Actively exploited vulnerability** | reliable evidence that a malicious actor used it in a system without the owner's permission (Art. 3(42)) | a customer's log shows the hole in your app being used | a researcher's report with a proof of concept; a bad score in a scan |
| **Severe incident with an impact on the security of the product** | it harms or can harm the product's ability to protect sensitive or important data or functions, or it led or can lead to malicious code in the product or in users' systems (Art. 14(5)) | someone took over your build or update account | an outage without a security cause |

A vulnerable component counts if it is contained and exploitable in **your** product and is being exploited there. News that a library is attacked somewhere is a reason to check at once, not a report by itself.

You do not have to look back: exploitation you already knew about before reporting started is not reported later, says the guidance (C/2026/6013, section 9.1). If you learn of it afterwards, you report, even if the hole is old.

## 2. The clock

It starts when you are **aware**: after a quick first check you are reasonably certain. "We will look on Monday" does not stop it: the check has to follow at once.

| Report | Exploited vulnerability | Severe incident |
|---|---|---|
| Early warning | 24 hours after awareness: which product, member states where it is available if known | 24 hours: at least whether unlawful or malicious acts are suspected, member states |
| Notification | 72 hours after awareness: general information, nature of exploit and vulnerability, measures taken and possible for users, how sensitive the information is | 72 hours: nature, first assessment, measures |
| Final report | 14 days after a corrective or mitigating measure is available: description, severity, impact, attacker if known, the update | one month after the 72 hour notification: description, severity, cause, measures |

Hours are hours: nights, Sundays and public holidays count.

## 3. Where

One notification through the **single reporting platform** run by ENISA. It reaches the coordinating CSIRT and ENISA together (Arts 14(7), 16).

**Which CSIRT:** that of your main establishment in the Union, meaning where decisions on the security of your products are mostly taken. If that cannot be said: where the establishment with the most employees is. **No establishment in the Union:** the state of your authorised representative, else importer, else distributor, else where most users are, in this order. A wrong choice can make the notification invalid, so decide it before you need it and write it down.

How the platform works. It changes, so read ENISA's [platform page](https://www.enisa.europa.eu/topics/product-security/vulnerability-services/eu-incident-response-and-cyber-crisis-management/single-reporting-platform-srp) and its [questions and answers](https://www.enisa.europa.eu/topics/product-security/vulnerability-services/eu-incident-response-and-cyber-crisis-management/single-reporting-platform-srp/frequently-asked-questions) while you fill the procedure:

- **In advance:** personal EU Login accounts with a second factor, for two people. Nothing else.
- **Only when you notify:** the company's registration on the platform. ENISA advises against doing it earlier, because each registration is work for the CSIRT. It takes minutes, and you can file while the CSIRT is still checking it. One primary representative, others by invitation.
- Check there: the languages of the interface, and what each form asks for.
- **The counter on the platform is not the legal deadline.** It can show 48 hours from the moment the early warning was sent. The law counts 72 hours from awareness (Art. 14(2)(b), (4)(b)). If you sent the warning after 3 hours, the counter ends after 51. Plan with 72 hours from awareness in your own log, and file earlier if you can.
- One event, one notification: do not file again to correct, update the existing one.
- If the platform is down, wait and file when it is back, and call the CSIRT meanwhile if it is urgent. Keep a screenshot with the time.

## 4. Users

After becoming aware you inform the affected users, and where appropriate all users, about the vulnerability or incident and what they can do (Art. 14(8)). In proportion: a direct message to affected customers can be enough, and it need not explain to attackers how it works. If you stay silent, the CSIRT may inform users itself.

## 5. What reporting does not do

- It does not by itself increase your liability (Art. 17(4)).
- It does not replace the GDPR notification to the data protection authority, notices under NIS2, or contract notices to customers. Each has its own clock.
- Voluntary reports of other vulnerabilities, near misses and threats are possible in law (Art. 15). Look on ENISA's page whether the platform takes them; if not, write to the CSIRT.
- Importers and distributors do not report under Art. 14, but tell the manufacturer about vulnerabilities without delay (Arts 19(5), 20(4)). Stewards: `open-source.md`.

## 6. Common mistakes

1. Waiting for certainty about the cause. The first report may be thin.
2. Treating each researcher report as a reportable event, or none.
3. One person holds the login and is on holiday.
4. Writing the customer notice first and forgetting the platform.
5. No final report, because the fix is out and everyone is tired. Put the date in the calendar on day one.
