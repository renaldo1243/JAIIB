"""May-2026-style cases: Module B part 2 and Module C."""
from rb_qb import S

# ---------------- B6 Cards & PPIs ----------------
S('B6', """FlyHigh Airlines and Sagar Bank launch a credit card carrying both brands. Card holders earn air miles on every spend and get lounge access. A trainee lists its benefits:
1. Higher customer loyalty for both partners
2. Access to each other's customer base
3. It removes the need for a card network such as Visa or RuPay
Which are correct, and what is the card called?""",
  "1 and 2 only; a co-branded card", ["1, 2 and 3; a co-branded card", "1 and 2 only; a corporate card", "2 and 3 only; a private-label card"],
  "A co-branded card is issued jointly by a bank and a non-bank partner. It still runs on a card network.")

S('B6', """After RBI's November 2023 measures on consumer credit, which statement on bank risk weights is correct?""",
  "Bank credit-card receivables 150%; other unsecured consumer credit 125%",
  ["Bank credit-card receivables 100%; personal loans 75%", "All retail loans, secured or not, attract a uniform 75%",
   "Bank credit-card receivables 125%; housing loans 150%"],
  "In November 2023 RBI raised risk weights on unsecured consumer credit from 100% to 125%, and on banks' credit-card receivables from 125% to 150%. Housing, vehicle, gold and education loans were excluded.")

S('B6', """Consider these statements on credit cards:
1. A credit card transaction involves the cardholder, issuer, merchant, acquirer and card network.
2. Cash withdrawn on a credit card usually carries a fee and interest from day one.
3. Unutilised reward points can never lapse under any scheme.
4. The card limit is fixed considering the holder's income and credit history.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "'Never … under any scheme' is the planted absolute; reward points usually have validity terms.")

# ---------------- B7 Payment systems ----------------
S('B7', """A company has to credit salaries to 2,000 employees across many banks on the 1st of every month. It also needs to collect monthly EMIs through standing mandates. Which pair of systems fits best?""",
  "NACH Credit for salaries; NACH Debit for EMIs",
  ["RTGS for salaries; post-dated cheques for EMIs", "IMPS batch for salaries; NEFT for EMIs", "UPI collect for salaries; RTGS for EMIs"],
  "Bulk, repetitive credits suit NACH/ECS Credit; recurring collections use NACH Debit, where each mandate is tracked by a Unique Mandate Reference Number (UMRN).")

S('B7', """Consider these statements on payment systems:
1. RTGS has a minimum of ₹2 lakh and works 24×7.
2. NEFT can be used by walk-in customers without an account, with cash up to ₹50,000.
3. IMPS works instantly round the clock.
4. NEFT has a minimum transaction amount of ₹2 lakh.
Which are correct?""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "NEFT has no minimum amount; the ₹2 lakh minimum is for RTGS.")

S('B7', """Consider these statements on AePS and NACH:
1. AePS lets a customer transact at a micro-ATM/BC point using Aadhaar and biometric authentication.
2. AePS can be used only at the customer's own bank branch.
3. NACH is operated by NPCI.
4. NACH's Aadhaar Payment Bridge is used for Direct Benefit Transfers.
Which are correct?""",
  "1, 3 and 4 only", ["1, 2 and 3 only", "2 and 4 only", "1, 2, 3 and 4"],
  "AePS is interoperable: it works through any bank's BC or micro-ATM, not only at the customer's own branch.")

S('B7', """Which statements about NPCI and UPI are correct?
1. NPCI was set up as an initiative of RBI and the Indian Banks' Association.
2. UPI uses one-click, two-factor authentication.
3. UPI was developed by IDRBT.
4. NPCI operates RuPay, IMPS and UPI.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "UPI was developed by NPCI, not IDRBT.")

S('B7', """An ECS credit to a beneficiary is delayed by the destination bank beyond the permitted time. What compensation applies?""",
  "Penal interest at the current repo rate plus 2% for the delay", ["Penal interest at 18% p.a.",
   "A flat ₹100 a day", "No compensation; the sender must refile the ECS"],
  "RBI requires destination banks to pay penal interest at repo + 2% for delayed ECS/NACH credits.")

# ---------------- B8 Digitisation ----------------
S('B8', """Match each institution or network with its feature:
P. INFINET
Q. SFMS
R. NFS
S. SWIFT
1. Inter-bank ATM switch, started by IDRBT and taken over by NPCI
2. Closed user group network of banks and financial institutions
3. Secure messaging system used for domestic inter-bank messages
4. International messaging network for cross-border financial messages""",
  "P–2, Q–3, R–1, S–4", ["P–3, Q–2, R–1, S–4", "P–2, Q–1, R–3, S–4", "P–4, Q–3, R–1, S–2"],
  "INFINET is IDRBT's closed user group network; SFMS is the domestic secure messaging standard (also used by RTGS/NEFT); NFS is the ATM switch now run by NPCI; SWIFT is global.")

S('B8', """Under RBI's digital lending rules, which statements are correct?
1. Loan disbursement and repayment must flow directly between the borrower's and the regulated entity's bank accounts.
2. The regulated entity must report digital loans to credit information companies.
3. The lending service provider may pool repayments in its own account before passing them on.
4. Borrowers must receive a Key Fact Statement before signing the contract.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Pass-through or pool accounts of the LSP are not allowed; funds must move directly between the RE and the borrower.")

# ---------------- B9 AI & technology ----------------
S('B9', """Consider these statements on AI in banking:
1. The term 'artificial intelligence' was coined by John McCarthy.
2. Machine learning is a subset of AI in which systems learn from data.
3. AI and ML are identical terms.
4. Chatbots and fraud-detection models are common AI uses in banks.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "ML is a part of AI, not the same thing.")

# ---------------- B10 Recovery ----------------
S('B10', """A retail loan account has dues overdue as follows. Which classification is correct?
P. Overdue for 45 days
Q. Overdue for 75 days
R. NPA for 15 months""",
  "P – SMA-1; Q – SMA-2; R – doubtful (D1)", ["P – SMA-0; Q – SMA-1; R – sub-standard", "P – SMA-1; Q – NPA; R – doubtful (D2)",
   "P – SMA-2; Q – SMA-2; R – loss asset"],
  "SMA-0: 1–30 days, SMA-1: 31–60, SMA-2: 61–90; NPA after 90 days. Sub-standard up to 12 months as NPA; doubtful after that (D1 up to one year in doubtful).")

S('B10', """A bank has an NPA of ₹10 lakh, sub-standard, fully secured. Another of ₹10 lakh has been doubtful for 2 years, with a realisable security of ₹6 lakh. What are the provisions?""",
  "₹1.5 lakh and ₹6.4 lakh",
  ["₹1.5 lakh and ₹4.0 lakh", "₹2.5 lakh and ₹6.0 lakh",
   "₹1.5 lakh and ₹2.4 lakh"],
  "Sub-standard: 15%. Doubtful 1–3 years (D2): 40% on the secured portion (6 × 40% = 2.4) plus 100% on the unsecured portion (4).")

S('B10', """A bank issued a Section 13(2) notice under SARFAESI. The borrower sent a written objection on day 20. Which statements are correct?
1. The borrower has 60 days from the notice to repay.
2. The bank must reply to the objection within 15 days.
3. After the notice, the borrower cannot transfer the secured assets without the bank's consent.
4. The bank can take possession under 13(4) on the day after it replies.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Section 13(4) action can begin only after the 60-day notice period ends. The bank's reply to objections is due within 15 days.")

S('B10', """Which accounts can a bank proceed against under SARFAESI?
1. An NPA of ₹4 lakh secured by a house mortgage, with ₹3 lakh still due
2. An NPA of ₹80,000 secured by a mortgage
3. A secured NPA where the dues are less than 20% of principal and interest
4. An unsecured personal-loan NPA of ₹5 lakh""",
  "1 only", ["1 and 2 only", "1 and 3 only", "1, 2, 3 and 4"],
  "SARFAESI needs a secured NPA, dues of at least ₹1 lakh, and dues not less than 20% of principal and interest. Unsecured loans are outside the Act.")

S('B10', """A borrower files a claim before the DRT seeking damages from the bank for deficiency in service. Separately, the bank files a recovery application for ₹35 lakh. Which can the DRT hear?""",
  "Only the bank's recovery application",
  ["Both the application and the claim", "Only the borrower's deficiency claim", "Neither; civil courts hear both"],
  "DRTs adjudicate recovery of debts of ₹20 lakh and above by banks and FIs. Damages claims go to civil or consumer forums.")

S('B10', """Under the RBI Master Direction on wilful defaulters (2024), which statements are correct?
1. The threshold for wilful-default classification is outstanding of ₹25 lakh and above.
2. Diversion and siphoning of funds are instances of wilful default.
3. Action can also be taken against guarantors who refuse to honour the guarantee.
4. Wilful defaulters can get fresh credit from other banks after one year.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "No additional facilities are given to wilful defaulters, and they are barred from restructuring; there is no one-year relief.")

S('B10', """A collection agency appointed by a bank calls a defaulting borrower at 9:30 pm and threatens to visit his office. What do RBI's recovery-agent guidelines allow?""",
  "Calls only between 8 am and 7 pm; no threats",
  ["Calls any time once dues pass 90 days", "Calls between 7 am and 10 pm; no threats",
   "Calls any time, but no office visits"],
  "RBI prohibits harassment, threats and calls before 8:00 am or after 7:00 pm by recovery agents.")

S('B10', """Which borrower is a 'genuine' (non-wilful) defaulter?""",
  "A trader whose business failed after floods despite using the loan for its purpose",
  ["A borrower who diverted the loan to buy land in a relative's name", "A borrower who has the capacity to pay but refuses",
   "A borrower who sold the hypothecated vehicle without the bank's consent"],
  "Wilful default involves capacity to pay with refusal, diversion or siphoning, or disposal of security. Business failure from external causes is a genuine default.")

# ---------------- B11 MIS ----------------
S('B11', """A bank's branch manager receives daily reports on deposits mobilised, overdue loans and staff productivity, generated from CBS for decisions. Which statements describe this system correctly?
1. It is a management information system (MIS).
2. Its elements include data collection, processing, storage and reporting.
3. Good MIS information must be timely, accurate and relevant.
4. MIS is used only for statutory returns to RBI.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "MIS supports internal decisions; statutory reporting is only one use.")

# ---------------- B12 Securitisation ----------------
S('B12', """A bank securitises a pool of auto loans with original maturities of 36 months, and separately a pool of residential mortgages. Under RBI's 2021 directions, what minimum retention requirement (MRR) applies?""",
  "10% for the auto-loan pool; 5% for the residential mortgage pool",
  ["5% for both pools", "10% for both pools", "5% for the auto-loan pool; 10% for the mortgage pool"],
  "MRR is 5% for loans with original maturity up to 24 months and for RMBS; 10% for other loans with maturity above 24 months.")

S('B12', """Consider these statements on securitisation:
1. The first step is pooling of homogeneous loans by the originator.
2. The pool is transferred to a special purpose entity (SPE) that issues securities.
3. Mortgage-backed securities are backed by a pool of mortgage loans.
4. Securitisation keeps the loans on the originator's balance sheet as before.
Which are correct?""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "A true-sale securitisation moves the assets off the originator's balance sheet to the SPE.")

# ---------------- C1 Marketing ----------------
S('C1', """Sagar Bank launches a zero-fee home loan transfer offer (A), advertises it on TV and social media (B), trains staff to explain it clearly (C), and offers it through branches and a mobile app (D). Which elements of the marketing mix are A, B, C and D?""",
  "Price, Promotion, People, Place", ["Product, Promotion, Process, Place", "Price, Physical evidence, People, Process",
   "Product, Place, People, Promotion"],
  "Fees and charges = Price; advertising = Promotion; staff = People; channels = Place.")

S('C1', """Which is NOT one of the 7 Ps of services marketing?""",
  "Presence", ["Physical evidence", "Process", "People"],
  "The 7 Ps are Product, Price, Place, Promotion, People, Process and Physical evidence.")

S('C1', """Consider these statements on marketing in banks:
1. In digital banking, 'Place' has no physical boundary.
2. 'Price' in banking includes interest rates, fees and service charges.
3. Assurance in service quality covers staff knowledge, courtesy and ability to inspire trust.
4. Proactive marketing waits for customers to approach the bank.
Which are correct?""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Proactive marketing anticipates needs and approaches customers first.")

# ---------------- C2 Delivery channels ----------------
S('C2', """A customer's ATM withdrawal of ₹10,000 failed but her account was debited. The bank reversed it on the 9th calendar day. What is the rule?""",
  "Reverse within T+5 days; ₹100 a day after that",
  ["No time limit, as long as it is reversed", "Reverse within T+10 days; no compensation",
   "Reverse within T+7 days; ₹500 a day after that"],
  "RBI's TAT harmonisation: failed ATM debits must be auto-reversed within T+5 days; compensation of ₹100 a day applies after that.")

S('C2', """A customer reports an unauthorised electronic debit on the 2nd working day after receiving the bank's alert; there was no negligence on his part. Under RBI's customer-liability rules:""",
  "His liability is zero, and the bank must credit the amount within 10 working days",
  ["He bears the full loss because he did not report it on the same day", "His liability is capped at ₹25,000",
   "The bank may decide liability at its discretion"],
  "Zero liability applies when a third-party breach is reported within 3 working days. A shadow credit must be given within 10 working days of reporting.")

S('C2', """Consider these statements on ATMs and channels:
1. White-label ATMs are set up and operated by non-bank entities authorised by RBI.
2. Customers get at least 5 free transactions a month at their own bank's ATMs.
3. Off-site ATMs are located within the bank's branch premises.
4. POS terminals can also be used for cash withdrawal within limits set by RBI.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "On-site ATMs are in branch premises; off-site ATMs are elsewhere.")

# ---------------- C3 Delivery models ----------------
S('C3', """Sagar Bank uses (P) agents who open accounts and accept deposits and withdrawals in villages, and (Q) persons who only identify customers and refer them to the branch. What are P and Q?""",
  "P – business correspondents; Q – business facilitators", ["P – business facilitators; Q – business correspondents",
   "P – direct selling agents; Q – business correspondents", "P – recovery agents; Q – DSAs"],
  "BCs can undertake transactions on behalf of the bank; BFs only refer and facilitate, without handling money.")

S('C3', """A bank pays its DSAs only on the volume of loans sourced. Which risk is the bank most exposed to, and what is the remedy?""",
  "Mis-selling; code of conduct and monitoring",
  ["Liquidity risk; maintaining a higher CRR with RBI", "Market risk; hedging through interest rate swaps", "No risk; the DSA bears all losses on such loans"],
  "Volume-based pay pushes DSAs to mis-sell. RBI requires a code of conduct, training and monitoring, and the bank remains responsible.")

S('C3', """Under RBI's co-lending directions effective 1 January 2026, which statement is correct?""",
  "Each lender must keep at least 10% of every loan on its books",
  ["The bank must take exactly 80% and the NBFC exactly 20%", "Only housing and education loans can be co-lent by banks",
   "Any registered NBFC can co-lend without a board policy"],
  "The 2025 Co-Lending Directions replaced the old 80:20 bank–NBFC model with a minimum 10% retention by each lender.")

# ---------------- C4 CRM ----------------
S('C4', """Sagar Bank analyses customer data to find salaried customers likely to need a car loan and sends them targeted email offers. Which type of CRM is this, and which is NOT a typical benefit of CRM?""",
  "Analytical/marketing CRM; 'better regulatory compliance' is not a CRM benefit",
  ["Operational CRM; 'higher customer retention' is not a CRM benefit", "Collaborative CRM; 'cross-selling' is not a CRM benefit",
   "Analytical CRM; 'customer loyalty' is not a CRM benefit"],
  "Using data to target offers is analytical/marketing CRM. CRM benefits are retention, loyalty, cross-selling and profitability; compliance is not one of them.")

# ---------------- C5 Grievance / Ombudsman ----------------
S('C5', """A customer complained to his bank on 1 March. The bank rejected it on 20 March. Under the RBI Integrated Ombudsman Scheme, which statements are correct?
1. He can approach the Ombudsman since the bank has replied and he is not satisfied.
2. He must file with the Ombudsman within one year of the bank's reply.
3. Had the bank not replied, he could approach the Ombudsman after 30 days.
4. The appellate authority is the Governor of RBI.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "The appellate authority is the Executive Director in charge of RBI's Consumer Education and Protection Department.")

S('C5', """Which statement on customer-service institutions is correct now?""",
  "BCSBI is dissolved; RBI's CEPD is now the nodal department",
  ["BCSBI is dissolved and now runs the Integrated Ombudsman", "BCSBI continues; it was set up on the Narasimham Committee's advice",
   "BCSBI continues, and banks must resolve all complaints in 24 hours"],
  "BCSBI (set up on the Tarapore Committee's recommendation) was dissolved; CEPD is RBI's nodal department for consumer protection.")

# ---------------- C6 MKIS ----------------
S('C6', """Sagar Bank combines internal records, marketing intelligence from field staff, marketing research and analytical models to plan campaigns. Which statements are correct?
1. These are the four subsystems of a marketing information system (MKIS).
2. Data mining finds hidden patterns in large data sets.
3. A data warehouse stores integrated historical data for analysis.
4. MKIS is the same as the bank's accounting system.""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "MKIS supports marketing decisions; it is not the accounting system.")
