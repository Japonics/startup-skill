# Estonia, Latvia and Lithuania

Load this when the founder has or wants a company in one of the three Baltic states, or mentions e-Residency. No amounts, rates or dates here: open the official page, read the items under "Read there now", and record "read on <date>, at <url>". A tax adviser has to check anything that touches tax residence: say so whenever it comes up.

## First question: a company, a place to live or a grant

The three countries compete with simple paperwork. Public money is smaller than in Germany or France, and nearly all of it needs a local company with real activity in the country. Run the decision tool before anything else:

`python3 scripts/cookbook_tool.py run estonia-and-baltics-programmes answers=3,4`

A founder who lives and works elsewhere, with customers elsewhere, usually ends at "start where you live". An Estonian company managed from another country may owe tax in that country. That question belongs to `startup-taxes-europe` and a tax adviser.

## e-Residency is not a funding route

e-Residency is a state-issued digital identity for signing and for running an Estonian company online (https://www.e-resident.gov.ee/). It gives no right to live in Estonia, no tax residence and no priority for grants. An e-resident's company can apply only if it meets the same conditions, and those (results used in Estonia, applying in Estonian) are the hard part for a remote founder.

## Estonia

### EIS Development Grant (Arendusosak)

- **Run by**: EIS, the Estonian Business and Innovation Agency.
- **Money**: a grant covering part of the cost of development services, and in the current version also of hiring development staff.
- **Takes**: an own share; de minimis room; a limited number of applications per company.
- **For**: an SME in the Estonian Business Register developing an innovative solution in one of the national focus areas (TAIE), lacking the knowledge or resources to do it alone.
- **Pays for**: prototypes; development, testing and demonstration; feasibility studies; patent and design protection; certification and metrology. Bought from qualified providers such as universities, laboratories, engineering and IT service companies, patent attorneys.
- **Conditions**: results used in the company's Estonian operations, benefit to the Estonian economy, the applicant owns the resulting IP.
- **How applying works**: continuous, in Estonian only, through the E-toetus system.
- **Typical mistakes**: no activity in Estonia beyond the registration; a provider that does not meet the competence rules; the de minimis ceiling; an application in English.
- **Open**: https://eis.ee/en/services/development-grant/ and the grant regulation linked there.
- **Read there now**: status label; maximum and own share; advance or reimbursement; processing time.

### EIS Start-up Grant

- **Money**: a grant at a standard rate for starting a business, with an own share.
- **For**: very young small companies with little turnover, whose owners have no other company in the same field.
- **Takes**: targets for turnover and at least one job at the end of the project. Missing them has consequences: read which.
- **How applying works**: in rounds. A consultation and written assessment at the regional development centre comes first and takes weeks, so start it before the round opens.
- **Open**: https://eis.ee/en/services/start-up-grant/
- **Read there now**: the status label (it was closed when this file was written); turnover limits; targets; round dates.

### Others in Estonia

- **Tehnopol Accelerator**, Tallinn: formerly an incubator, now with tracks for deep tech and space (ESA BIC Estonia), and export and investment-readiness programmes. https://www.tehnopol.ee/en/
- **Startup Estonia**: the state team that runs the startup visa, a startup database and free model documents. It says itself that it does not fund startups. A good first email. https://startupestonia.ee/
- **EIC Pre-Accelerator**: the Baltic states are on its list of eligible countries. For deep tech this is the larger grant: `references/eu-programmes.md`.

## Latvia

Run by LIAA, the investment and development agency. All of it on one page: https://liaa.business.gov.lv/en/support-opportunities/ideas-and-start-ups

| Programme | Money or help | For |
|---|---|---|
| Idea Cup | A contest with training, mentoring and small cash prizes | Individuals with a business idea |
| Business pre-incubation | Consultations, training, mentoring; no cash | Young, innovative, export-minded companies |
| Support for start-ups | Tax relief and part of the pay of highly qualified employees | SMEs with an investment from a qualified venture investor, or with a product first customers can already test |
| Innovation vouchers | Part or all of the cost of feasibility studies, research, design, IP protection, certification | SMEs developing a new product with a scientific institution or specialist provider |
| Support for science-intensive start-ups | A share of development costs: pay, outsourcing, prototypes, events | Young companies building on technology from a registered scientific institution, with rights to it |
| Start-up loan (Altum, the state development bank, https://www.altum.lv/en/) | A loan | New businesses |

Most of it is de minimis aid, non-cash help included.

**Read there now**: which lines are open and until when; share and ceiling; maximum company age; how a "qualified" investor is defined.

## Lithuania

- **Innovation Agency Lithuania** runs the state's startup support and **Startup Lithuania** (https://www.startuplithuania.com/), the national facilitator: database, events, advice, newsletter. New state-funded programmes are announced there; read whether a call for startups is open or only the project as such has been announced.
- The state development bank gives loans and guarantees: ask Startup Lithuania for the current contact.

## Startup visas for founders from outside the EU

| Country | What is judged | Note |
|---|---|---|
| Estonia, https://startupestonia.ee/startup-visa/ | A technology-based, innovative, scalable business with a first version and first results | A self-test on the page. Also covers hiring from outside the EU |
| Latvia | An innovative idea and a plan | The official page did not open for this skill: ask LIAA or the migration office |
| Lithuania, https://startupvisalithuania.com/ | Idea, team, an online interview, then a committee | The assessment is free, and the programme warns about people who charge for it in its name |

## Typical mistakes

- Registering an Estonian company for a grant while living and working elsewhere.
- Counting non-cash support (pre-incubation, mentoring) as free of the de minimis ceiling.
- Relying on a programme name from an old page: check the status label on the agency's page.
- Paying for a company before checking which bank will open an account.

## When a specialist is needed

Before registering a company in a country where the founder does not live: a tax adviser in the country of residence, with the list of where each founder lives and works, where customers are, and where decisions are taken.
