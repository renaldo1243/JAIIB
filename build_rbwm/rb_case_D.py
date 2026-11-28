"""May-2026-style cases: Module D (wealth management) and Home Loans additional reading (E)."""
from rb_qb import S

# ---------------- D1 WM products ----------------
S('D1', """Under SEBI's mutual fund categorisation, how are large-cap, mid-cap and small-cap companies defined?""",
  "Large: top 100; mid: 101st–250th; small: 251st onwards",
  ["Large: top 50; mid: 51st–150th; small: 151st onwards", "Large: top 100; mid: 101st–500th; small: 501st onwards",
   "Large: top 250; mid: 251st–500th; small: 501st onwards"],
  "SEBI (Oct 2017 categorisation): large cap = 1st–100th, mid cap = 101st–250th, small cap = 251st onwards, by full market capitalisation.")

S('D1', """Rajan, 45, wants (a) a fixed monthly payout from his existing mutual fund corpus after retirement, (b) to invest ₹10,000 every month in an equity fund now, and (c) to move a lump sum from a liquid fund to an equity fund in instalments. Which plans fit?""",
  "(a) SWP; (b) SIP; (c) STP", ["(a) SIP; (b) STP; (c) SWP", "(a) STP; (b) SIP; (c) SWP", "(a) SWP; (b) STP; (c) SIP"],
  "Systematic Withdrawal Plan pays out, Systematic Investment Plan invests regularly, Systematic Transfer Plan moves money between schemes.")

S('D1', """A couple with two children wants one health policy covering all four members with a shared sum insured, while the husband also wants high life cover at low cost for the family if he dies. Which products fit?""",
  "Family floater health policy; term insurance", ["Individual health policies; endowment policy",
   "Family floater health policy; money-back policy", "Group health policy; ULIP"],
  "A family floater shares one sum insured across members. Term insurance gives the highest life cover per rupee of premium.")

S('D1', """Consider these statements on investment products:
1. A zero-coupon bond pays no periodic interest; the return is the difference between issue price and face value.
2. REITs invest in income-generating real estate and distribute most of their income.
3. Sovereign Gold Bond issue price is based on the simple average of the closing price of 999-purity gold for the last 3 business days.
4. ELSS has a lock-in of 5 years.
Which are correct?""",
  "1, 2 and 3 only", ["1, 2 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "ELSS has a 3-year lock-in, the shortest among Section 80C investments.")

# ---------------- D2 Investment management / PMS / IB ----------------
S('D2', """Consider these statements comparing PMS and mutual funds:
1. In PMS the investor directly owns the securities in his own demat account.
2. The minimum investment in PMS is ₹50 lakh.
3. Mutual funds charge performance fees above a hurdle rate, while PMS charges only a fixed expense ratio.
4. PMS offers a more customised portfolio than a mutual fund.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "The pair is reversed: PMS may charge performance fees above a hurdle rate; mutual funds charge an expense ratio.")

S('D2', """In an investment bank, which pairing of functions and offices is correct?""",
  "Front – deals; middle – risk and control; back – settlement",
  ["Front – settlement; middle – deals; back – risk and control",
   "Front – risk and control; middle – settlement; back – deals",
   "Front – deals; middle – settlement; back – risk and control"],
  "The middle office handles risk management, compliance and control; the back office handles settlement and record-keeping.")

S('D2', """A fund manager holds stocks in the same proportion as the Nifty 50 and rebalances only when the index changes. Another changes holdings frequently to beat the market. Which pair describes them?""",
  "Passive; active", ["Active; passive", "Discretionary; non-discretionary",
   "Advisory; discretionary"],
  "Index tracking is passive management; trying to outperform through selection and timing is active management.")

S('D2', """In a public issue, the underwriter agrees that if the full issue is not subscribed, the entire issue will be cancelled. This is:""",
  "All-or-none underwriting", ["Best-efforts underwriting", "Firm-commitment underwriting", "Standby underwriting"],
  "All-or-none: the issue goes through only if fully subscribed. In firm commitment the underwriter buys the unsold portion; best efforts carries no guarantee.")

# ---------------- D3 Tax planning ----------------
S('D3', """Mr Arun, an Indian citizen working abroad, visited India for 130 days in FY 2025-26. His Indian income (other than foreign income) is ₹18 lakh, and he was in India for 400 days in the preceding four years. What is his residential status?""",
  "Resident but not ordinarily resident", ["Resident and ordinarily resident", "Non-resident", "Deemed resident, as an Indian citizen"],
  "For an Indian citizen visiting India with Indian income above ₹15 lakh, the 60-day test is replaced by 120 days. He stayed 130 days (≥120) and 365+ days in the preceding four years, so he is resident; such persons are treated as RNOR.")

S('D3', """Classify each receipt of Mrs Meena under the Income-tax Act:
1. Gift of ₹2 lakh from her father
2. Gift of ₹80,000 from a friend
3. Interest on her savings account
4. Rent from a flat she owns""",
  "1 – exempt; 2 – other sources; 3 – other sources; 4 – house property", ["1 – other sources; 2 – exempt; 3 – other sources; 4 – house property",
   "1 – exempt; 2 – exempt; 3 – house property; 4 – business income", "1 – capital gains; 2 – other sources; 3 – other sources; 4 – other sources"],
  "Gifts from relatives are exempt. Gifts from non-relatives above ₹50,000 in a year are taxable under 'other sources' (Sec 56). Interest is 'other sources'; rent is 'house property'.")

S('D3', """Consider these statements on the new tax regime (Sec 115BAC):
1. A standard deduction of ₹75,000 is available to salaried employees.
2. Deductions under Section 80C and 80D are not available.
3. HRA and LTA exemptions are not available.
4. The new regime is the default unless the taxpayer opts out.
Which are correct?""",
  "1, 2, 3 and 4", ["1 and 2 only", "2 and 3 only", "2, 3 and 4 only"],
  "All four are correct for FY 2025-26: standard deduction ₹75,000 is allowed; Chapter VI-A deductions (except a few like 80CCD(2)) and HRA/LTA are not; the new regime is the default.")

S('D3', """Which of these qualify for deduction under Section 80C (old regime) within the ₹1.5 lakh limit?
1. Principal repayment of a housing loan
2. Tuition fees for two children
3. Interest on an education loan
4. ELSS investment""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Education-loan interest is deductible under Section 80E, not 80C.")

S('D3', """Mr Sunil sells (a) a flat held for 30 months and (b) listed equity shares held for 10 months. How are the gains classified?""",
  "(a) long-term; (b) short-term", ["(a) short-term; (b) long-term", "Both long-term", "Both short-term"],
  "Immovable property becomes long-term after 24 months; listed equity shares after 12 months.")

S('D3', """Mrs Rekha made a long-term capital gain of ₹70 lakh on selling a plot. She wants to save tax by buying bonds under Section 54EC. Which is correct?""",
  "Up to ₹50 lakh within 6 months; 5-year lock-in",
  ["The full ₹70 lakh within 1 year; 3-year lock-in", "Up to ₹50 lakh within 2 years; 3-year lock-in",
   "Not allowed; 54EC covers only residential houses"],
  "Section 54EC: investment in specified bonds within 6 months, maximum ₹50 lakh, lock-in of 5 years. Section 54 relates to investment in a residential house.")

# ---------------- D4 Other financial services ----------------
S('D4', """Match each government scheme with its features:
P. PMSBY
Q. PMJJBY
R. APY
1. Life cover of ₹2 lakh, premium ₹436 a year, entry age 18–50
2. Accidental death/disability cover of ₹2 lakh, premium ₹20 a year, age 18–70
3. Guaranteed pension of ₹1,000–5,000 a month from age 60, entry age 18–40""",
  "P–2, Q–1, R–3", ["P–1, Q–2, R–3", "P–2, Q–3, R–1", "P–3, Q–1, R–2"],
  "PMSBY = accident cover at ₹20; PMJJBY = life cover at ₹436; APY = pension, entry 18–40.")

S('D4', """Which of these are para-banking activities that banks may undertake departmentally or through subsidiaries?
1. Bancassurance
2. Portfolio management services
3. Depository participant services
4. Accepting current deposits""",
  "1, 2 and 3 only", ["1, 2 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Accepting deposits is core banking, not para-banking.")

S('D4', """An MSME supplier wants to get its receivables from a large company discounted quickly without recourse. Which platform serves this purpose?""",
  "TReDS", ["NACH", "CERSAI", "INFINET"],
  "The Trade Receivables Discounting System lets MSMEs auction receivables on large buyers to financiers.")

# ---------------- E1 Home loan appraisal / mortgage ----------------
S('E1', """A borrower creates equitable mortgages on the same property in favour of Bank A on 10 March and Bank B on 2 February. Both mortgages are valid. Which bank has priority? (Note: equitable mortgage is valid only in notified towns.)""",
  "Bank B, as its charge was created first",
  ["Bank A, because it lent the larger amount", "Both rank equally, being equitable mortgages",
   "Bank A, as the later mortgage overrides"],
  "Priority of charges goes by date of creation. Equitable mortgage by deposit of title deeds is valid only in notified towns.")

S('E1', """A director mortgages his personal flat to secure a loan given to his company. Where must the charge be registered?""",
  "The property registration authority, as the flat is his own",
  ["The Registrar of Companies, since the loan is to the company", "RBI's CRILC database, as it is a bank loan", "No registration is needed, as it is a personal guarantee"],
  "Charge registration with the RoC applies to charges on the company's own assets. A personal property mortgage is registered under the property/security registration laws.")

S('E1', """Consider these statements on home-loan appraisal:
1. Legal scrutiny of title deeds is done before sanction.
2. CERSAI is the central registry set up under the SARFAESI Act.
3. The valuer's report should be cross-checked rather than accepted blindly.
4. A general power of attorney is narrower in scope than a special power of attorney.
Which are correct?""",
  "1, 2 and 3 only", ["1 and 4 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "A special power of attorney is limited to specific acts; a general power of attorney is wider.")

# ---------------- E2 Housing tax benefits ----------------
S('E2', """Mr and Mrs Rao took a joint home loan for a self-occupied house they co-own. Interest paid this year is ₹5 lakh and principal ₹3 lakh, shared equally. Under the old regime, what is the maximum each can claim?""",
  "Up to ₹2 lakh interest under Sec 24(b) and ₹1.5 lakh principal under Sec 80C each",
  ["₹2 lakh interest and ₹1.5 lakh principal in total, shared between them", "Only one of them can claim, as the loan is joint",
   "Up to ₹5 lakh interest each under Sec 24(b)"],
  "Each co-borrower who is also a co-owner can claim separately, within their own limits.")

S('E2', """Which statements on housing-loan tax benefits are correct?
1. Section 24(b) interest deduction for self-occupied property is limited to ₹2 lakh.
2. Section 80EE gives an additional interest deduction for eligible first-time buyers.
3. Section 80EE covers principal repayment.
4. Section 24(b) applies only to residential property.""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Section 80EE is for interest, not principal. Principal repayment is under Section 80C.")

# ---------------- E3 TVM / EMI / capital gains ----------------
S('E3', """A home loan of ₹20 lakh is taken at 9% p.a. for 15 years, repayable in monthly EMIs. What is the EMI, approximately?""",
  "₹20,285", ["₹11,111", "₹15,000", "₹25,350"],
  "EMI = P·r(1+r)ⁿ/((1+r)ⁿ − 1), with r = 0.75% and n = 180: about ₹20,285.")

S('E3', """A customer needs ₹10 lakh after 5 years. The deposit gives 8% p.a. compounded annually. How much must he deposit today?""",
  "About ₹6.81 lakh", ["About ₹6.00 lakh", "About ₹7.35 lakh", "About ₹9.26 lakh"],
  "PV = 10,00,000 ÷ (1.08)⁵ = 10,00,000 ÷ 1.4693 ≈ ₹6,80,583.")

S('E3', """Using the Rule of 72, in about how many years will money double at 8% p.a., and what rate doubles it in 6 years?""",
  "9 years; 12%", ["8 years; 12%", "9 years; 10%", "7.2 years; 13%"],
  "Years = 72 ÷ 8 = 9. Rate = 72 ÷ 6 = 12%.")

S('E3', """Consider these statements on compounding and annuities:
1. The more frequent the compounding, the higher the effective annual rate.
2. In an annuity due, payments are made at the beginning of each period.
3. The future value of an annuity due is lower than that of an ordinary annuity with the same payments.
4. Monthly compounding at 12% p.a. gives an effective rate above 12%.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Payments made earlier earn more interest, so an annuity due has the higher future value.")

# ---------------- E4 Valuation / sinking fund / reverse mortgage ----------------
S('E4', """A building costs ₹50 lakh, has a life of 40 years and a salvage value of ₹10 lakh. The valuer uses the straight-line method. What is the annual depreciation and the depreciated value after 10 years?""",
  "₹1 lakh a year; ₹40 lakh", ["₹1.25 lakh a year; ₹37.5 lakh", "₹1 lakh a year; ₹30 lakh", "₹1.25 lakh a year; ₹40 lakh"],
  "Depreciation = (50 − 10) ÷ 40 = ₹1 lakh a year; after 10 years: 50 − 10 = ₹40 lakh.")

S('E4', """A property owner wants to replace a lift worth ₹12 lakh after 10 years. The annual sinking-fund factor for 10 years at the given rate is 0.0627. How much must be set aside each year?""",
  "₹75,240", ["₹1,20,000", "₹62,700", "₹1,91,388"],
  "Annual instalment = amount × sinking-fund factor = 12,00,000 × 0.0627 = ₹75,240.")

S('E4', """Consider these statements on reverse mortgage loans:
1. They are for senior citizens aged 60 and above who own a self-occupied house.
2. The maximum loan tenure is 20 years.
3. Payments received by the borrower are taxable as income.
4. The borrower need not repay during his lifetime while he lives in the house.
Which are correct?""",
  "1, 2 and 4 only", ["1, 2 and 3 only", "2, 3 and 4 only", "1, 2, 3 and 4"],
  "Amounts received under a reverse mortgage are not treated as income; they are exempt.")

S('E4', """In valuing a large urban plot, the valuer divides it into front, middle and rear strips and applies a lower rate to the deeper strips. This is:""",
  "The belting method", ["The rent capitalisation method", "The development method", "The comparable sales method"],
  "The belting method values deeper parts of a plot at lower rates because the frontage is more valuable.")
