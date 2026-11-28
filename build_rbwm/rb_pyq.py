"""RBWM recalled papers (Jun 2024 - May 2026) -> app PYQs."""
import json, re, random, difflib, os
from rb_helpers import tidy
from chmap import CH
HERE = os.path.dirname(os.path.abspath(__file__))
TAG = {'Jun 2024': 'Jun24', 'Oct 2024': 'Oct24', 'May 2025': 'May25', 'Nov 2025': 'Nov25', 'May 2026': 'May26'}
FIXED_PAT = re.compile(r'^(all|none|both|neither|either|only)\b', re.I)
NOSHUF = re.compile(r'\b(both|either)\s+[A-D]\b|\b[A-D]\s*(and|&)\s*[A-D]\b', re.I)
DROP = {'RB-Nov25-Q55', 'RB-Nov25-Q40', 'RB-May25-Q39', 'RB-Jun24-Q46', 'RB-May25-Q45'}
KEYFIX = {
 'RB-May26-Q30': ('15 calendar days', 'Under the RBI Settlement of Claims in respect of Deceased Customers of Banks Directions, 2025, deposit claims must be settled within 15 calendar days of receiving all documents.'),
 'RB-May26-Q58': ('Appropriate property/security registration authority, as the property belongs personally to the director', 'The charge is on the director’s personal property, not on the company’s assets, so it is not registered with the RoC; it is registered with the authority that registers that property/security.'),
 'RB-Oct24-Q55': ('Both A & B', 'Under the new tax regime, both LTA and HRA exemptions are not available (nor conveyance and most Chapter VI-A deductions).'),
}
KEYNOTE = ' Answer corrected: the coaching key for this recalled question was wrong or outdated.'
EXTRA = {
 'RB-May25-Q10': ' Update: BSBDA rules revised from 1 April 2026 (RBI amendment, Dec 2025): at least 4 free withdrawals a month with digital transactions (UPI/NEFT/IMPS/RTGS/PoS) not counted, free ATM-cum-debit card, no minimum balance.',
 'RB-May25-Q15': ' Update: from 1 April 2026, at least 4 free withdrawals a month; digital transactions are not counted.',
 'RB-Oct24-Q13': ' Update: from 1 April 2026 a free ATM-cum-debit card must be given with BSBDA.',
}
OPTFIX = {'RB-May26-Q28': {3: '1, 2, 3, 4 and 5'}}
QS = []
for s, tag in TAG.items():
    for r in json.load(open(os.path.join(HERE, f"raw_{s.replace(' ', '')}.json"))):
        qid = f"RB-{tag}-Q{r['n']}"
        if qid in DROP: continue
        opts = [tidy(x) for x in r['o']]
        for i, t in OPTFIX.get(qid, {}).items(): opts[i] = t
        opts = [re.sub(r'Both\s*A\s*&\s*B', 'Both A & B', o) for o in opts]
        stem = tidy(r['s'])
        if len(set(opts)) < 4 or any(re.search(r'\bQ ?\d+\b', o) for o in opts) or any(o.strip() == '' for o in opts): continue
        a = 'ABCD'.index(r['ans'])
        fix = KEYFIX.get(qid)
        if fix: a = [o.replace(' ', '').replace('\n', '') for o in opts].index(fix[0].replace(' ', ''))
        ch = CH[s][r['n'] - 1] if r['n'] <= len(CH[s]) else 'A1'
        if ch == 'X': continue
        rnd = random.Random(qid)
        tail = [i for i, o in enumerate(opts) if FIXED_PAT.match(o.strip())]
        head = [i for i in range(4) if i not in tail]
        combo = all(re.fullmatch(r'[IVX0-9,and&only ]+', o) for o in opts)
        if not combo and not any(NOSHUF.search(o) for o in opts): rnd.shuffle(head)
        order = head + tail
        w = re.split(r'Covered by [Ee]du[Tt]ap', r['w'] or '')[0].strip()
        if s == 'Oct 2024':
            w = re.sub(r'%(?=\d)', '₹', w); w = re.sub(r'(?:(?<=\s)|^)[e©]\s+', '', w)
        w = re.sub(r'\b(option|Option) [A-D]\b', 'this option', w)
        w = re.sub(r'(?<![A-Za-z])\(?[A-D]\) is\b', 'It is', w)
        if fix: w = fix[1] + KEYNOTE
        if len(w) < 30: w = f"Correct answer: {opts[a]}. " + w
        w += EXTRA.get(qid, '')
        QS.append({'id': qid, 'ch': ch, 's': stem, 'o': [opts[i] for i in order], 'a': order.index(a), 'w': w,
                   'src': f"PYQ · {s} (recalled)", '_sess': s})
def norm(t): return re.sub(r'[^a-z0-9]', '', t.lower())
for i, q in enumerate(QS):
    also = [p['_sess'] for p in QS[:i] if p['_sess'] != q['_sess'] and difflib.SequenceMatcher(None, norm(p['s']), norm(q['s'])).ratio() > 0.85]
    if also: q['src'] += ' · also asked ' + ', '.join(dict.fromkeys(also))
for q in QS: q.pop('_sess')
if __name__ == '__main__':
    from collections import Counter
    print(len(QS), Counter(q['src'][6:14] for q in QS))
    for qid in ['RB-Jun24-Q21', 'RB-Oct24-Q24', 'RB-May25-Q32', 'RB-Nov25-Q65', 'RB-May26-Q71', 'RB-Jun24-Q63', 'RB-Oct24-Q59', 'RB-May25-Q80']:
        q = next((x for x in QS if x['id'] == qid), None)
        print(qid, q['ch'] if q else '-', (q['s'][:80] if q else 'missing').replace('\n', ' '))
