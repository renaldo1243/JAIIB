"""May-2026-style cases: Module A (retail banking) and Module B part 1."""
from rb_qb import S, QS

# ---------------- A2 Business models ----------------
S('A2', """Sagar Bank runs Savings, Home Loans and Cards as separate departments, each with its own software. A customer updates her address at the Savings desk, but her credit-card statement keeps going to the old address, and the Home Loan team cannot see her deposit relationship.
Which model is the bank following, and what would fix the problem?""",
  "Horizontal model; moving to a vertical model with a single customer view",
  ["Vertical model; moving to a horizontal model with separate product silos",
   "Integrated model; moving to a departmental model with a chain of command",
   "SBU model; moving to an integrated model for economies of scale"],
  "In the horizontal model each product line works as a silo with its own systems (typical of public sector banks). The vertical model organises around the customer with one database, so a change made once shows everywhere.")

S('A2', """Match each retail business approach with its feature:
P. Strategic Business Unit (SBU)
Q. Integrated approach
R. Departmental approach
1. Divides the business by functions such as accounting, marketing and planning, with a chain of command
2. Autonomous profit centres for specific products and markets, managed by objectives (MBO)
3. One cohesive set-up across business lines, aiming at economies of scale; suits smaller businesses""",
  "P–2, Q–3, R–1", ["P–3, Q–2, R–1", "P–1, Q–3, R–2", "P–2, Q–1, R–3"],
  "SBU = autonomous, profit-centric, MBO (large organisations, foreign and new private banks). Integrated = cohesive, scale, small businesses. Departmental = functional divisions with a chain of command.")

S('A2', """Consider these statements on retail business models:
1. The SBU approach is best suited to small businesses with limited product lines.
2. Public sector banks in India have generally followed the horizontal model.
3. The integrated approach aims at cost efficiency and risk reduction through scale.
4. A bank's retail model depends on its corporate objectives, business projection and business mix.
Which are correct?""",
  "2, 3 and 4 only", ["1, 2 and 3 only", "1 and 4 only", "1, 2, 3 and 4"],
  "SBUs suit large corporations; the integrated approach suits smaller businesses. The other statements are correct.")

S('A2', """Vikram Bank has a Priority Banking centre for high-value customers and general branches for others. A trainee proposes:
1. Priority centres offer a dedicated relationship manager and personalised service.
2. Priority centres are meant for customers who bring higher balances or business.
3. Every customer of the bank is entitled to priority-centre services on request.
Which statements are correct?""",
  "1 and 2 only", ["1 and 3 only", "2 and 3 only", "1, 2 and 3"],
  "Priority (wealth) centres serve high-value customers who meet balance or business criteria; they are not open to everyone on request.")

# ---------------- A3 Retail vs corporate ----------------
S('A3', """Consider these statements comparing retail and corporate banking:
1. Retail banking is mostly B2C with a large number of small-ticket transactions.
2. Risk in retail lending is spread across many borrowers, whereas corporate risk is concentrated.
3. Corporate borrowers have more bargaining power, so spreads are usually lower.
4. Monitoring retail loans is less laborious than monitoring corporate loans.
Which are correct?""",
  "1, 2 and 3 only", ["1, 2 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Retail loans are many and small, so monitoring them is more laborious, not less. The rest is the standard comparison.")

S('A3', """A branch manager argues: "Retail NPAs hurt us more than corporate NPAs because a single default wipes out our profit." Is he right?""",
  "Wrong; corporate exposure is concentrated, retail risk is spread",
  ["Correct; retail risk is concentrated in a few borrowers",
   "Correct; retail loans carry lower spreads than corporate",
   "Partly; neither type of NPA affects profit if provided"],
  "Retail portfolios diversify risk across many small borrowers; corporate exposures are lumpy, so one corporate default affects the bank more.")

# ---------------- A4 Branch profitability ----------------
S('A4', """A bank's total assets were ₹800 crore at the start of the year and ₹1,000 crore at the end. Net profit for the year was ₹13.5 crore. The analyst reports an ROA of 1.35%. What is the correct ROA?""",
  "1.50%", ["1.35%", "1.69%", "1.20%"],
  "ROA = Net profit ÷ average total assets = 13.5 ÷ ((800 + 1,000)/2 = 900) = 1.50%. Using closing assets gives 1.35%.")

S('A4', """A bank reports (₹ crore): total income 200; interest expended 120; operating expenses 40; provisions 15; tax 6.
What are the operating profit and the net profit margin on total income?""",
  "Operating profit ₹40 crore; net profit margin 9.5%", ["Operating profit ₹80 crore; net profit margin 9.5%",
   "Operating profit ₹40 crore; net profit margin 20%", "Operating profit ₹25 crore; net profit margin 12.5%"],
  "Operating profit = 200 − 120 − 40 = 40. Net profit = 40 − 15 − 6 = 19; margin = 19/200 = 9.5%.")

S('A4', """Two banks report:
Bank | Operating expenses | Net income (NII + other income)
X | ₹480 crore | ₹1,000 crore
Y | ₹620 crore | ₹1,000 crore
Which statement is correct?""",
  "X is more efficient, with an efficiency ratio of 48% against Y's 62%",
  ["Y is more efficient, as a higher efficiency ratio is better", "Both are equally efficient, as net income is equal",
   "X is more efficient, with an efficiency ratio of 52% against Y's 38%"],
  "Efficiency (cost-to-income) ratio = operating expenses ÷ net income. Lower is better.")

S('A4', """From a branch's income statement, which items are non-interest (fee-based) income?
1. Commission on letters of credit and bank guarantees
2. Locker rent
3. Interest on cash credit accounts
4. Loan processing fees
5. Interest on investments in government securities""",
  "1, 2 and 4 only", ["1, 2, 3 and 4 only", "2, 4 and 5 only", "1, 3 and 5 only"],
  "Interest on advances and investments is interest income. Commissions, locker rent and fees are non-interest income.")

S('A4', """Consider these statements on bank profitability:
1. Profit is an absolute figure; profitability is relative to the resources used.
2. Balances kept with RBI as CRR earn interest for the bank.
3. A bank can raise profitability by lowering its cost of funds through more CASA.
4. Higher fee income improves profitability without adding credit risk.
Which are correct?""",
  "1, 3 and 4 only", ["1, 2 and 3 only", "2 and 4 only", "1, 2, 3 and 4"],
  "RBI pays no interest on CRR balances, which is why CRR is a cost to banks.")

# ---------------- A1 Retail banking introduction ----------------
S('A1', """Consider these statements on retail banking:
1. Retail banking serves individuals and small businesses through mass-market products.
2. A large retail base gives the bank a stable, low-cost deposit base.
3. Retail customers are highly loyal, so retention needs no special effort.
4. Retail banking spreads risk across many customers.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Competition makes retail customers switch easily; retention needs constant effort.")

# ---------------- B1 Maslow & segments ----------------
S('B1', """Using the IIBF product mapping to Maslow's needs, match each product with the need it serves:
P. Retirement solutions and pensioner loans
Q. Fixed and recurring deposits, tax planning
R. Term insurance and home-décor loans
S. Core savings account and housing loan""",
  "P – self-actualisation; Q – safety; R – esteem; S – physiological",
  ["P – esteem; Q – safety; R – self-actualisation; S – physiological",
   "P – self-actualisation; Q – social; R – esteem; S – safety",
   "P – safety; Q – physiological; R – esteem; S – social"],
  "IIBF table: physiological = core SB account, housing loan; safety = FD/RD, endowment, tax planning; social = personal/car loans, SIPs, health cover; esteem = special FDs, term insurance, home improvement loans; self-actualisation = retirement solutions.")

S('B1', """Anita, 34, has just bought her first car with a bank loan, started SIPs and taken a family health policy. In the IIBF Maslow mapping, these products mainly serve which need?""",
  "Social needs", ["Physiological needs", "Self-actualisation needs", "Esteem needs"],
  "Personal and car loans, SIPs and health cover are mapped to social needs.")

# ---------------- B2 Product development & PLC ----------------
S('B2', """A bank launched a digital wallet in 2022. Sales grew fast in 2023, the product broke even, and competitors started copying it. In 2024 sales peaked; in 2025 sales have stayed flat with heavy price competition. Which stage is the wallet in now, and when did it break even?""",
  "Maturity now; it broke even in the growth stage", ["Decline now; it broke even in the introduction stage",
   "Growth now; it broke even in the maturity stage", "Maturity now; it broke even in the introduction stage"],
  "Peak and flat sales with price competition = maturity. Break-even typically comes in the growth stage, when competitors enter.")

S('B2', """Arrange the stages of new product development in the correct order:
1. Concept testing  2. Idea generation  3. Commercialisation  4. Screening  5. Test marketing  6. Business analysis""",
  "2, 4, 1, 6, 5, 3", ["2, 1, 4, 6, 3, 5", "4, 2, 1, 6, 5, 3", "2, 4, 6, 1, 5, 3"],
  "Idea generation → screening → concept development and testing → business analysis → product development → test marketing → commercialisation.")

S('B2', """Under Levitt's levels of a product, a home loan customer expects quick sanction, transparent charges and a doorstep document pick-up as standard. The bank adds a free property-insurance tie-up and a top-up facility not offered by rivals. These additions belong to which level?""",
  "Augmented product", ["Generic (core) product", "Expected product", "Potential product"],
  "Features that go beyond customer expectations and differentiate the bank form the augmented product. What customers normally expect is the expected product.")

S('B2', """Consider these statements on retail products:
1. Liability products are deposit products; asset products are loan products.
2. A product includes tangible and intangible features, as Levitt explained.
3. In the decline stage, banks usually increase promotion heavily to revive the product.
4. Cross-selling uses the existing relationship to sell more products.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "In decline, banks usually cut costs, harvest or withdraw the product rather than step up promotion.")

# ---------------- B3 Credit scoring & risk ----------------
S('B3', """Classify each loss at Sun Bank by type of risk:
P. A cashier pays ₹2 lakh against a forged withdrawal slip
Q. A new insurance-linked deposit product fails to sell and is withdrawn
R. The value of the bank's bond portfolio falls after a rate hike
S. A large borrower stops repaying""",
  "P – operational; Q – business; R – market; S – credit", ["P – credit; Q – business; R – market; S – operational",
   "P – operational; Q – market; R – business; S – credit", "P – business; Q – operational; R – credit; S – market"],
  "Fraud and processing failures are operational risk; product failure is business (strategic) risk; price/rate movements are market risk; borrower default is credit risk.")

S('B3', """Which statements on credit information are correct?
1. Credit scores in India generally range from 300 to 900.
2. CIBIL, Experian, Equifax and CRIF High Mark are credit information companies.
3. CRISIL and ICRA are credit information companies that report individual loan histories.
4. Timely repayment and low credit utilisation improve a borrower's score.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "CRISIL and ICRA are credit rating agencies, not credit information companies.")

# ---------------- B4 Liability products / KYC / TDS ----------------
S('B4', """Ravi opened a 'small account' in January 2025 without officially valid documents. In December 2025 he submitted proof that he had applied for an OVD. Which statements are correct?
1. The account is first valid for 12 months.
2. It can be continued for a further 12 months because he has applied for an OVD.
3. Total credits in a financial year cannot exceed ₹1 lakh.
4. The account can be operated without limit once extended.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Small accounts: valid 12 months, extendable by 12 more on proof of OVD application; credits up to ₹1 lakh a year, balance ₹50,000, withdrawals ₹10,000 a month. Limits continue during the extension.")

S('B4', """A 16-year-old student wants to open and operate her own savings account. The branch officer says she can open it only with a guardian and can never operate it herself. Which is correct?""",
  "From age 10 she can open and operate it alone, within limits",
  ["She can operate it alone only after 16, with an overdraft", "Only a guardian can operate it until she turns 18",
   "From age 10 she can open it, but only jointly with a guardian"],
  "RBI allows minors of 10 years and above to open and operate SB accounts independently, subject to limits set by the bank; no overdraft is allowed. Majority is attained at 18.")

S('B4', """Mr Joseph, 58, and Mrs Lakshmi, 62 (widow), both expect FD interest of ₹70,000 this year and have total income below the taxable limit. Which forms apply?""",
  "Joseph – Form 15G; Lakshmi – Form 15H", ["Joseph – Form 15H; Lakshmi – Form 15G", "Both – Form 15G", "Both – Form 15H"],
  "Form 15H is for resident individuals aged 60 or more; Form 15G for others (not companies or firms) with nil tax liability.")

S('B4', """Consider these statements on TDS on deposit interest (Income-tax Act, 1961):
1. TDS on time-deposit interest is deducted under Section 194A.
2. The threshold is ₹50,000 a year for a non-senior and ₹1 lakh for a senior citizen.
3. TDS is 10% with PAN and 20% without PAN.
4. Interest on savings-bank accounts is also subject to TDS above ₹10,000.
Which are correct?""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Banks do not deduct TDS on savings-account interest. Thresholds were raised to ₹50,000 and ₹1 lakh from 1 April 2025.")

S('B4', """A customer died leaving a savings account of ₹12 lakh without any nominee. Under the RBI Directions 2025 on settlement of deceased customers' claims, which statements are correct?
1. The bank should settle the claim within 15 calendar days of receiving all documents.
2. For accounts without nominee, a simplified procedure applies up to ₹15 lakh in commercial banks.
3. If a nominee exists, the bank should not insist on a succession certificate.
4. The bank must always insist on a probate, whatever the amount.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "The 2025 Directions require settlement within 15 calendar days, a simplified procedure up to ₹15 lakh (₹5 lakh for co-operative banks) and no succession documents where a nominee exists.")

S('B4', """Consider these statements on fixed deposits:
1. The minimum tenor of a term deposit is 7 days.
2. The maximum tenor is generally 120 months.
3. A deposit above ₹20,000 must be repaid by account-payee cheque or electronic transfer, not cash.
4. Interest on term deposits is usually calculated and paid annually only.
Which are correct?""",
  "1, 2 and 3 only", ["1, 3 and 4 only", "2 and 4 only", "1, 2, 3 and 4"],
  "Interest is usually paid or compounded at quarterly rests. Repayment above ₹20,000 in cash is barred by Section 269T.")

S('B4', """Under RBI's KYC directions, periodic updation of KYC is required at least once in:""",
  "2 years for high-risk, 8 years for medium-risk and 10 years for low-risk customers",
  ["1 year for high-risk, 5 years for medium-risk and 8 years for low-risk customers",
   "2 years for high-risk, 5 years for medium-risk and 10 years for low-risk customers",
   "3 years for high-risk, 8 years for medium-risk and 12 years for low-risk customers"],
  "KYC Master Direction: high risk every 2 years, medium risk every 8 years, low risk every 10 years.")

S('B4', """A customer's savings account shows no customer-induced transaction for 25 months, though the bank has been crediting interest. Which statement is correct?""",
  "Inoperative, as interest credits are not customer-induced",
  ["Active, because the bank keeps crediting interest to it", "Active; an account becomes inoperative only after 10 years",
   "Inoperative, and the balance goes to the DEA Fund at once"],
  "An account is treated as inoperative after 2 years without customer-induced transactions. Unclaimed balances go to the DEA Fund after 10 years.")

S('B4', """Under the BSBDA rules revised from 1 April 2026, which statements are correct?
1. No minimum balance is required.
2. At least four free withdrawals are allowed in a month.
3. Digital transactions such as UPI, NEFT, IMPS and PoS are counted in the four withdrawals.
4. A free ATM-cum-debit card is provided.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Under the 2025 amendment (effective 1 April 2026), digital transactions are not counted towards the free withdrawals.")

S('B4', """Which statements on current accounts are correct?
1. No interest is paid on current account balances.
2. They are meant for frequent business transactions, not for saving.
3. RBI norms restrict current accounts for borrowers availing cash credit/OD above a threshold from the banking system.
4. Current accounts are time deposits.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Current accounts are demand deposits. RBI's current-account norms limit who can open them where the borrower has CC/OD facilities.")

S('B4', """The savings bank interest rate in India was deregulated in October 2011. Which statement about the present position is correct?""",
  "Banks fix their own SB rate, uniform up to ₹1 lakh and possibly differential above it",
  ["RBI fixes the SB rate for all banks every quarter", "Banks may pay different rates to different customers for the same balance",
   "The SB rate must equal the repo rate"],
  "After deregulation, each bank sets its own SB rate. Up to ₹1 lakh it must be uniform; above that, differential rates may apply by balance slab.")

S('B4', """A customer wants to open an account but refuses to give documents needed for customer due diligence. Under KYC/PMLA rules, the bank should:""",
  "Not open the account and consider filing a suspicious transaction report",
  ["Open the account and obtain documents within one year", "Open a small account with no limits",
   "Open the account if a staff member vouches for the customer"],
  "Where CDD cannot be completed, the bank must not open the account and should consider filing an STR with FIU-IND.")

# ---------------- B5 Asset products ----------------
S('B5', """A borrower wants to buy a house costing ₹60 lakh. The bank follows RBI's LTV caps for individual housing loans. What is the maximum loan?""",
  "₹48 lakh (80% LTV)", ["₹54 lakh (90% LTV)", "₹45 lakh (75% LTV)", "₹60 lakh (100% LTV)"],
  "LTV caps: up to ₹30 lakh – 90%; above ₹30 lakh to ₹75 lakh – 80%; above ₹75 lakh – 75%.")

S('B5', """A borrower earns ₹1,00,000 a month and already pays an EMI of ₹20,000. The bank's FOIR limit is 50%. What is the maximum new EMI the bank can allow?""",
  "₹30,000", ["₹50,000", "₹20,000", "₹40,000"],
  "FOIR = total obligations ÷ income. 50% of ₹1,00,000 = ₹50,000; less the existing ₹20,000 = ₹30,000.")

S('B5', """Under the Central Sector Interest Subsidy (CSIS) scheme for education loans, which statements are correct?
1. It covers students whose annual family income is up to ₹4.5 lakh.
2. Interest is subsidised during the moratorium period of course + 1 year.
3. It applies to studies abroad.
4. It applies to recognised courses in India.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "CSIS covers technical/professional courses in India for students from families earning up to ₹4.5 lakh a year; it does not cover studies abroad.")

S('B5', """A car-loan applicant asks for a 6-month moratorium like an education loan. The officer refuses. Which reason is correct?""",
  "EMIs start at once in vehicle loans; no moratorium",
  ["Moratorium is given only for loans above ₹50 lakh", "RBI bans moratorium for every kind of retail loan",
   "Moratorium is given only when the car is second-hand"],
  "Vehicle loans start EMIs immediately. Moratorium is a feature of education and housing (construction-period) loans.")

S('B5', """Consider these statements on personal loans:
1. They are usually unsecured and priced higher than secured loans.
2. Disbursement is always to the borrower's account, without exception.
3. Repayment capacity (income and FOIR) is the key appraisal factor.
4. Banks check credit reports from CICs before sanction.
Which are correct?""",
  "1, 3 and 4 only", ["1, 2 and 3 only", "2 and 4 only", "1, 2, 3 and 4"],
  "'Always … without exception' is the planted error; disbursement can be to a third party where the purpose requires.")
