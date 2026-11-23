"""Edutap recalled AFM papers (May 2023 - Nov 2025) -> app PYQs. Jun 2024 glyphs repaired via OCR."""
import json, re, os, random, difflib
from qb import QS, FIXED_PAT

HERE = os.path.dirname(__file__)
RAW = json.load(open(os.path.join(HERE, 'edutap_fixed.json')))
TAG = {'May 2023': 'May23', 'Oct 2023': 'Oct23', 'Jun 2024': 'Jun24', 'Oct 2024': 'Oct24', 'May 2025': 'May25', 'Nov 2025': 'Nov25'}

# keyword -> chapter (first match wins; order matters: specific before general)
RULES = [
 ('D2', r'\bGST\b|IGST|CGST|SGST|GSTR|input tax credit|composition scheme|place of supply|time of supply|e-way|reverse charge'),
 ('D1', r'income.?tax|80C|80D|80TT|80U|80G|80E|80QQB|80RRB|80DD|\bTDS\b|\bTCS\b|assessment year|previous year|HUF|PAN\b|Form 15|deduction under|Section 80|tax regime|capital gain|rebate|charitable trust'),
 ('D5', r'standard cost|variance|ideal standard|basic standard|attainable standard'),
 ('D6', r'budget(?!ing\b.*capital)|budgetary|zero.?based|ZBB'),
 ('D4', r'marginal cost|break.?even|BEP|P/V|contribution|margin of safety|absorption cost|key factor|limiting factor|make or buy|CVP|cost.volume'),
 ('D3', r'cost account|costing|cost unit|cost cent|overhead|prime cost|process loss|normal loss|abnormal|job cost|batch cost|contract cost|operating cost|escalation|by-product|joint product|element of cost'),
 ('C10', r'derivative|option(s)? (contract|buyer|writer)|\bcall option|\bput option|futures|forward rate agreement|\bFRA|swap|hedg|strike price|in the money|out of the money|premium on option|\bOTC\b'),
 ('C8', r'\blease|lessor|lessee|hire purchase|wet lease|dry lease'),
 ('C5', r'foreign exchange|forex|exchange rate|\bspot\b|forward (rate|margin|points|contract|cover)|direct quote|indirect quote|nostro|vostro|TT buying|TT selling|bill buying|cross rate|USD|INR|\$|€|£|purchasing power parity|interest rate parity|FEDAI|merchant rate|dealing room'),
 ('C4', r'\bbond|debenture.*(yield|valu)|yield to maturity|\bYTM|current yield|coupon|duration|convexity|zero.?coupon|callable|puttable|price.yield'),
 ('C7', r'NPV|net present value|\bIRR\b|internal rate of return|payback|profitability index|capital budgeting|investment appraisal|accounting rate of return|\bARR\b|project appraisal|DSCR|discounted cash'),
 ('C6', r'cost of capital|WACC|cost of equity|cost of debt|CAPM|\bbeta\b|capital structure|leverage|trading on equity|Modigliani|\bMM\b|net income approach|NOI approach|Gordon|dividend growth|risk.free|market risk premium|alpha|security market line'),
 ('C9', r'working capital|operating cycle|cash cycle|MPBF|Tandon|Nayak|commercial paper|certificate of deposit|factoring|forfaiting|TReDS|inventory management|EOQ|receivables management|cash credit|overdraft|non-fund|bank guarantee|letter of credit|bills discounting'),
 ('C3', r'simple interest|compound interest|annuity|EMI|perpetuity|present value|future value|time value|rule of 72|effective (annual )?rate|compounded|sinking fund|amortis|amortiz|loan repayment'),
 ('C2', r'ratio|turnover|debt.?equity|TOL|TNW|return on|ROCE|ROE|\bROI\b|EPS|P/E|dividend yield|payout|interest coverage|current assets? to|liquidity|solvency|window dressing|gross profit margin|net profit margin|debtors collection|stock turnover'),
 ('C1', r'business organi[sz]ation|sole proprietor|partnership|\bLLP\b|financial management|wealth maximi|profit maximi|agency|dividend (policy|decision|theor)|Walter|Lintner|CSR|corporate social|financial decision|investment decision|financing decision|stakeholder'),
 ('B5', r'banking compan|Third Schedule|Schedule \d+|Form A|Form B|NPA|non.performing|IRAC|provisioning|Banking Regulation Act|statutory reserve|CRR|SLR|balance sheet of (a )?bank|bank.s (balance sheet|profit)|Section 29|Section 17|interest expended|interest earned'),
 ('B6', r'computeri[sz]ed|computer|software|CBS|core banking|ERP|database|data processing|online real.time|batch processing|neo bank|digital|cyber|maker.checker|ATM'),
 ('B4', r'cash flow statement|AS.?3\b|Ind AS.?7|operating activit|investing activit|financing activit|fund flow|cash equivalents|direct method|indirect method'),
 ('B3', r'Schedule III|Sch(edule)? III|balance sheet of (a )?compan|EPS|earnings per share|AS.?20|diluted|bonus share|right(s)? issue|buy.?back|redemption of|debentures?|preference share|reserve|dividend|profit (prior|before) incorporation|amalgamation|statement of profit and loss of compan'),
 ('B2', r'compan(y|ies)|share capital|shares|forfeit|calls in arrear|securities premium|allotment|prospectus|memorandum|articles|private compan|public compan|government compan|one person|OPC|sweat equity|ESOP|issue of shares|Section 43|Section 5[234]|limited by guarantee'),
 ('B1', r'final accounts|trading account|profit and loss account|manufacturing account|adjustment|closing stock|outstanding|prepaid|accrued|depreciation.*adjust|bad debts|provision for doubtful|non.profit|receipts and payments|income and expenditure|partnership.*(profit|capital)|appropriation'),
 ('A9', r'audit|auditor|inspection|concurrent|forensic|internal control|fraud|revenue leakage|inter.?branch|reconciliation of inter|risk.based|statutory audit|back office|front office'),
 ('A8', r'bill of exchange|bills? (receivable|payable)|promissory note|due date|days of grace|drawer|drawee|endorse|accommodation bill|dishonou?r|noting|retire|renewal of bill|negotiable instrument|cheque'),
 ('A7', r'capital (expenditure|receipt)|revenue (expenditure|receipt)|deferred revenue|capital or revenue|AS.?16|borrowing cost'),
 ('A6', r'depreciation|written down|WDV|straight line|SLM|diminishing balance|useful life|residual value|scrap value|AS.?10|AS.?6\b|amortis'),
 ('A5', r'bank reconciliation|BRS|pass ?book|cash ?book'),
 ('A4', r'trial balance|suspense|error of|errors? (of )?(principle|omission|commission)|compensating error|rectification|rectif'),
 ('A3', r'journal|ledger|subsidiary book|day book|petty cash|purchase book|sales book|returns? book|voucher|posting|imprest|double entry|golden rule|debit the|personal account|real account|nominal account'),
 ('A2', r'concept|convention|accounting equation|going concern|accrual|matching|prudence|conservatism|consistency|materiality|entity|dual aspect|historical cost|money measurement|book.?keeping|accountancy|accounting process|users of accounts|financial statements must'),
 ('A1', r'\bAS.?\d+|Ind AS|IFRS|accounting standard|GAAP|ICAI|NFRA'),
]
RULES = [(c, re.compile(p, re.I)) for c, p in RULES]

def chapter(r):
    text = r['s'] + ' ' + ' '.join(r['o'])
    for c, p in RULES:
        if p.search(r['s']): return c
    for c, p in RULES:
        if p.search(text): return c
    return 'A2'

KEEP = re.compile(r'^\s*(\d+[\.\)]|[IVX]+[\.\)]|[ivx]+[\.\)]|•|[a-dA-D][\.\)]\s|Statement|List|Column|To\s|[A-Z][\w\s/&.]*(A/c|Account)\s+Dr|Year|Particulars|Assets|Liabilities|Project|Company|Item|Bond|Option|Machine|Product)')
def unwrap(t):
    lines = [x for x in t.split('\n')]
    out = []
    for x in lines:
        if out and not KEEP.match(x) and not re.search(r'\s{3,}\S', x) and not re.search(r'\s{3,}\S', out[-1]):
            out[-1] = out[-1].rstrip() + ' ' + x.strip()
        else:
            out.append(x)
    return '\n'.join(out)
def tidy(t):
    t = unwrap(t)
    t = re.sub(r'\(\s*[S ]?elect the most\s+appropriate\s+answer\s+from\s+the\s+options\s+given\s+below\s*\)?', '', t, flags=re.I)
    t = re.sub(r'\(\s*[S ]?elect the most\s*$', '', t, flags=re.I)
    t = re.sub(r'(?m)^\s*\|\.', 'I.', t); t = re.sub(r'(?m)^\s*Il\.', 'II.', t)
    t = re.sub(r'\b1l(and|only)\b', r'1 \1', t); t = re.sub(r'\bl(and)\b', r'1 \1', t)
    t = re.sub(r'(\d)(and|only)\b', r'\1 \2', t); t = re.sub(r'\b(and)(\d)', r'\1 \2', t)
    t = re.sub(r'(\d),(\d)(?=\s|,| and)', lambda m: m.group(0) if len(m.group(2)) > 1 else m.group(1) + ', ' + m.group(2), t)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n\s*\n', '\n', t)
    return t.strip()

def damaged(r):
    s = r['s']; o = r['o']
    if re.match(r'^(hat|hich|hen|ection|f |n |nder|or )', s): return True
    if any(x.strip() in ('AS', '') or re.search(r'^(,|and\b|only\b)|\band only\b|₹\s+,|\band$|^\d?\s*,\s*$', x.strip()) for x in o): return True
    if re.search(r'\b(elect|ccurring|tandard|heet)\b', s) and r['sess'] == 'Jun 2024': return True
    return False

out, seen, dropped = [], [], []
for r in RAW:
    r = dict(r); r['s'] = tidy(r['s']); r['o'] = [tidy(x) for x in r['o']]
    if damaged(r) or len(set(r['o'])) < 4: dropped.append((r['sess'], r['n'])); continue
    out.append(r)

# repeats across sessions
def norm(t): return re.sub(r'[^a-z0-9]', '', t.lower())
for i, r in enumerate(out):
    r['also'] = []
    for p in out[:i]:
        if p['sess'] != r['sess'] and difflib.SequenceMatcher(None, norm(p['s']), norm(r['s'])).ratio() > 0.85:
            r['also'].append(p['sess'])

OVR = {'AF-May23-Q22': 'C9', 'AF-May23-Q25': 'C7', 'AF-May23-Q30': 'A9', 'AF-May23-Q31': 'A1', 'AF-May23-Q34': 'B3', 'AF-May23-Q37': 'A3', 'AF-May23-Q38': 'A3', 'AF-May23-Q40': 'B1', 'AF-Oct23-Q2': 'B1', 'AF-Oct23-Q3': 'A9', 'AF-Oct23-Q6': 'B1', 'AF-Oct23-Q9': 'C1', 'AF-Oct23-Q10': 'C7', 'AF-Oct23-Q12': 'C6', 'AF-Oct23-Q14': 'A1', 'AF-Oct23-Q20': 'D4', 'AF-Oct23-Q21': 'A2', 'AF-Oct23-Q23': 'A1', 'AF-Oct23-Q25': 'A3', 'AF-Oct23-Q26': 'B3', 'AF-Oct23-Q28': 'D4', 'AF-Oct23-Q29': 'A1', 'AF-Oct23-Q30': 'C3', 'AF-Oct23-Q31': 'A9', 'AF-Oct23-Q32': 'B3', 'AF-Oct23-Q33': 'A5', 'AF-Oct23-Q35': 'C1', 'AF-Oct23-Q37': 'B3', 'AF-Oct23-Q45': 'A1', 'AF-Oct23-Q60': 'B4', 'AF-Oct23-Q62': 'A3', 'AF-Oct23-Q66': 'A2', 'AF-Oct23-Q72': 'D3', 'AF-Jun24-Q2': 'A3', 'AF-Jun24-Q4': 'A1', 'AF-Jun24-Q8': 'A1', 'AF-Jun24-Q14': 'A2', 'AF-Jun24-Q25': 'C1', 'AF-Jun24-Q28': 'B3', 'AF-Jun24-Q29': 'A2', 'AF-Jun24-Q33': 'B3', 'AF-Jun24-Q34': 'A3', 'AF-Jun24-Q35': 'B4', 'AF-Jun24-Q60': 'D4', 'AF-Oct24-Q3': 'A3', 'AF-Oct24-Q4': 'A5', 'AF-Oct24-Q5': 'A1', 'AF-Oct24-Q6': 'A3', 'AF-Oct24-Q9': 'A5', 'AF-Oct24-Q11': 'A2', 'AF-Oct24-Q12': 'C9', 'AF-Oct24-Q15': 'A3', 'AF-Oct24-Q16': 'A7', 'AF-Oct24-Q17': 'A9', 'AF-Oct24-Q19': 'A7', 'AF-Oct24-Q22': 'B4', 'AF-Oct24-Q26': 'A2', 'AF-Oct24-Q27': 'B4', 'AF-Oct24-Q30': 'B3', 'AF-Oct24-Q32': 'B1', 'AF-Oct24-Q33': 'B3', 'AF-Oct24-Q34': 'C7', 'AF-Oct24-Q35': 'B6', 'AF-Oct24-Q37': 'C3', 'AF-Oct24-Q39': 'C7', 'AF-Oct24-Q43': 'C6', 'AF-Oct24-Q47': 'D4', 'AF-Oct24-Q49': 'D4', 'AF-Oct24-Q51': 'D1', 'AF-May25-Q5': 'A2', 'AF-May25-Q11': 'A4', 'AF-May25-Q13': 'A2', 'AF-May25-Q16': 'A8', 'AF-May25-Q20': 'B5', 'AF-May25-Q24': 'B2', 'AF-May25-Q25': 'B6', 'AF-May25-Q29': 'A2', 'AF-May25-Q31': 'B3', 'AF-May25-Q40': 'D3', 'AF-May25-Q47': 'C2', 'AF-May25-Q49': 'C2', 'AF-May25-Q50': 'C2', 'AF-May25-Q51': 'B1', 'AF-Nov25-Q3': 'A5', 'AF-Nov25-Q4': 'A5', 'AF-Nov25-Q8': 'A3', 'AF-Nov25-Q9': 'A1', 'AF-Nov25-Q11': 'A1', 'AF-Nov25-Q24': 'B6', 'AF-Nov25-Q25': 'A2', 'AF-Nov25-Q26': 'A3', 'AF-Nov25-Q28': 'B1', 'AF-Nov25-Q30': 'B2', 'AF-Nov25-Q32': 'A2', 'AF-Nov25-Q35': 'B1', 'AF-Nov25-Q37': 'A3', 'AF-Nov25-Q46': 'B3', 'AF-Nov25-Q51': 'C3', 'AF-Nov25-Q55': 'D3', 'AF-Nov25-Q56': 'B2'}
DROP_IDS = {'AF-Jun24-Q41','AF-May23-Q11','AF-May23-Q15','AF-Oct23-Q31','AF-Oct23-Q60','AF-Jun24-Q11','AF-Jun24-Q20','AF-Oct24-Q19','AF-May25-Q18','AF-Nov25-Q12'}
KEYFIX = {
 'AF-Oct23-Q46': ('16 June 2023', '13 May + 1 month = 13 June; add 3 days of grace = 16 June 2023.'),
 'AF-Jun24-Q23': ('16 June 2023', '13 May + 1 month = 13 June; add 3 days of grace = 16 June 2023.'),
 'AF-Oct24-Q9': ('1,87,000', 'Start from the cash-book overdraft ₹2,10,000. Cheques issued but not presented (₹33,000) have not yet reduced the bank balance, so the pass-book overdraft is lower: 2,10,000 − 33,000 = 1,77,000. Cheques deposited but not cleared (₹10,000) are not yet credited by the bank, so add back: 1,77,000 + 10,000 = ₹1,87,000.'),
 'AF-Oct24-Q47': ('88,000', 'Contribution per unit = 25 − (12 + 3) = ₹10. Fixed costs = 5,00,000 + 3,00,000 = ₹8,00,000. Units = (8,00,000 + 80,000) ÷ 10 = 88,000.'),
 'AF-Nov25-Q57': ('15th July 2024', 'For goods, time of supply is the earlier of (a) the date the invoice is issued and (b) the last date by which it should have been issued, which is the date of removal/supply (15 July). So 15 July 2024, not the delivery, invoice or payment date.'),
}
KEYNOTE = 'Answer corrected: the coaching key for this recalled question was wrong.'
EXTRA = {
 'AF-Nov25-Q38': ' Note: Section 17 of the BR Act says 20%, but RBI requires banks to transfer 25% to the Statutory Reserve. If both 20% and 25% appear, read whether the question says BR Act or RBI.',
 'AF-Nov25-Q39': ' Note: the 26% limit is the old rule; since Aug 2019 the Companies (Share Capital) Rules allow DVR shares up to 74% of total voting power. The IIBF book still shows 26%.',
}
NOSHUF = re.compile(r'\b(both|either)\s+[A-D]\b|\b[A-D]\s*(and|&)\s*[A-D]\b', re.I)
ADDED = []
for r in out:
    qid = f"AF-{TAG[r['sess']]}-Q{r['n']}"
    opts = r['o']; a = 'ABCD'.index(r['ans'])
    fix = KEYFIX.get(qid)
    if fix: a = [o.replace(' ', '') for o in opts].index(fix[0].replace(' ', ''))
    rnd = random.Random(qid)
    tail = [i for i, o in enumerate(opts) if FIXED_PAT.match(o.strip())]
    head = [i for i in range(4) if i not in tail]
    combo = all(re.fullmatch(r'[IVX0-9, and&only]+', o.replace(' ', '')) for o in opts)
    if not combo and not any(NOSHUF.search(x) for x in opts): rnd.shuffle(head)
    order = head + tail
    o = [opts[i] for i in order]
    w = r['w'] or ''
    w = re.sub(r'Module [A-D]\s*[–-]\s*Chapter \d+\s*[–-]\s*Page \d+\s*', '', w).strip()
    w = re.sub(r'\b(option|Option) [A-D]\b', 'this option', w)
    w = re.sub(r'\(?\b[A-D]\) is\b', 'It is', w)
    w = re.split(r'Covered by [Ee]du[Tt]ap', w)[0].strip()
    if r['sess'] == 'Jun 2024':
        w = re.sub(r'%(?=\d)', '₹', w); w = re.sub(r'(?:(?<=\s)|^)[e©]\s+', '', w)
    if fix: w = fix[1] + ' ' + KEYNOTE
    if len(w) < 30: w = f"Correct answer: {opts[a]}. " + w
    w += EXTRA.get(qid, '')
    src = f"PYQ · {r['sess']} (recalled)" + (f" · also asked {', '.join(dict.fromkeys(r['also']))}" if r['also'] else '')
    if qid in DROP_IDS or any(re.search(r'\bQ ?\d+\b', x) for x in opts): dropped.append(qid); continue
    q = {"id": qid, "ch": OVR.get(qid) or chapter(r), "s": r['s'], "o": o, "a": order.index(a), "w": w, "src": src}
    QS.append(q); ADDED.append(q)
if __name__ == '__main__':
    from collections import Counter
    print('added', len(ADDED), 'dropped', len(dropped), dropped)
    print(Counter(q['ch'] for q in ADDED))
