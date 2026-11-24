"""Build bank_afm.json + notes_afm.json for the prep app."""
import json, importlib, sys, os, re
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
import qb

CHAPTERS = ['A1','A2','A3','A4','A5','A6','A7','A8','A9',
            'B1','B2','B3','B4','B5','B6',
            'C1','C2','C3','C4','C5','C6','C7','C8','C9','C10',
            'D1','D2','D3','D4','D5','D6']
built = []
for c in CHAPTERS:
    if os.path.exists(os.path.join(os.path.dirname(__file__), f'ch_{c}.py')):
        importlib.import_module(f'ch_{c}')
        built.append(c)
import pyq_may26  # adds PYQs
import pyq_edutap  # May 2023 - Nov 2025 recalled papers
for tf in ['trap_A','trap_B','trap_C','trap_D','case_A','case_B','case_C','case_D','case_E']:
    if os.path.exists(os.path.join(os.path.dirname(__file__), tf+'.py')):
        importlib.import_module(tf)

out_dir = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/JAIIB'
# keep only questions for chapters whose notes exist (release in batches)
DROP_BASIC = set(os.environ.get('DROP','A B C D').split())  # learner wants exam-level only
bank = [q for q in qb.QS if q['ch'] in built and not (qb.is_basic(q) and q['ch'][0] in DROP_BASIC)]
for q in bank:
    q['lv'] = 'basic' if qb.is_basic(q) else 'exam'
from len_fix import FIX
_byid={q['id']:q for q in bank}
for qid,m in FIX.items():
    q=_byid[qid]
    for old,new in m.items():
        if old==new: continue
        assert old in q['o'], (qid, old)
        q['o'][q['o'].index(old)] = new
    assert len(set(q['o']))==4, qid
# ---- paper references for original exam-level questions ----
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
SESS_ORDER = ['May 2026','Nov 2025','May 2025','Oct 2024','Jun 2024','Oct 2023','May 2023']
pyqs = [q for q in bank if q['src'].startswith('PYQ')]
for q in pyqs:
    q['_sess'] = re.search(r'PYQ · (\w+ \d{4})', q['src']).group(1)
    q['_num'] = re.search(r'Q(\d+)$', q['id']).group(1)
txt = lambda q: q['s'] + ' ' + ' '.join(q['o'])
vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words='english').fit([txt(q) for q in bank])
P = vec.transform([txt(q) for q in pyqs])
for q in bank:
    if q['src'].startswith('PYQ'): continue
    sims = cosine_similarity(vec.transform([txt(q)]), P)[0]
    cand = sorted([(sims[i], p) for i, p in enumerate(pyqs) if p['ch'] == q['ch']], key=lambda x: -x[0])
    kind = 'Exam-style case' if q['id'].startswith('AF-H') else ('Trap drill' if q['id'].startswith('AF-G') else 'Exam-level practice')
    if cand and cand[0][0] >= 0.12:
        refs = [f"{p['_sess']} Q{p['_num']}" for sc, p in cand[:2] if sc >= 0.12]
        q['src'] = f"{kind} (original) · same concept as PYQ {' & '.join(refs)}"
    else:
        sess = sorted({p['_sess'] for p in pyqs if p['ch'] == q['ch']}, key=SESS_ORDER.index)
        q['src'] = f"{kind} (original) · chapter asked in {', '.join(sess[:4])}" if sess else f"{kind} (original)"
for q in pyqs: q.pop('_sess'); q.pop('_num')
ids = [q['id'] for q in bank]
assert len(ids) == len(set(ids)), 'duplicate ids'
for q in bank:
    assert len(q['o']) == 4 and 0 <= q['a'] < 4 and q['s'] and q['w'], q['id']
    assert len(set(q['o'])) == 4, ('duplicate options', q['id'])
    # explanations must not reference option letters
    assert not re.search(r'\b(option|Option) [A-D]\b|(?<![A-Za-z])\(?[A-D]\) is', q['w']), ('letter ref', q['id'], q['w'][:80])
notes = {c: qb.NOTES[c] for c in built}
# ---- "Asked in all past papers" box on every chapter ----
import coverage, html as _h
GAPFACTS = {
 'A1': ['<b>Sec 129(5), Companies Act:</b> if financial statements do not follow an accounting standard, disclose (i) the deviation, (ii) the reasons and (iii) the financial effect. (May 2023)',
        '<b>Inflation accounting</b> corrects distortions caused by price changes; <b>fair value accounting</b> uses current market values; <b>management accounting</b> covers cost accounting and budgeting. (Oct 2023)'],
 'B4': ['<b>Cash flow statement</b> is required for all companies <b>except</b> one-person companies, small companies and dormant companies (Sec 2(40)). (Nov 2025)'],
 'C5': ['The rupee rate is <b>market-determined</b>; RBI does not fix it, it only intervenes to curb volatility. (Oct 2023)'],
 'C7': ['<b>Capital investment decisions</b> are long-term, involve large outlays and are <b>not easily reversible</b>. Inventory level is a working-capital decision, not a capital investment decision. (Oct 2024)',
        '<b>Infrastructure projects</b>: long implementation, gestation and payback periods and high debt-equity, so <b>higher</b> risk for lenders, not lower. (May 2023, Oct 2024)'],
 'C9': ['<b>Internal source</b> of finance = retained earnings (and depreciation provisions). Factoring, trade credit and debentures are external. (Oct 2024)',
        'Banks give MSE working-capital limits of at least <b>20% of projected annual turnover</b> for borrowers with fund-based limits up to <b>₹5 crore</b>. (May 2023)'],
 'D1': ['<b>Firms and LLPs</b> pay a flat <b>30%</b> (plus surcharge and cess); no slabs, no 87A rebate. (Oct 2024, asked twice)'],
 'D2': ['GST on <b>banking services</b> (fund transfer, processing fees) is <b>18%</b>; interest on loans is exempt. (May 2023)',
        'Interest on late GST payment is <b>18% p.a.</b> from the <b>day after</b> the due date till payment. (May 2023, Nov 2025)'],
 'D3': ['<b>Linear programming</b>: a mathematical/graphical technique for allocating scarce resources to maximise profit or minimise cost. (Oct 2023)'],
}
_cov = coverage.compute(bank, notes)
for c in built:
    rows = [r for r in _cov if r[0] == c and r[2] > 0]
    if not rows and c not in GAPFACTS: continue
    trs = ''.join(f"<tr><td>{_h.escape(n)}</td><td>{', '.join(s.replace(' 20', ' ') for s in ss)}</td><td>{k}</td></tr>" for _, n, k, ss, _i, _o in sorted(rows, key=lambda r: -len(r[3])))
    box = ('<h3>Asked in past papers (May 2023 – May 2026)</h3>'
           '<p class="small">Every concept below appeared in at least one recalled paper. All of these past questions are in the app under <b>Past papers</b> for this chapter.</p>'
           + (f'<table class="small"><tr><th>Concept</th><th>Papers</th><th>Qs</th></tr>{trs}</table>' if trs else '')
           + (('<p class="small"><b>Also asked — facts to know:</b></p><ul class="small">' + ''.join(f'<li>{f}</li>' for f in GAPFACTS[c]) + '</ul>') if c in GAPFACTS else ''))
    h = notes[c]; i = h.find('<h3>')
    notes[c] = (h[:i] + box + h[i:]) if i >= 0 else (box + h)
json.dump(bank, open(os.path.join(out_dir, 'bank_afm.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(notes, open(os.path.join(out_dir, 'notes_afm.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
cnt = Counter(q['ch'] for q in bank)
print('chapters:', built)
print('questions:', len(bank), ' PYQ:', sum(1 for q in bank if q['src'].startswith('PYQ')), ' practice:', sum(1 for q in bank if q['id'].startswith('AF-X')), ' trap:', sum(1 for q in bank if q['id'].startswith('AF-G')), ' case:', sum(1 for q in bank if q['id'].startswith('AF-H')))
print(' '.join(f'{c}:{cnt[c]}' for c in built))
print('levels', Counter(q['lv'] for q in bank)); print('exam by ch', ' '.join(f"{c}:{sum(1 for q in bank if q['ch']==c and q['lv']=='exam')}" for c in built))
print('answer spread', Counter(q['a'] for q in bank))
