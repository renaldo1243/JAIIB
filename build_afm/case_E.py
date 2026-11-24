"""Gap-fill exam-level questions for concepts asked in May 2023 - Nov 2025 papers that had few original questions."""
from qb import S

# ---- A1 Accounting standards ----
S('A1', """Kiran Traders sent goods on 'sale or return' to a dealer on 25 March for ₹4,00,000 (cost ₹3,00,000). On 31 March the dealer has neither accepted the goods nor has the 15-day return period expired. The accountant has booked a sale of ₹4,00,000. As per AS 9, which treatment is correct?""",
  "Reverse the sale; show the goods in closing stock at cost ₹3,00,000",
  ["Keep the sale, as the goods have left the premises", "Keep the sale but provide for ₹1,00,000 of unearned profit",
   "Reverse the sale; show the goods in closing stock at ₹4,00,000"],
  "Under AS 9, revenue on goods sent on approval is recognised only when the buyer accepts them or the return period expires. Until then the goods remain stock, valued at cost.")

S('A1', """Under AS 9, match each income with the basis on which it is recognised:
P. Interest on deposits
Q. Royalties
R. Dividends from investments""",
  "P – time-proportion basis; Q – accrual as per agreement; R – when the right to receive is established",
  ["P – when received; Q – time-proportion basis; R – accrual as per agreement",
   "P – accrual as per agreement; Q – when the right to receive is established; R – time-proportion basis",
   "P – time-proportion basis; Q – when received in cash; R – when declared by any company"],
  "AS 9: interest on a time-proportion basis; royalties on an accrual basis in line with the agreement; dividends when the owner's right to receive payment is established.")

S('A1', """Orion Ltd. lists its parties for AS 18 disclosure:
1. Its wholly owned subsidiary
2. Its Managing Director (key management personnel)
3. The MD's spouse, who supplies stationery to Orion
4. Its main banker, which has sanctioned a ₹50 crore loan
5. A customer who buys 40% of Orion's output
Which are related parties?""",
  "1, 2 and 3 only", ["1, 2, 3, 4 and 5", "1 and 2 only", "1, 2, 4 and 5 only"],
  "AS 18 excludes providers of finance, trade unions, public utilities and government departments in their ordinary dealings, and a single customer or supplier with whom there is only economic dependence. Relatives of KMP are related parties.")

S('A1', """Which statements on AS 18 are correct?
1. Where control exists, the name and nature of the relationship are disclosed even if there were no transactions.
2. Remuneration to key management personnel is a related-party transaction.
3. Transactions between a parent and its subsidiary are excluded because they are in the same group.
4. Disclosure is required only when the transaction is not at arm's length.""",
  "1 and 2 only", ["1, 2 and 3 only", "2 and 4 only", "1, 2, 3 and 4"],
  "AS 18 requires disclosure of related-party transactions whether or not they are at arm's length; parent–subsidiary transactions are disclosed in each entity's separate statements.")

S('A1', """The auditor finds that Sigma Ltd. has not followed AS 10 for one class of assets. The CFO says a note "We have deviated from AS 10" is enough. Under Section 129(5) of the Companies Act 2013, what must be disclosed?""",
  "The deviation, the reasons for it and its financial effect",
  ["Only the fact of deviation, as the CFO says", "Nothing, if the Board has approved the deviation",
   "The deviation and the auditor's name, but not the effect"],
  "Sec 129(5): where financial statements do not comply with accounting standards, the company must disclose the deviation, the reasons for it and the financial effect, if any.")

S('A1', """Match each approach with its description:
1. Inflation accounting
2. Fair value accounting
3. Management accounting
A. Uses current market values of assets and liabilities
B. Corrects distortions in reported results caused by price changes
C. Includes cost accounting and budgeting for internal decisions""",
  "1 – B; 2 – A; 3 – C", ["1 – A; 2 – B; 3 – C", "1 – C; 2 – A; 3 – B", "1 – B; 2 – C; 3 – A"],
  "Inflation accounting adjusts for changing price levels; fair value accounting measures at current market value; management accounting serves internal planning and control.")

# ---- A4 Errors ----
S('A4', """Classify each error:
P. Purchase of furniture debited to Purchases Account
Q. ₹4,500 received from Ravi credited to Ravinder's account
R. A credit sale not recorded at all
S. Sales Book overcast by ₹500 and Purchases Book overcast by ₹500""",
  "P – principle; Q – commission; R – omission; S – compensating",
  ["P – commission; Q – principle; R – omission; S – compensating", "P – principle; Q – omission; R – commission; S – compensating",
   "P – compensating; Q – commission; R – omission; S – principle"],
  "Capital vs revenue confusion is an error of principle; wrong personal account is commission; complete non-recording is omission; errors that cancel are compensating. None of these affect the trial balance.")

S('A4', """Which of these errors will NOT be disclosed by the trial balance?
1. Wages paid for installing machinery debited to Wages A/c
2. A sale of ₹2,000 posted to the customer's account as ₹200
3. A purchase invoice omitted from the Purchases Book
4. Returns Inward Book total not posted to the ledger""",
  "1 and 3 only", ["2 and 4 only", "1, 2 and 3 only", "1, 2, 3 and 4"],
  "Errors of principle and complete omission keep debits equal to credits. A one-sided wrong posting and an unposted total do affect the trial balance.")

# ---- A8 Bills ----
S('A8', """A draws a bill on B for ₹60,000; B accepts it. A endorses the bill to his creditor C. A junior clerk proposes entries in all three books. Which set is correct?""",
  "A: C's A/c Dr, To Bills Receivable; B: no entry; C: Bills Receivable Dr, To A's A/c",
  ["A: C's A/c Dr, To Bills Receivable; B: A's A/c Dr, To C's A/c; C: Bills Receivable Dr, To A's A/c",
   "A: Bills Payable Dr, To C's A/c; B: no entry; C: Bills Receivable Dr, To B's A/c",
   "A: no entry; B: Bills Payable Dr, To C's A/c; C: Bills Receivable Dr, To A's A/c"],
  "Endorsement is recorded by the endorser (A) and the endorsee (C). The acceptor B only has a bills payable and pays whoever holds the bill at maturity.")

S('A8', """A bill for ₹50,000 with 3 months to run is discounted with the bank at 12% p.a. The trainee records Bank A/c Dr ₹50,000; To Bills Receivable ₹50,000. Which entry is correct?""",
  "Bank A/c Dr ₹48,500 and Discount A/c Dr ₹1,500; To Bills Receivable ₹50,000",
  ["Bank A/c Dr ₹44,000 and Discount A/c Dr ₹6,000; To Bills Receivable ₹50,000",
   "Bank A/c Dr ₹50,000; To Bills Receivable ₹48,500 and To Discount A/c ₹1,500",
   "Bank A/c Dr ₹48,500 and Interest A/c Dr ₹1,500; To Bills Payable ₹50,000"],
  "Discount = 50,000 × 12% × 3/12 = ₹1,500, borne by the holder; the bank pays ₹48,500.")

S('A8', """Consider these bills:
1. Dated 31 January 2026, payable one month after date
2. Dated 5 March 2026, accepted 10 March 2026, payable 60 days after sight
3. A bill payable on demand
Which set of due dates is correct?""",
  "1 – 3 March 2026; 2 – 12 May 2026; 3 – no days of grace", ["1 – 3 March 2026; 2 – 7 May 2026; 3 – 3 days of grace",
   "1 – 28 February 2026; 2 – 12 May 2026; 3 – no days of grace", "1 – 3 March 2026; 2 – 9 May 2026; 3 – no days of grace"],
  "1: no 31 February, so the month ends 28 February; plus 3 days of grace = 3 March. 2: 'after sight' counts from acceptance: 10 March + 60 days = 9 May; plus 3 = 12 May. 3: demand bills get no grace.")

S('A8', """A bill's due date (after adding 3 days of grace) falls on a public holiday declared under the NI Act. The drawer insists payment is due the next working day. Which is correct?""",
  "It is due on the preceding business day", ["It is due on the next business day", "Three more days of grace are added",
   "The bill becomes payable on demand"],
  "Under Section 25 of the NI Act, if the maturity date is a public holiday, the instrument is due on the preceding business day. Example asked in Nov 2025: due date 26 January → 25 January.")

# ---- A9 ----
S('A9', """A bank's inter-branch (inter-office) account shows old unreconciled entries. Which statements are correct?
1. Unreconciled entries may arise from time lag, mistakes or fraud.
2. Net debit balances outstanding beyond one year need 100% provision.
3. Old net credit balances can be taken to profit to offset debits.
4. Delay in reconciliation is a key fraud-risk indicator.""",
  "1, 2 and 4 only", ["1, 2, 3 and 4", "2 and 3 only", "1 and 3 only"],
  "RBI requires 100% provision for the net debit position outstanding over one year. Credit balances are not taken to income. Long-pending entries can hide frauds.")

S('A9', """Match each treasury function with its office:
P. Executing deals with counterparties
Q. Confirming deals, settlement and accounting
R. Independent monitoring of limits and market risk""",
  "P – front office; Q – back office; R – mid office", ["P – back office; Q – front office; R – mid office",
   "P – front office; Q – mid office; R – back office", "P – mid office; Q – back office; R – front office"],
  "Dealers (front office) must be separate from confirmation and settlement (back office); the mid office monitors risk independently.")

# ---- B4 ----
S('B4', """Which of these companies must prepare a cash flow statement under the Companies Act 2013?
1. A one-person company
2. A listed company with turnover ₹40 crore
3. A small company (paid-up ₹2 crore, turnover ₹15 crore)
4. A dormant company
5. An unlisted public company with turnover ₹60 crore""",
  "2 and 5 only", ["1, 2, 3, 4 and 5", "2, 3 and 5 only", "5 only"],
  "Sec 2(40): the financial statements include a cash flow statement, except for one-person companies, small companies and dormant companies. A listed company is never a small company.")

# ---- C1 ----
S('C1', """Which factors would justify a LOWER dividend payout?
1. Large, profitable expansion projects ahead
2. Loan covenants restricting dividends
3. Strong and stable cash flows with no investment needs
4. Difficulty raising fresh external finance""",
  "1, 2 and 4 only", ["1, 2, 3 and 4", "3 only", "2 and 3 only"],
  "Investment opportunities, legal and contractual restrictions and limited access to capital favour retention. Stable cash flows with no projects support a higher payout.")

# ---- C2 ----
S('C2', """COGS ₹9 lakh; opening stock ₹1.4 lakh; closing stock ₹1.6 lakh. The store manager computes inventory turnover using closing stock. What are the correct inventory turnover and holding period (365 days)?""",
  "6 times; about 61 days", ["5.6 times; about 65 days", "7.5 times; about 49 days", "6 times; 60 days exactly"],
  "Average stock = (1.4 + 1.6)/2 = 1.5 lakh; ITR = 9/1.5 = 6; 365/6 ≈ 61 days. Closing stock alone gives 9/1.6 = 5.6.")

S('C2', """Credit sales ₹18 lakh; opening debtors ₹3 lakh; closing debtors ₹2 lakh plus bills receivable ₹1 lakh. Using 360 days, what is the debtors collection period?""",
  "60 days", ["72 days", "50 days", "40 days"],
  "Closing receivables = 2 + 1 = 3 lakh (B/R included); average = 3 lakh; DTR = 18/3 = 6; 360/6 = 60 days. Ignoring B/R gives 72 days.")

S('C2', """A firm has current ratio 2.5 : 1, quick ratio 1.5 : 1 and current liabilities ₹4 lakh. There are no prepaid expenses. What is the value of inventory?""",
  "₹4 lakh", ["₹6 lakh", "₹10 lakh", "₹2.5 lakh"],
  "CA = 2.5 × 4 = 10 lakh; quick assets = 1.5 × 4 = 6 lakh; inventory = 10 − 6 = 4 lakh.")

# ---- C3 ----
S('C3', """A bank discounts a 3-month bill of ₹1,00,000 at 12% p.a., deducting the interest upfront. A customer says the cost is exactly 12%. Which is correct?""",
  "It is front-end interest; the effective rate is about 12.37% p.a.", ["It is back-end interest; the effective rate is 12% p.a.",
   "It is front-end interest; the effective rate is about 11.65% p.a.", "It is back-end interest; the effective rate is about 12.37% p.a."],
  "Discount = ₹3,000; the borrower gets ₹97,000. Effective = 3,000/97,000 × 4 = 12.37% p.a. Interest deducted in advance (front-end) raises the effective cost.")

# ---- C4 ----
S('C4', """Which statement about bond values is INCORRECT?""",
  "As maturity approaches, a premium bond's price rises further above par",
  ["Bond prices move inversely to yields", "Longer-maturity bonds are more sensitive to yield changes",
   "A fall in yield raises price more than an equal rise in yield lowers it"],
  "A premium bond's price falls towards par as maturity approaches (pull to par); a discount bond's price rises towards par.")

S('C4', """A ₹100 bond with a 9% coupon and 5 years to maturity trades at ₹90. Which ordering of yields is correct?""",
  "YTM ≈ 11.6% > current yield 10% > coupon 9%", ["Coupon 9% > current yield 10% > YTM 8.4%",
   "Current yield 10% > YTM ≈ 11.6% > coupon 9%", "YTM = current yield = 10% > coupon 9%"],
  "CY = 9/90 = 10%. Approx YTM = (9 + 10/5)/((100 + 90)/2) = 11/95 = 11.58%. For a discount bond: YTM > CY > coupon.")

S('C4', """A treasury manager expects interest rates to RISE sharply. To minimise the loss on his bond holdings, which bonds should he shift to?""",
  "High-coupon, short-maturity bonds", ["Low-coupon, long-maturity bonds", "Zero-coupon long-dated bonds",
   "Long-dated perpetual bonds"],
  "Price sensitivity is lowest for short maturity and high coupon. (When rates are expected to fall, the opposite, low coupon and long maturity, gives maximum gain.)")

# ---- C5 ----
S('C5', """Consider these statements about exchange rates in India:
1. The rupee exchange rate is market-determined.
2. RBI fixes the daily USD/INR rate for all banks.
3. RBI intervenes in the market to curb excessive volatility.
4. FEDAI frames rules for inter-bank dealings and merchant transactions.
Which are correct?""",
  "1, 3 and 4 only", ["1, 2, 3 and 4", "2 and 4 only", "2 and 3 only"],
  "Since 1993 the rupee has been market-determined. RBI does not fix the rate; it intervenes to smooth volatility. FEDAI sets operational rules for authorised dealers.")

# ---- C7 ----
S('C7', """Which statements about capital investment decisions are correct?
1. They involve large outlays with benefits over many years.
2. They are generally irreversible or reversible only at a heavy loss.
3. Deciding the level of inventory is a capital investment decision.
4. Replacement of assets and setting up a new factory are capital investment decisions.""",
  "1, 2 and 4 only", ["1, 2, 3 and 4", "3 and 4 only", "1 and 3 only"],
  "Inventory levels are a working-capital decision. Capital investment decisions are long-term, costly and hard to reverse.")

S('C7', """A bank is appraising finance for a ₹2,000 crore highway project. A credit officer notes: 'Long tenure means assured deployment of funds, so the risk is low.' Which features of infrastructure projects make this view wrong?""",
  "Long gestation and payback periods, high debt-equity and exposure to cost overruns and policy risk",
  ["Short implementation periods and low leverage", "Guaranteed returns from the government on every project",
   "Repayment from the sponsor's other businesses"],
  "Infrastructure projects raise lender risk: long implementation and gestation, high leverage, cost and time overruns, and regulatory or demand uncertainty.")

# ---- C9 ----
S('C9', """A manufacturer reports: raw material holding 45 days, WIP 15 days, finished goods 30 days, debtors' collection 60 days, creditors' payment 40 days. What are the gross and net operating cycles?""",
  "Gross 150 days; net 110 days", ["Gross 110 days; net 150 days", "Gross 150 days; net 190 days", "Gross 90 days; net 50 days"],
  "Gross = 45 + 15 + 30 + 60 = 150; net = 150 − 40 = 110.")

S('C9', """Which statements on the operating cycle are correct?
1. It is the time between acquiring assets for processing and realising them in cash.
2. A longer creditors' payment period reduces the net operating cycle.
3. Under Schedule III, if the normal operating cycle can't be identified, it is assumed to be 12 months.
4. A longer operating cycle reduces the working-capital requirement.""",
  "1, 2 and 3 only", ["1, 2, 3 and 4", "2 and 4 only", "1 and 3 only"],
  "A longer cycle locks more funds, increasing working-capital needs.")

S('C9', """A corporate customer enjoys: cash credit ₹20 crore, an inland LC limit ₹8 crore, a performance guarantee limit ₹5 crore and bills discounting ₹6 crore. Which are non-fund-based facilities?""",
  "The LC and the performance guarantee", ["The cash credit and bills discounting", "All four facilities", "Only the performance guarantee"],
  "Non-fund-based facilities (LCs, guarantees, co-acceptances) involve no immediate outflow but become fund-based if they devolve on the bank.")

S('C9', """Which statements on sources of working-capital finance are correct?
1. Retained earnings are an internal source.
2. Trade credit and factoring are external sources.
3. Inter-corporate deposits are usually unsecured.
4. Certificates of deposit are a common way for manufacturing companies to raise working capital.""",
  "1, 2 and 3 only", ["1, 2, 3 and 4", "2 and 4 only", "1 and 3 only"],
  "CDs are issued by banks and select financial institutions, not by manufacturing companies.")

# ---- D1 ----
S('D1', """A partner of a newly formed LLP with income of ₹18 lakh expects the LLP to pay tax at individual slab rates and claim the Section 87A rebate. Which is correct?""",
  "Firms and LLPs pay a flat 30% (plus surcharge, if any, and cess); slabs and the 87A rebate don't apply",
  ["The LLP pays slab rates like an individual", "The LLP is exempt as partners pay tax on their share",
   "The LLP pays 25% if turnover is below ₹400 crore"],
  "Firms, including LLPs, are taxed at a flat 30%. Slab rates and the 87A rebate are only for resident individuals.")

# ---- D2 ----
S('D2', """A bank charges a loan processing fee of ₹10,000 and earns interest of ₹1,20,000 on the loan. The officer applies 18% GST on both. Which is correct?""",
  "GST of ₹1,800 on the processing fee only; loan interest is exempt", ["GST of ₹23,400 on both amounts",
   "GST of ₹1,200 on the fee at 12%", "No GST, as banking services are exempt"],
  "Bank fees and charges attract 18% GST; interest on loans and advances is exempt.")

S('D2', """A registered person pays GST of ₹50,000 twenty days after the due date. A clerk computes interest from the due date at 12%. What is correct?""",
  "18% p.a. from the day after the due date: about ₹493", ["12% p.a. from the due date: about ₹329",
   "18% p.a. from the due date: about ₹518", "No interest if the return is filed on time"],
  "Sec 50: interest at 18% p.a. from the day following the due date until payment: 50,000 × 18% × 20/365 ≈ ₹493. Interest is on delayed payment even if the return was filed.")

# ---- D3 ----
S('D3', """Which statements are correct?
1. Linear programming is a mathematical/graphical technique to allocate scarce resources optimally.
2. Activity-based costing assigns overheads using cost drivers.
3. Management accounting is compulsory under the Companies Act.
4. Management accounting serves internal planning, control and decisions.""",
  "1, 2 and 4 only", ["1, 2, 3 and 4", "3 and 4 only", "1 and 3 only"],
  "Financial accounting is the statutory system; management accounting is voluntary and internal.")

S('D3', """In a furniture unit, classify these costs for a dining-table order:
1. Teak wood used
2. Wages of carpenters working on the table
3. Royalty of ₹200 per table to the designer
4. Factory rent
5. Supervisor's salary""",
  "1, 2 and 3 are direct; 4 and 5 are indirect", ["1 and 2 are direct; 3, 4 and 5 are indirect",
   "All five are direct, being incurred for production", "1 is direct; 2, 3, 4 and 5 are indirect"],
  "Direct costs can be traced to the cost unit: materials, direct wages and direct expenses such as royalty per unit. Rent and supervision are shared overheads.")

S('D3', """Which is NOT a primary objective of management accounting?""",
  "Ensuring compliance with statutory financial reporting", ["Helping management plan and formulate policy",
   "Supporting control through performance reports", "Providing information for decision-making"],
  "Statutory reporting is the role of financial accounting.")

# ---- D4 ----
S('D4', """SP ₹50; VC ₹30; fixed costs ₹2,00,000; sales 15,000 units. Which set of results is correct?""",
  "BEP 10,000 units; MoS 33.3%; profit ₹1,00,000", ["BEP 6,667 units; MoS 55.6%; profit ₹1,00,000",
   "BEP 10,000 units; MoS 50%; profit ₹1,50,000", "BEP 4,000 units; MoS 73.3%; profit ₹1,00,000"],
  "Contribution ₹20; BEP = 2,00,000/20 = 10,000 units. MoS = 5,000/15,000 = 33.3%. Profit = 5,000 × 20 = 1,00,000 (= MoS sales ₹2.5 lakh × P/V 40%).")

S('D4', """Sales ₹4 lakh give profit ₹40,000; sales ₹5 lakh give profit ₹70,000. What is the margin of safety at ₹5 lakh sales?""",
  "₹2,33,333", ["₹2,66,667", "₹1,00,000", "₹1,75,000"],
  "P/V = 30,000/1,00,000 = 30%; FC = 30% × 4 lakh − 40,000 = 80,000; BEP = 80,000/0.3 = 2,66,667; MoS = 5,00,000 − 2,66,667 = 2,33,333 (check: × 30% = 70,000).")

S('D4', """Which change will RAISE the break-even point?
1. Increase in fixed costs
2. Increase in variable cost per unit
3. Increase in selling price
4. Increase in sales volume""",
  "1 and 2 only", ["1, 2 and 4 only", "3 and 4 only", "1, 2, 3 and 4"],
  "A higher selling price lowers BEP; sales volume does not affect BEP at all.")

# ---- D5 ----
S('D5', """Which statements on types of standards are correct?
1. Ideal standards assume perfect efficiency with no waste or idle time.
2. Basic standards stay unchanged over long periods and serve as a base for comparison.
3. Currently attainable standards allow normal losses and are best for control.
4. 'Advanced standards' are the standards revised every month.""",
  "1, 2 and 3 only", ["1, 2, 3 and 4", "2 and 4 only", "1 and 3 only"],
  "Advanced standards are not a category in standard costing; the recognised types are ideal, basic and currently attainable (expected).")

# ---- D6 ----
S('D6', """Which statements on the cash budget are correct?
1. It shows expected cash surplus or deficit period by period.
2. Depreciation is included as a cash payment.
3. The cash budget method of working-capital assessment suits businesses with seasonal operations.
4. It helps plan short-term borrowing and investment of surplus.""",
  "1, 3 and 4 only", ["1, 2, 3 and 4", "2 and 3 only", "1 and 2 only"],
  "Depreciation is a non-cash expense and never appears in a cash budget.")

S('D6', """Classify these budgets: sales budget, production budget, capital expenditure budget, cash budget and the master budget. Which statement is correct?""",
  "All except the master budget are functional budgets; the master budget summarises them",
  ["Only the sales budget is functional; the rest are master budgets", "The capital expenditure budget is part of the flexible budget, not functional",
   "The cash budget is the master budget"],
  "Functional budgets cover individual functions (sales, production, capital expenditure, cash); the master budget consolidates them.")
