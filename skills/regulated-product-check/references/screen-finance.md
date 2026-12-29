# Screen: money, credit, crypto, insurance

Not yet reviewed by a lawyer. "Pointer" means the law is named for the specialist: open it before you rely on it. Financial regulation is the area where a wrong guess costs most: every "maybe" goes to a lawyer who has dealt with that regulator.

## Contents

1. Payments and e-money
2. Lending and deferred payment
3. Investment and crowdfunding
4. Crypto-assets
5. Insurance
6. Selling software to financial firms (DORA)
7. Anti-money-laundering duties
8. Worked example (made up)

## 1. Payments and e-money

**Trigger.** The company receives funds meant for someone else and passes them on; holds balances or wallets; issues stored value, vouchers or prepaid cards usable beyond its own shop; initiates payments from users' bank accounts; or shows users their bank account data.

**Regime.** Directive (EU) 2015/2366 ([PSD2](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L2366)), payment services listed in its Annex I; the E-Money Directive [2009/110/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0110) for stored value. Each member state has its own implementing act. Successor rules (PSD3 and a Payment Services Regulation) are proposed or adopted: look on the EUR-Lex page of PSD2 under "Document information" for an act that repeals it. **None:** PSD2 applies. **Found:** read its last articles for the start and the transition, use PSD2 until then, and check the exclusions below against the new text.

**Typical startup cases.**

| Model | Likely view | Why |
|---|---|---|
| Marketplace collects buyers' payments into its own account and later pays sellers | Payment service (money remittance or acquiring) unless an exclusion applies | Funds of others in the company's possession |
| A licensed provider collects and pays sellers directly; the platform only instructs | Usually outside | The company never holds funds |
| In-app wallet with a balance users can spend with third parties | E-money | Stored value accepted by others |
| Gift card valid only in the issuer's own shop | Possibly the limited network exclusion | Art. 3(k) |
| App that reads bank accounts or starts transfers | Account information or payment initiation service | Annex I, points 7 and 8 |

**Exclusions founders rely on, and their limits** (PSD2 Art. 3):

- **(b) Commercial agent:** payment transactions through an agent authorised by agreement to negotiate or conclude the sale or purchase on behalf of only the payer or only the payee. A platform acting for both sides does not fit. National regulators read this narrowly.
- **(j) Technical service providers:** services that support payment services without the provider ever entering into possession of the funds, such as data processing, IT and network provision. The moment funds are held, this is gone.
- **(k) Limited network:** instruments usable only in the issuer's premises or a limited network of providers, or for a very limited range of goods or services. Above a volume threshold the issuer must notify the regulator (Art. 37): check the figure and procedure nationally.
- **(l) Telecom operators:** purchases of digital content and voice services charged to the bill, within the limits per transaction and per subscriber and month written into Art. 3(l). Read them there.

**Routes.**

| Route | What it is | Notes |
|---|---|---|
| Use a licensed provider's marketplace or platform product | The provider holds and splits funds | The default at the start. See `payments-europe` |
| Agent of a payment institution | The company acts in the name of a licensed institution, which registers it | The institution is responsible and will audit the company |
| Small payment institution | A lighter national registration where the country offers it. PSD2 Art. 32 lets a member state exempt firms below an average monthly payment volume and sets the ceiling; each country may set a lower one (cookbook) | Works only in that country, no passport. Poland offers it through a register entry at KNF. Read the current limit on the regulator's page and compare it with the volume planned for the next twelve months |
| Full payment or e-money institution | Authorisation with capital, safeguarding, governance | Months and a compliance team. Passport across the EU |
| Exclusion | See above | Get the regulator's or a lawyer's written view. Do not self-certify |

**Regulators.** pl: KNF. de: BaFin. fr: ACPR. nl: DNB. ee: Finantsinspektsioon. uk: FCA, which registers small payment institutions below a monthly volume (cookbook; read the limit on the FCA's page).

**First call.** The payment provider's platform sales team (can their product hold and split the funds?), then a payments lawyer with the flow of funds diagram.

**Do not** take customers' money into the company account "for now".

## 2. Lending and deferred payment

**Trigger.** The company gives consumers credit, lets them pay later, arranges loans from others, or scores consumers for lenders.

**Regime.** Directive (EU) 2023/2225 on credit agreements for consumers ([text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023L2225)). It replaces Directive 2008/48/EC and applies through national laws: check that the country's act is in force and from which day agreements fall under it. Mortgage credit has its own directive. Lending to businesses is not harmonised: some countries license it, some do not.

**Deferred payment exclusion** (Art. 2(2)(h)): a supplier of goods or services giving the buyer time to pay is outside the directive where no third party offers or buys the credit, no interest or other charges apply (only limited late-payment charges), and the price is paid in full within 50 days of delivery. For large suppliers selling online the time limit is 14 days. A "pay later" product financed by a third party is consumer credit.

**Also check.** Creditworthiness scoring by AI is an Annex III area under the AI Act: `ai-act-check`. Credit intermediaries need registration in many countries. Whether a lender itself needs a licence is national.

**Regulators.** The financial supervisor or the consumer authority, depending on the country: ask which.

**Routes.** Partner with a licensed lender who is the creditor; stay within the supplier's own deferred payment exclusion; register as an intermediary; obtain a lending licence.

## 3. Investment and crowdfunding

**Trigger.** The company takes money from the public to invest; brings investors and companies together; gives personal investment recommendations; lets users copy trades; issues transferable securities, tokens included.

**Regime, to name to the lawyer.** MiFID II (Directive 2014/65/EU) for investment services; the Prospectus Regulation (EU) 2017/1129 for public offers; Regulation (EU) 2020/1503 for crowdfunding service providers; the AIFMD and national rules for funds. These are pointers: open the act before you rely on it.

**What decides it.** Is the thing a financial instrument; is advice personal; does the company handle client money; is the offer public.

**Routes.** Tied agent of an investment firm; a crowdfunding licence; general information without personal recommendations; an existing licensed platform.

**Regulators.** pl: KNF. de: BaFin. fr: AMF. nl: AFM. ee: Finantsinspektsioon. uk: FCA.

## 4. Crypto-assets

**Trigger.** Issuing or offering a token to the public; exchanging crypto for money or other crypto; holding customers' keys; operating a trading platform; executing or transmitting orders; advice or portfolio management; transfer services.

**Regime.** Regulation (EU) 2023/1114 (MiCA). Crypto-asset services need authorisation as a crypto-asset service provider from a national authority, with a passport across the EU. Firms already active under national law had a transitional period (Art. 143(3)); [ESMA's page](https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica) says whether it is over. A new firm needs the authorisation in any case.

**Outside MiCA, in outline** (recitals 10, 11 and 22, Art. 2(3), (4)): crypto-assets that are unique and not fungible with others; services provided in a fully decentralised manner without any intermediary; tokens that are already financial instruments, which fall under securities law instead. Each of these is argued over: large "NFT" series and partly decentralised arrangements may be in scope.

**Offers to the public.** An issuer of a crypto-asset other than a stablecoin publishes a white paper and notifies it. Exemptions exist, among them offers to a small number of persons per member state and small offers below a total value over 12 months (Art. 4(2), where both limits stand). Stablecoins (asset-referenced and e-money tokens) need authorised issuers.

**Countries.** pl: MiCA needs a national act that names the authority. Search [ISAP](https://isap.sejm.gov.pl/) for "kryptoaktywa" and open [KNF](https://www.knf.gov.pl/). An act in force: read which authority grants the authorisation and from when. None: there is nobody at home to grant it, so settle the route with a lawyer before you plan. de: BaFin. fr: AMF. nl: AFM. ee: Finantsinspektsioon. uk: outside MiCA; read on the FCA's page whether registration or full authorisation is needed for the activity, and from when.

**Routes.** Showing general data and education without exchange, custody or advice (cookbook); integrating an authorised provider who is the customer's counterparty; own authorisation.

**First call.** A lawyer with MiCA authorisations behind them. ESMA keeps the register of authorised providers: check any partner there.

## 5. Insurance

**Trigger.** The company sells, compares or recommends insurance; adds cover to its own product; administers policies or claims; or itself promises to pay if an uncertain event occurs (a "guarantee", "protection plan" or "cancellation cover" can be insurance).

**Regime, to name to the lawyer.** Carrying on insurance requires authorisation under Solvency II (Directive 2009/138/EC). Distribution, including by comparison websites and as an add-on, falls under the Insurance Distribution Directive (EU) 2016/97, which has a lighter category for ancillary intermediaries and an exclusion for small add-on cover under conditions (Art. 1(3)). Pointer: confirm conditions and amounts in the act.

**What decides it.** Who bears the risk; whether the customer pays a premium for the promise; whether the company steers the customer to a product.

**Routes.** An insurer underwrites and a licensed broker distributes; registration as an (ancillary) intermediary; a managing general agent structure; redesign the promise as a plain contractual refund within the company's own service.

**Regulators.** pl: KNF. de: BaFin, with registration of intermediaries through the chambers of commerce. fr: ACPR, with the ORIAS register. nl: AFM. ee: Finantsinspektsioon. uk: FCA.

## 6. Selling software to financial firms (DORA)

Regulation (EU) 2022/2554 applies to the types of financial entity listed in its Art. 2 and sets rules on their ICT third-party providers (EIOPA). A startup selling to a bank, insurer or payment firm is not supervised under DORA for that reason alone, but meets it in the contract: security questionnaires, incident reporting, audit and access rights, exit plans, sub-contracting limits (cookbook). Providers designated as critical are overseen directly; that is not a startup's situation.

Prepare: an ICT security description, an incident process, a list of sub-contractors, a business continuity note. `launch-readiness` and `data-processing-agreement` produce most of it.

## 7. Anti-money-laundering duties

Any company that is an "obliged entity" must identify customers, monitor transactions and report suspicions. Payment, e-money, crypto, lending and some investment and gaming firms are. The EU's single rulebook, Regulation (EU) [2024/1624](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1624), has its own start date in its last article: read it. Before that day the national act applies. A partner model usually leaves these duties with the licensed partner, who will pass requirements down by contract.

## 8. Worked example (made up)

A startup in Brno builds an app for psychologists: calendar, video, advance payment (after the cookbook's example).

| Fact | Area | View | Route chosen |
|---|---|---|---|
| Clients' payments arrive in the startup's account and are passed on after the session | Payments | Likely a payment service; the agent exclusion does not fit a platform serving both sides | A licensed provider collects and pays the psychologist directly |
| The description said "we will assess your level of depression" | Medical device | Claim suggests diagnosis | Claim removed; the app only books and connects |
| Session notes stored | Health data | GDPR Art. 9 | Explicit consent or another Art. 9 basis; impact assessment |

Two changes in a week, idea intact. In a real case the model still needs confirming. The company is invented.
