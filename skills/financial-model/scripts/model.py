"""The model itself: assumptions, plans and the monthly lines, each written once.

Every line is one formula in a small spreadsheet-like notation, calculated here in Python. build_model.py is the command to run.

How a formula reads:
    {cash}  this month      {cash@prev} last month (month 0 is the opening position)      {cash@-12} twelve months ago
    {due@row}  all 36 months, for INDEX      [price]  an assumption      ~start~  a field of the plan line
    {pay#}  sum of all plan lines      {pay#team=product} of those with that field      {other#*cost_share} weighted by a field
"""
import datetime
import math
import re

MONTHS = 36
SCENARIOS = [("base", "Base"), ("low", "Low"), ("no_raise", "No raise")]

# key, label, unit (money cents quantity percent months count switch month), default, lowest, highest, how to choose it. "read": read at the authority, never guessed.
BIG = 1e10
ASSUMPTIONS = [
    ("Opening position (the bank and the books on the day before month 1)", [
        ("opening_cash", "Cash in the bank", "money", None, -BIG, BIG, "Bank statement"),
        ("opening_receivables", "Customers owe us, with VAT", "money", 0, 0, BIG, "Invoices out; assumed paid in month 1"),
        ("opening_payables", "We owe suppliers and other creditors", "money", 0, 0, BIG, "Assumed paid in month 1"),
        ("opening_vat", "VAT owed (a refund due to us: minus)", "money", 0, -BIG, BIG, "Accountant; assumed settled in month 1"),
        ("opening_payroll", "Payroll tax and contributions owed", "money", 0, 0, BIG, "Accountant; assumed paid in month 1"),
        ("opening_assets", "Equipment and capitalised development, book value", "money", 0, 0, BIG, "Books"),
        ("opening_deferred", "Paid in advance by customers, not yet earned", "money", 0, 0, BIG, "Yearly contracts already invoiced: the part still to deliver, net of VAT"),
    ]),
    ("Subscriptions", [
        ("opening_customers", "Paying customers on monthly plans today", "count", 0, 0, BIG, "Billing system, not sign-ups"),
        ("opening_annual", "Paying customers on yearly plans today", "count", 0, 0, BIG, "Assumed to fall due evenly over the first year"),
        ("launch_month", "First month in which new customers can pay", "month", 1, 1, 36, "1 if already selling"),
        ("new_first", "New customers in the first month of sales", "count", 0, 0, BIG, "Average of the last three months"),
        ("new_growth", "Growth of new customers a month", "percent", 0, -50, 100, "Compare with your own history below"),
        ("new_max", "Most new customers a month the team can win and set up", "count", 1000000, 0, BIG, "People x deals each closes a month. Stops the curve"),
        ("churn", "Monthly customers who leave each month", "percent", 0, 0, 100, "Counted: see unit economics"),
        ("price", "Price a customer a month, net of VAT", "cents", 0, 0, BIG, "Average really paid, after discounts"),
        ("price_increase", "Price increase a year", "percent", 0, -50, 100, "Only if the contract allows it"),
        ("annual_share", "New customers who pay a year in advance", "percent", 0, 0, 100, "Counted"),
        ("annual_discount", "Discount for paying a year in advance", "percent", 0, 0, 90, "Your price list"),
        ("annual_renewal", "Yearly contracts that renew", "percent", 0, 0, 100, "Unknown before the first renewal round: say so"),
    ]),
    ("Usage", [
        ("uses", "Uses per customer a month", "quantity", 0, 0, BIG, "Requests, documents, minutes: from the logs"),
        ("billed_share", "Uses charged on top of the subscription", "percent", 0, 0, 100, "0 if usage is included"),
        ("use_price", "Price of one charged use, net of VAT", "cents", 0, 0, BIG, "Price list"),
    ]),
    ("Cost of serving customers", [
        ("cost_per_use", "AI and hosting cost of one use", "cents", 0, 0, BIG, "Provider's price page x tokens or seconds in the logs"),
        ("hosting_fixed", "Hosting and tools, fixed a month", "money", 0, 0, BIG, "Invoices"),
        ("hosting_customer", "Hosting, storage, messages per customer a month", "cents", 0, 0, BIG, "Invoices / customers"),
        ("payment_fee", "Payment fees, share of the invoiced amount", "percent", 0, 0, 30, "Provider's price page"),
        ("acquisition_cost", "Paid marketing per new customer", "cents", 0, 0, BIG, "Ad and event spend / new customers from it"),
    ]),
    ("People and other costs", [
        ("pay_rise", "Pay rise a year", "percent", 0, 0, 50, "Expect one; month 13 is the first"),
        ("payroll_later", "Part of the pay cost that is due next month", "percent", 0, 0, 100, "Withheld tax and contributions: from a payslip or the accountant"),
        ("hire_delay", "New hires start later by", "months", 0, 0, 24, "Notice periods are long in Europe"),
        ("cost_overrun", "Other costs higher than planned by", "percent", 0, -50, 200, "For the low scenario"),
    ]),
    ("Getting paid and paying", [
        ("late_share", "Invoices paid later than the month they are issued", "percent", 0, 0, 100, "Receivables list. Card payments: 0"),
        ("late_months", "Late invoices are paid after", "months", 1, 0, 12, "Real days to payment, not the terms"),
        ("supplier_months", "We pay suppliers after", "months", 0, 0, 6, "0 for cards and subscriptions"),
    ]),
    ("VAT (read the rules at the authority; ask the accountant)", [
        ("vat_sales_rate", "VAT rate on sales, average", "percent", 0, 0, 40, "read"),
        ("vat_sales_share", "Sales on which we charge VAT", "percent", 0, 0, 100, "Without reverse charge, exports and exempt sales"),
        ("vat_buy_rate", "VAT rate on purchases, average", "percent", 0, 0, 40, "read"),
        ("vat_buy_share", "Purchases with VAT that we can deduct", "percent", 0, 0, 100, "Not salaries, not reverse charge. Exempt company: 0, and enter costs with VAT"),
        ("vat_period", "VAT period, months", "period", 1, 1, 12, "read"),
        ("vat_pay_lag", "VAT is paid after the period ends by", "months", 1, 0, 6, "read"),
        ("vat_refund_lag", "A refund arrives after the period ends by", "months", 3, 0, 24, "read"),
    ]),
    ("Corporate income tax, simplified", [
        ("tax_rate", "Tax rate on profit", "percent", 0, 0, 60, "read"),
        ("tax_losses", "Losses from earlier years that may still be used", "money", 0, 0, BIG, "Tax return"),
        ("tax_loss_limit", "Part of a year's profit that old losses may cover", "percent", 100, 0, 100, "read"),
        ("tax_year_end", "Last calendar month of the tax year", "month", 12, 1, 12, "Articles of association or registration"),
        ("tax_pay_lag", "Tax is paid after the year ends by", "months", 3, 0, 24, "read"),
    ]),
    ("Accounting choices", [
        ("asset_life", "Equipment is written off over", "months", 36, 1, 120, "Accountant"),
        ("dev_share", "Product team pay booked as an asset", "percent", 0, 0, 100, "0 unless the accountant confirms the conditions. Does not change cash"),
        ("dev_life", "Capitalised development is written off over", "months", 60, 1, 120, "Accountant"),
    ]),
    ("Funding switches and reserve", [
        ("round_on", "Unsigned rounds and loans arrive (1 yes, 0 no)", "switch", 1, 0, 1, "0 in the no-raise scenario"),
        ("round_delay", "Unsigned rounds and loans arrive later by", "months", 0, 0, 24, "Hires marked 'needs the round' move with it"),
        ("grant_on", "Unsigned grants arrive (1 yes, 0 no)", "switch", 1, 0, 1, "0 until the agreement is signed is the honest default"),
        ("grant_delay", "Grant payments arrive later by", "months", 0, 0, 24, "Ask a past winner how long it really took"),
        ("cash_reserve", "Cash we never want to go below", "money", 0, 0, BIG, "Three months of costs is a rule of thumb"),
        ("use_from", "Use of funds: first month", "month", 1, 1, 36, "The month the round arrives"),
        ("use_months", "Use of funds: number of months", "months", 18, 1, 36, "How long the round has to last"),
    ]),
]
SPEC = {row[0]: row for _, group in ASSUMPTIONS for row in group}

TEAMS = ["product", "sales", "service", "admin"]
CATEGORIES = ["marketing", "technology", "professional", "office", "other", "equipment"]
KINDS = ["equity", "loan", "convertible"]
YES = ["yes", "no"]
STATUS = ["known", "assumed", "unknown"]
# table: (title, spare lines, [(field, label, unit, required, lowest, highest)])
TABLES = {
    "other_revenue": ("Services and one-off sales", 2, [
        ("amount", "Amount in first month", "money", True, 0, BIG), ("growth", "Growth a month", "percent", False, -100, 100),
        ("start", "First month", "month", True, 1, 36), ("end", "Last month (blank: goes on)", "month", False, 1, 36),
        ("cost_share", "Direct cost, share of sales", "percent", False, 0, 500)]),
    "headcount": ("People: roles, never names", 5, [
        ("team", "Team", TEAMS, True, 0, 0), ("people", "People", "count", True, 0, 1000), ("pay", "Gross pay a month each", "money", True, 0, BIG),
        ("employer", "Employer's cost on top", "percent", True, 0, 200), ("start", "First month (1: already here)", "month", True, 1, 36),
        ("end", "Last month (blank: stays)", "month", False, 1, 36), ("hire_cost", "One-off cost of hiring", "money", False, 0, BIG),
        ("needs_round", "Only if the round comes", YES, True, 0, 0)]),
    "costs": ("Other costs and equipment, net of VAT", 5, [
        ("category", "Category", CATEGORIES, True, 0, 0), ("amount", "Amount a month", "money", True, 0, BIG),
        ("growth", "Growth a year", "percent", False, -100, 300), ("start", "First month", "month", True, 1, 36),
        ("end", "Last month (same as first: one-off)", "month", False, 1, 36), ("needs_round", "Only if the round comes", YES, True, 0, 0)]),
    "grants": ("Grants that repay costs", 2, [
        ("total", "Grant, whole amount", "money", True, 0, BIG), ("rate", "Share of eligible costs it covers", "percent", True, 1, 100),
        ("start", "Project starts", "month", True, 1, 36), ("end", "Project ends", "month", True, 1, 60),
        ("advance", "Paid in advance", "percent", False, 0, 100), ("retained", "Held back until the end", "percent", False, 0, 100),
        ("interval", "We report every (months)", "count", True, 1, 36), ("delay", "Money comes after a report by", "months", True, 0, 24),
        ("final_delay", "Last part comes after the end by", "months", True, 0, 36), ("signed", "Agreement signed", YES, True, 0, 0)]),
    "funding": ("Rounds, loans and convertibles", 2, [
        ("kind", "Kind", KINDS, True, 0, 0), ("amount", "Amount", "money", True, 0, BIG), ("month", "Month it arrives (0: already here)", "month0", True, 0, 36),
        ("fee", "Legal and other costs of the deal", "percent", False, 0, 50), ("interest", "Interest a year", "percent", False, 0, 100),
        ("grace", "Loan: months before repayment", "months", False, 0, 60), ("term", "Loan: repaid over (months)", "months", False, 0, 240),
        ("converts", "Convertible: turns into shares in month", "month", False, 1, 36),
        ("matures", "Convertible: falls due in month", "month", False, 1, 240), ("signed", "Signed", YES, True, 0, 0)]),
}

ON = 'OR(~needs_round~<>"yes",[round_on]=1)'
SHIFT = 'IF(~needs_round~="yes",[round_delay],0)'
FUNDED = 'OR(~signed~="yes",[round_on]=1)'
ARRIVES = '~month~+IF(~signed~="yes",0,[round_delay])'
GRANTED = 'AND(~start~>0,OR(~signed~="yes",[grant_on]=1))'
LATE = "~delay~+[grant_delay]"

# (key, label, formula, options). open: month 0. early: months 1 to 12 where the usual formula would look before month 1.
# table: one line per plan line. as: format. sum: the kind of cell. flow: False for a level that a year does not add up.
LINES = [
    ("Months", [
        ("m", "Month", None, {"as": "int"}),
        ("date", "Calendar month", "EDATE([start],{m}-1)", {"as": "month"}),
    ]),
    ("Profit and loss", [
        ("rev_sub", "Subscriptions", "{bill_monthly}+{rev_annual}", {}),
        ("rev_use", "Usage", "{used}*[billed_share]*[use_price]", {}),
        ("rev_other", "Services and one-off sales", "{other#}", {}),
        ("revenue", "Revenue", "{rev_sub}+{rev_use}+{rev_other}", {"sum": 1}),
        ("c_use", "AI and hosting for use", "{used}*[cost_per_use]", {}),
        ("c_host", "Hosting", "[hosting_fixed]+{average}*[hosting_customer]", {}),
        ("c_fee", "Payment fees", "{invoiced}*[payment_fee]", {}),
        ("c_other", "Direct cost of services and one-off sales", "{other#*cost_share}", {}),
        ("p_service", "People: support and delivery", "{pay#team=service}", {}),
        ("gross", "Gross profit", "{revenue}-{c_use}-{c_host}-{c_fee}-{c_other}-{p_service}", {"sum": 1}),
        ("grant_income", "Grant income (as the costs are incurred)", "{g_income#}", {}),
        ("p_product", "People: product, without what is capitalised", "{pay#team=product}-{dev}", {}),
        ("p_sales", "People: sales and marketing", "{pay#team=sales}", {}),
        ("p_admin", "People: management and office", "{pay#team=admin}", {}),
        ("c_marketing", "Marketing", "{cost#category=marketing}+{new}*[acquisition_cost]", {}),
        ("c_technology", "Technology for the team", "{cost#category=technology}", {}),
        ("c_professional", "Accountant, lawyer, advisers", "{cost#category=professional}", {}),
        ("c_office", "Office", "{cost#category=office}", {}),
        ("c_misc", "Other, with one-off costs of hiring", "{cost#category=other}+{hiring#}", {}),
        ("ebitda", "Result before depreciation, interest and tax (EBITDA)", "{gross}+{grant_income}-{p_product}-{p_sales}-{p_admin}-{c_marketing}-{c_technology}-{c_professional}-{c_office}-{c_misc}", {"sum": 1}),
        ("depreciation", "Depreciation and amortisation", "{dep_run}+{dev_run}+IF({m}<=[asset_life],[opening_assets]/[asset_life],0)", {}),
        ("interest", "Interest", "{f_interest#}", {}),
        ("fees", "Costs of raising money", "{f_fee#}", {}),
        ("ebt", "Result before tax", "{ebitda}-{depreciation}-{interest}-{fees}", {"sum": 1}),
        ("tax", "Corporate income tax", "IF({year_end}=1,(MAX(0,{ytd})-{loss_used})*[tax_rate],0)", {}),
        ("net", "Net result", "{ebt}-{tax}", {"sum": 1}),
    ]),
    ("Cash flow", [
        ("in_customers", "From customers, with VAT", "{invoiced}*(1-[late_share])+IF({m}>[late_months],INDEX({invoiced@row},{m}-[late_months])*[late_share],0)+IF({m}=1,[opening_receivables],0)", {}),
        ("in_grants", "From grants", "{g_cash#}", {}),
        ("out_suppliers", "To suppliers, with VAT", "-IF({m}>[supplier_months],INDEX({bought@row},{m}-[supplier_months]),0)-IF({m}=1,[opening_payables],0)", {}),
        ("out_people", "To employees and for payroll tax", "-{payroll}*(1-[payroll_later])-{owe_payroll@prev}", {}),
        ("out_vat", "VAT paid (minus) or refunded", "-IF({m}>[vat_pay_lag],MAX(0,INDEX({vat_due@row},{m}-[vat_pay_lag])),0)-IF({m}>[vat_refund_lag],MIN(0,INDEX({vat_due@row},{m}-[vat_refund_lag])),0)-IF({m}=1,[opening_vat],0)", {}),
        ("out_tax", "Corporate income tax", "-IF({m}>[tax_pay_lag],INDEX({tax@row},{m}-[tax_pay_lag]),0)", {}),
        ("operating", "Cash from running the company", "{in_customers}+{in_grants}+{out_suppliers}+{out_people}+{out_vat}+{out_tax}", {"sum": 1}),
        ("in_equity", "Equity", "{f_draw#kind=equity}", {}),
        ("in_loans", "Loans and convertibles received", "{f_draw#kind=loan}+{f_draw#kind=convertible}", {}),
        ("out_loans", "Loans repaid", "-{f_repay#kind=loan}", {}),
        ("out_interest", "Interest and costs of raising money", "-{f_interest#kind=loan}-{fees}", {}),
        ("cash", "Cash at the end of the month", "{cash@prev}+{operating}+{in_equity}+{in_loans}+{out_loans}+{out_interest}", {"sum": 1, "open": "[opening_cash]", "flow": False}),
        ("state", "Of which owed to the state", "MAX(0,{owe_vat})+{owe_payroll}+{owe_tax}", {"open": "MAX(0,{owe_vat})+{owe_payroll}+{owe_tax}", "flow": False}),
        ("broke", "Cash has run out (1 yes)", "IF(OR({broke@prev}=1,{cash}<-0.5),1,0)", {"open": "IF({cash}<-0.5,1,0)", "as": "int", "flow": False}),
        ("under", "Cash has been below the reserve (1 yes)", "IF(OR({under@prev}=1,{cash}<[cash_reserve]-0.5),1,0)", {"open": "0", "as": "int", "flow": False}),
    ]),
    ("Balance sheet", [
        ("b_cash", "Cash", "{cash}", {"open": "{cash}", "flow": False}),
        ("b_customers", "Customers owe us", "{b_customers@prev}+{invoiced}-{in_customers}", {"open": "[opening_receivables]", "flow": False}),
        ("b_grants", "Grants owed to us", "MAX(0,{grant_net})", {"open": "0", "flow": False}),
        ("b_vat", "VAT owed to us", "MAX(0,-{owe_vat})", {"open": "MAX(0,-{owe_vat})", "flow": False}),
        ("b_assets", "Equipment and capitalised development", "{b_assets@prev}+{cost#category=equipment}+{dev}-{depreciation}", {"open": "[opening_assets]", "flow": False}),
        ("assets", "Assets", "{b_cash}+{b_customers}+{b_grants}+{b_vat}+{b_assets}", {"open": "{b_cash}+{b_customers}+{b_grants}+{b_vat}+{b_assets}", "sum": 1, "flow": False}),
        ("b_suppliers", "We owe suppliers", "{b_suppliers@prev}+{bought}+{out_suppliers}", {"open": "[opening_payables]", "flow": False}),
        ("b_payroll", "We owe payroll tax and contributions", "{owe_payroll}", {"open": "{owe_payroll}", "flow": False}),
        ("b_owevat", "We owe VAT", "MAX(0,{owe_vat})", {"open": "MAX(0,{owe_vat})", "flow": False}),
        ("b_tax", "We owe corporate tax", "{owe_tax}", {"open": "{owe_tax}", "flow": False}),
        ("b_deferred", "Paid in advance by customers (deferred revenue)", "{b_deferred@prev}+{bill_annual}-{rev_annual}", {"open": "[opening_deferred]", "flow": False}),
        ("b_granted", "Grants received in advance", "MAX(0,-{grant_net})", {"open": "0", "flow": False}),
        ("b_loans", "Loans", "{f_balance#kind=loan}", {"open": "{f_balance#kind=loan}", "flow": False}),
        ("b_convertibles", "Convertibles, with interest", "{f_balance#kind=convertible}", {"open": "{f_balance#kind=convertible}", "flow": False}),
        ("debts", "Liabilities", "{b_suppliers}+{b_payroll}+{b_owevat}+{b_tax}+{b_deferred}+{b_granted}+{b_loans}+{b_convertibles}", {"open": "{b_suppliers}+{b_payroll}+{b_owevat}+{b_tax}+{b_deferred}+{b_granted}+{b_loans}+{b_convertibles}", "sum": 1, "flow": False}),
        ("equity", "Equity (opening, plus money for shares, plus results)", "{equity@prev}+{in_equity}+{f_repay#kind=convertible}+{net}", {"open": "{assets}-{debts}", "sum": 1, "flow": False}),
        ("check", "Check: assets - liabilities - equity (must be 0)", "ROUND({assets}-{debts}-{equity},2)", {"open": "ROUND({assets}-{debts}-{equity},2)", "as": "cents", "flow": False, "kind": "check"}),
    ]),
    ("Numbers investors ask for", [
        ("customers", "Paying customers", "{monthly}+{annual}", {"open": "{monthly}+{annual}", "as": "number", "flow": False}),
        ("mrr", "Monthly recurring revenue (MRR)", "{monthly}*{price_now}+{rev_annual}", {"flow": False}),
        ("arr", "Yearly recurring revenue (MRR x 12)", "{mrr}*12", {"flow": False}),
        ("arpa", "Recurring revenue per customer", "IF({customers}>0,{mrr}/{customers},0)", {"as": "cents", "flow": False}),
        ("margin", "Gross margin", "IF({revenue}>0,{gross}/{revenue},0)", {"as": "percent", "flow": False}),
        ("cac", "Sales and marketing cost per new customer", "IF({new}>0,({p_sales}+{c_marketing})/{new},0)", {"flow": False}),
        ("payback", "Months until a customer has paid that back", "IF({arpa}*{margin}>0,{cac}/({arpa}*{margin}),0)", {"as": "number", "flow": False}),
        ("team", "People", "{head#}", {"open": "{head#}", "as": "number", "flow": False}),
        ("burn", "Net burn (cash used without new funding)", "-({cash}-{cash@prev}-{in_equity}-{in_loans})", {}),
        ("burn3", "Net burn, average of three months", "({burn}+{burn@-1}+{burn@-2})/3", {"early": "{burn}", "early_to": 2, "flow": False}),
        ("runway", "Runway at that burn, without money owed to the state, months (0: not burning)", "IF({burn3}<=0,0,MAX(0,{cash}-{state})/{burn3})", {"as": "number", "flow": False}),
    ]),
    ("Working: customers and billing", [
        ("new", "New customers", "IF({m}<[launch_month],0,MIN([new_max],[new_first]*(1+[new_growth])^({m}-[launch_month])))", {"as": "number"}),
        ("price_now", "Price a month", "[price]*(1+[price_increase])^INT(({m}-1)/12)", {"as": "cents", "flow": False}),
        ("left", "Monthly customers who left", "{monthly@prev}*[churn]", {"as": "number"}),
        ("monthly", "Customers on monthly plans", "{monthly@prev}-{left}+{new}*(1-[annual_share])", {"open": "[opening_customers]", "as": "number", "flow": False}),
        ("signed", "Yearly contracts started or renewed", "{new}*[annual_share]+{signed@-12}*[annual_renewal]", {"early": "{new}*[annual_share]+[opening_annual]/12*[annual_renewal]", "early_to": 12, "as": "number"}),
        ("annual", "Customers on yearly plans", "{annual@prev}+{signed}-{signed@-12}", {"early": "{annual@prev}+{signed}-[opening_annual]/12", "early_to": 12, "open": "[opening_annual]", "as": "number", "flow": False}),
        ("average", "Customers, average in the month", "({monthly@prev}+{monthly}+{annual@prev}+{annual})/2", {"as": "number", "flow": False}),
        ("bill_monthly", "Invoiced: monthly plans", "({monthly@prev}+{monthly})/2*{price_now}", {}),
        ("bill_annual", "Invoiced: yearly plans, the whole year at once", "{signed}*12*{price_now}*(1-[annual_discount])", {}),
        ("annual_run", "Earned from new yearly contracts, one twelfth a month", "{annual_run@prev}+{bill_annual}/12-{bill_annual@-12}/12", {"early": "{annual_run@prev}+{bill_annual}/12", "early_to": 12, "open": "0", "flow": False}),
        ("rev_annual", "Earned from yearly plans", "{annual_run}+IF({m}<=12,[opening_deferred]*(13-{m})/78,0)", {}),
        ("used", "Uses", "{average}*[uses]", {"as": "int"}),
        ("other", "Service or one-off sale", "IF(AND(~start~>0,{m}>=~start~,OR(~end~=0,{m}<=~end~)),~amount~*(1+~growth~)^({m}-~start~),0)", {"table": "other_revenue"}),
        ("billed", "Invoiced, net of VAT", "{bill_monthly}+{bill_annual}+{rev_use}+{rev_other}", {}),
        ("vat_out", "VAT on sales", "{billed}*[vat_sales_rate]*[vat_sales_share]", {}),
        ("invoiced", "Invoiced, with VAT", "{billed}+{vat_out}", {}),
    ]),
    ("Working: people and purchases", [
        ("head", "People", f'IF(AND(~start~>0,{ON},{{m}}>=~start~+IF(~start~>1,[hire_delay],0)+{SHIFT},OR(~end~=0,{{m}}<=~end~+IF(~start~>1,[hire_delay],0)+{SHIFT})),~people~,0)', {"table": "headcount", "as": "number", "open": f"IF(AND(~start~=1,{ON},{SHIFT}=0),~people~,0)", "flow": False}),
        ("pay", "Pay with employer's cost", "{head}*~pay~*(1+~employer~)*(1+[pay_rise])^INT(({m}-1)/12)", {"table": "headcount"}),
        ("hiring", "One-off cost of hiring", "MAX(0,{head}-{head@prev})*~hire_cost~", {"table": "headcount"}),
        ("payroll", "All pay with employer's cost", "{pay#}", {}),
        ("owe_payroll", "Payroll tax and contributions due next month", "{payroll}*[payroll_later]", {"open": "[opening_payroll]", "flow": False}),
        ("dev", "Product pay booked as an asset", "{pay#team=product}*[dev_share]", {}),
        ("cost", "Cost", f'IF(AND(~start~>0,{ON},{{m}}>=~start~+{SHIFT},OR(~end~=0,{{m}}<=~end~+{SHIFT})),~amount~*(1+~growth~)^INT(({{m}}-1)/12)*(1+[cost_overrun]),0)', {"table": "costs"}),
        ("buy", "Purchases, net of VAT", "{c_use}+{c_host}+{c_fee}+{c_other}+{new}*[acquisition_cost]+{hiring#}+{cost#}", {}),
        ("vat_in", "VAT on purchases that we deduct", "{buy}*[vat_buy_rate]*[vat_buy_share]", {}),
        ("bought", "Purchases, with VAT", "{buy}+{vat_in}", {}),
    ]),
    ("Working: VAT and corporate tax", [
        ("cal", "Number of the calendar month", "MONTH({date})", {"as": "int", "flow": False}),
        ("vat_end", "A VAT period ends (1 yes)", "IF(MOD({cal},[vat_period])=0,1,0)", {"open": "1", "as": "int"}),
        ("vat_pot", "VAT collected in this period so far", "IF({vat_end@prev}=1,0,{vat_pot@prev})+{vat_out}-{vat_in}", {"open": "0", "flow": False}),
        ("vat_due", "VAT to settle for the period (minus: refund)", "IF({vat_end}=1,{vat_pot},0)", {}),
        ("owe_vat", "VAT owed (minus: owed to us)", "{owe_vat@prev}+{vat_out}-{vat_in}+{out_vat}", {"open": "[opening_vat]", "flow": False}),
        ("year_end", "Tax is calculated (1 yes; month 36 closes the model)", "IF(OR({cal}=[tax_year_end],{m}=36),1,0)", {"open": "1", "as": "int"}),
        ("ytd", "Result of this tax year so far", "IF({year_end@prev}=1,0,{ytd@prev})+{ebt}", {"open": "0", "flow": False}),
        ("loss_used", "Old losses used", "IF({year_end}=1,MIN({losses@prev},MAX(0,{ytd})*[tax_loss_limit]),0)", {}),
        ("losses", "Losses left to use", "{losses@prev}-{loss_used}+IF({year_end}=1,MAX(0,-{ytd}),0)", {"open": "[tax_losses]", "flow": False}),
        ("owe_tax", "Corporate tax owed", "{owe_tax@prev}+{tax}+{out_tax}", {"open": "0", "flow": False}),
    ]),
    ("Working: assets, grants and funding", [
        ("dep_run", "Depreciation of new equipment", "{dep_run@prev}+{cost#category=equipment}/[asset_life]-IF({m}>[asset_life],INDEX({equipment@row},{m}-[asset_life])/[asset_life],0)", {"open": "0"}),
        ("equipment", "Equipment bought", "{cost#category=equipment}", {}),
        ("dev_run", "Amortisation of capitalised development", "{dev_run@prev}+{dev}/[dev_life]-IF({m}>[dev_life],INDEX({dev@row},{m}-[dev_life])/[dev_life],0)", {"open": "0"}),
        ("g_income", "Grant earned", f"IF(AND({GRANTED},{{m}}>=~start~,{{m}}<=~end~),~total~/(~end~-~start~+1),0)", {"table": "grants"}),
        ("g_reported", "Months already reported and paid", f"IF(NOT({GRANTED}),0,IF({{m}}-({LATE})<~start~,0,IF({{m}}-({LATE})>=~end~,~end~-~start~+1,INT(({{m}}-({LATE})-~start~+1)/~interval~)*~interval~)))", {"table": "grants", "as": "int", "flow": False}),
        ("g_total", "Grant received so far", f"IF(NOT({GRANTED}),0,~total~*(IF({{m}}>=~start~+[grant_delay],~advance~,0)+(1-~advance~-~retained~)*{{g_reported}}/(~end~-~start~+1)+IF({{m}}>=~end~+~final_delay~+[grant_delay],~retained~,0)))", {"table": "grants", "open": "0", "flow": False}),
        ("g_cash", "Grant received", "{g_total}-{g_total@prev}", {"table": "grants"}),
        ("grant_net", "Grants earned and not yet received", "{grant_net@prev}+{grant_income}-{in_grants}", {"open": "0", "flow": False}),
        ("f_draw", "Funding received", f"IF(AND(~amount~>0,{FUNDED},~month~>0,{{m}}={ARRIVES}),~amount~,0)", {"table": "funding"}),
        ("f_interest", "Interest", "{f_balance@prev}*~interest~/12", {"table": "funding"}),
        ("f_repay", "Repaid or turned into shares", f'IF(~kind~="loan",IF(AND(~term~>0,{FUNDED},{{m}}>{ARRIVES}+~grace~,{{m}}<={ARRIVES}+~grace~+~term~),~amount~/MAX(1,~term~),0),IF(AND(~kind~="convertible",~converts~>0,[round_on]=1,{{m}}=~converts~+[round_delay]),{{f_balance@prev}}+{{f_interest}},0))', {"table": "funding"}),
        ("f_balance", "Still owed", '{f_balance@prev}+IF(~kind~="equity",0,{f_draw})+IF(~kind~="convertible",{f_interest},0)-{f_repay}', {"table": "funding", "open": 'IF(AND(~kind~<>"equity",~month~=0),~amount~,0)', "flow": False}),
        ("f_fee", "Costs of the deal", "{f_draw}*~fee~", {"table": "funding"}),
    ]),
]
LINE = {row[0]: row for _, group in LINES for row in group}
TOKEN = re.compile(r'\{[a-z_0-9]+(?:@(?:prev|row|-\d+)|#(?:[a-z_]+=[a-z]+)?(?:\*[a-z_]+)?)?\}|\[[a-z_]+\]|~[a-z_]+~|"[^"]*"|\d+(?:\.\d+)?|[A-Z]+|<>|<=|>=|[-+*/^=<>(),]')
EPOCH = datetime.date(1899, 12, 30)


def serial(year, month):
    year, month = year + (month - 1) // 12, (month - 1) % 12 + 1
    return (datetime.date(year, month, 1) - EPOCH).days


def month_of(number):
    return EPOCH + datetime.timedelta(days=int(number))


def add_months(number, months):
    day = month_of(number)
    return serial(day.year, day.month + int(months))


def excel_round(x, digits):
    scale = 10 ** digits
    return math.copysign(math.floor(abs(x) * scale + 0.5), x) / scale


class Translator:
    """Turns one formula into Python source. Covers the functions the lines use and nothing else."""

    CALLS = {"MIN": "min", "MAX": "max", "INT": "math.floor", "ROUND": "excel_round", "EDATE": "add_months"}

    def __init__(self, text):
        self.tokens = TOKEN.findall(text)
        if "".join(self.tokens) != text:
            raise ValueError(f"cannot read formula: {text}")
        self.at = 0

    def look(self):
        return self.tokens[self.at] if self.at < len(self.tokens) else ""

    def take(self, wanted=None):
        token = self.look()
        if wanted and token != wanted:
            raise ValueError(f"expected {wanted}, found {token or 'the end'} in {''.join(self.tokens)}")
        self.at += 1
        return token

    def level(self, inner, signs, spell=lambda sign: sign):
        left = inner()
        while self.look() in signs:
            sign = self.take()
            left = f"({left}{spell(sign)}{inner()})"
        return left

    def compare(self):
        return self.level(self.add, ("=", "<>", "<", ">", "<=", ">="), lambda s: {"=": "==", "<>": "!="}.get(s, s))

    def add(self):
        return self.level(self.multiply, ("+", "-"))

    def multiply(self):
        return self.level(self.power, ("*", "/"))

    def power(self):
        return self.level(self.unary, ("^",), lambda s: "**")

    def unary(self):
        if self.look() == "-":
            self.take()
            return f"(-{self.unary()})"
        return self.atom()

    def atom(self):
        token = self.take()
        if token == "(":
            inner = self.compare()
            self.take(")")
            return inner
        if token[0] == "{":
            return self.line(token[1:-1])
        if token[0] == "[":
            return f"a[{token[1:-1]!r}]"
        if token[0] == "~":
            return f"field({token[1:-1]!r},i)"
        if token[0] == '"' or token[0].isdigit():
            return token
        self.take("(")
        if token == "INDEX":
            row = self.take()
            self.take(",")
            where = self.compare()
            self.take(")")
            return f"value({row[1:-5]!r},{where},i)"
        parts = [self.compare()]
        while self.look() == ",":
            self.take()
            parts.append(self.compare())
        self.take(")")
        if token == "IF":
            return f"({parts[1]} if {parts[0]} else {parts[2]})"
        if token in ("AND", "OR"):
            return "(" + f" {token.lower()} ".join(parts) + ")"
        if token == "NOT":
            return f"(not {parts[0]})"
        if token == "MOD":
            return f"({parts[0]}%{parts[1]})"
        if token == "MONTH":
            return f"month_of({parts[0]}).month"
        return f"{self.CALLS[token]}({','.join(parts)})"

    @staticmethod
    def line(text):
        if "#" in text:
            key, _, rest = text.partition("#")
            condition, _, weight = rest.partition("*")
            field, _, wanted = condition.partition("=")
            return f"total({key!r},m,{field!r},{wanted!r},{weight!r})"
        key, _, when = text.partition("@")
        return f"value({key!r},m{'-1' if when == 'prev' else when},i)"

    def source(self):
        text = self.compare()
        if self.look():
            raise ValueError(f"left over: {self.look()} in {''.join(self.tokens)}")
        return text


def pick(options, m):
    """The formula that applies to a line in month m."""
    if m == 0:
        return options.get("open")
    return options["early"] if "early" in options and m <= options["early_to"] else None


CODE = {}
for _key, _label, _formula, _options in LINE.values():
    for _name, _text in (("", _formula), ("open", _options.get("open")), ("early", _options.get("early"))):
        if _text is not None:
            CODE[(_key, _name)] = compile("lambda m,i: " + Translator(_text).source(), f"{_key} {_name}", "eval")


class Run:
    """One scenario, calculated. Percentages are fractions here."""

    def __init__(self, assumptions, tables):
        self.a, self.tables, self.known = assumptions, tables, {}
        space = {"a": assumptions, "field": None, "value": self.value, "total": self.total, "math": math, "min": min, "max": max,
                 "excel_round": excel_round, "add_months": add_months, "month_of": month_of, "__builtins__": {}}
        self.table = None
        self.code = {}
        for (key, name), code in CODE.items():
            table = LINE[key][3].get("table")
            space_of = dict(space, field=self.reader(table))
            self.code[(key, name)] = eval(code, space_of)
        for m in range(MONTHS + 1):
            for key, _, _, options in LINE.values():
                for i in range(len(tables[options["table"]]) if "table" in options else 1):
                    self.value(key, m, i)

    def reader(self, table):
        rows = self.tables.get(table) or []
        return lambda name, i: rows[i].get(name) or 0

    def value(self, key, m, i=0):
        options = LINE[key][3]
        if "table" not in options:
            i = 0
        spot = (key, m, i)
        if spot not in self.known:
            if key == "m":
                self.known[spot] = m
            elif m < 0:
                raise ValueError(f"{key} looks before the opening month")
            elif m == 0:
                self.known[spot] = self.code[(key, "open")](m, i) if "open" in options else 0
            else:
                early = "early" in options and m <= options["early_to"]
                self.known[spot] = self.code[(key, "early" if early else "")](m, i)
        return self.known[spot]

    def total(self, key, m, field, wanted, weight):
        rows = self.tables[LINE[key][3]["table"]]
        return sum((self.value(key, m, i) * ((row.get(weight) or 0) if weight else 1)
                    for i, row in enumerate(rows) if not field or row.get(field) == wanted), 0.0)

    def row(self, key, first=1, last=MONTHS, i=0):
        return [self.value(key, m, i) for m in range(first, last + 1)]

    def sum(self, key, first, last):
        return sum(self.row(key, max(1, first), min(MONTHS, last)))

    def date(self, m):
        return month_of(self.value("date", 1) if m == 1 else add_months(self.a["start"], m - 1))

    def first(self, key):
        """First month in which a yes or no line says yes, or None."""
        return next((m for m in range(0, MONTHS + 1) if self.value(key, m)), None)

    def lowest(self):
        row = self.row("cash")
        return min(row), row.index(min(row)) + 1
