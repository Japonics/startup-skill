# Grant advisers and success fees

Load this when the founder asks whether to hire a grant consultant, has an offer on the table, or when a planned application is large enough that the question should be raised (EIC, the SMART path, or, as a rule of thumb, any grant larger than the company's yearly costs). The contract points below are a checklist for a conversation with a lawyer, not contract advice: a lawyer reads the adviser's contract before the founder signs it.

## Do you need one at all

Call documents are free and public, and the institution that runs the call answers questions about its own rules. The advisory board of the European Innovation Council reviewed the use of consultants and concluded that success in EIC calls is possible without them, that applicants stay responsible for their applications, and that in the Accelerator they defend the project before the jury themselves (https://eic.ec.europa.eu/news/eic-board-observations-use-consultants-eic-applications-2025-02-28_en).

Hire when: the application is large, the state-aid questions are unclear, or nobody on the team has several free weeks. Write it yourself when: the form has ten questions, the programme is small, or the programme wants the applicant's own words (NLnet).

## Free help first

| Who | What they do | Limits |
|---|---|---|
| The institution running the call | Answers on its own rules by phone, email or at open sessions | Does not judge your idea in advance |
| National Contact Points | Free advice on Horizon Europe and the EIC in every member state and associated country | Do not write the application |
| Enterprise Europe Network | Tells SMEs which EU funding fits | Same |
| Access2EIC | Materials and help for EIC applicants through cooperating contact points | Same |
| EIC business coaching | For applicants who pass the short proposal | Accelerator applicants only |
| University technology transfer office | Rights, licences, sometimes the application itself (EXIST) | Only for university-linked teams |
| In Poland: Innovation Coach (NCBR) | Helps a company new to research grants define a project | A programme of its own, with a recommendation at the end |

Source for the first five rows: https://eic.ec.europa.eu/do-you-need-help_en and the Board's observations.

## What the EIC Board tells applicants to check

In our words, from the Board's summary: know your own capabilities so you buy only what you lack; compare several offers; check that the consultant follows the EIC's Code of Conduct for consultants; look for expertise in your sector; be careful with exclusivity clauses; read the clauses on intellectual property; look hard at how the success fee is built.

## The first conversation

A good adviser asks about the project before quoting: what you are building, at what stage, for how much, and whether the own share exists. Then they say which criterion is weakest. Questions to ask them:

1. Which call does our project fit, and why that one?
2. On which criteria might we lose points?
3. How many applications in this scheme has the person writing ours written, and how many were funded?
4. What do we prepare ourselves, and how many hours will it take?
5. What do we pay if the application fails, if we withdraw, and if it succeeds?
6. Do you help with settling the grant, and what does that cost?
7. Will your company be a contractor or supplier in the project?

With question 3, ask for two clients to call. Ask those clients how the settlement went: that is where inflated promises come to light.

Score the offer: `python3 scripts/cookbook_tool.py run grant-adviser answers=y,y,y,p,y,n,y,y,y,p` (ten answers: yes, partly, no).

## Fee models

Three models: a fixed fee for the application, a commission on the result (success fee), or both. A success fee in itself is normal. What matters is the base and the moment.

Invented example, amounts in thousand euro: a grant of 100, a fixed fee of 3, a 5% commission. The project goes badly and only 60 is settled.

| Commission based on | Due | Commission | Adviser receives in total |
|---|---|---|---|
| Amount awarded | After the grant agreement is signed | 5% of 100 = 5, whatever happens | 8 |
| Amount paid out | In parts after each transfer | 5% of 60 = 3 | 6 |

The difference arrives at the worst moment for the company. Prefer "paid out, after the money arrives".

Ask whether the fee can be charged to the project. Do not assume so: the call rules decide. A success fee is usually not an eligible cost, so it is paid from other money. An adviser whose fee is a percentage of a tax credit the team could claim alone (a first WBSO application) is expensive help.

## Contract checklist (for the lawyer)

- **Scope**: the application only, or also corrections after comments, an appeal, the settlement and reports.
- **Deadline**: a complete version, for example, seven days before the call closes.
- **Commission**: on money paid out, after it arrives; a cap in euro.
- **Withdrawal**: what is owed if the company pulls out before submission and after it. No penalty for declining a grant whose final terms the company cannot accept.
- **Access**: the account in the application system belongs to the company; the adviser gets permissions. The company keeps a copy of everything sent.
- **Confidentiality and data protection**: what happens to the documents handed over.
- **IP**: nothing in the application or the project passes to the adviser.
- **Exclusivity**: none, or limited to this call.
- **The person**: the name of whoever writes.
- **Liability**: who answers for errors in the application.
- **Conflict of interest**: whether the adviser or a related company will be a supplier in the project.

## The founder's part

Promises in the application become obligations in the agreement. If someone writes in five jobs and two patents, the company has to show them. The founder reads every page before submission and asks of each target: can we reach it, and how will we prove it? The company is the applicant, so questions about untrue data come to the company.

## Warning signs

Three end the conversation at once, in any country:

1. **A guaranteed grant.** Nobody can promise the result of a competitive evaluation.
2. **A request to sign something you cannot see in full.**
3. **A suggestion to inflate costs, the TRL, jobs or any other figure.**

Others that call for caution:

- **Fees up front with nothing owed back**, before the adviser has said whether the project fits.
- **A payment "for processing" to someone claiming to be a public office.** PARP states that it charges nothing for an application or an award and has warned about fraudsters posing as the agency (confirm on parp.gov.pl in a browser). The Lithuanian startup visa programme issues a similar warning. Hang up and call the number on the institution's own site.
- **Claimed inside contacts, pressure, secrecy**, or advice not to talk to the free advisers.
- **Exclusivity demanded at the first meeting.**
- **A project invented to fit the call.**
- **The adviser as contractor in the project.** This can break the rules on choosing suppliers.
- **The adviser holds the only login** to the application system.
- **Submission planned for the last day.**
- **A commission on the amount awarded**, or a penalty if the company declines the grant.

## When to see a lawyer

Before signing an adviser's contract with a success fee, whatever the size of the grant, and above all when the adviser will also be a supplier. Bring: the offer, the draft contract, the call rules on eligible costs and supplier selection, and the planned budget.
