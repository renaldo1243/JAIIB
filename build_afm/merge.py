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
for tf in ['trap_A','trap_B','trap_C','trap_D','case_A','case_B','case_C','case_D']:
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
json.dump(bank, open(os.path.join(out_dir, 'bank_afm.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(notes, open(os.path.join(out_dir, 'notes_afm.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
cnt = Counter(q['ch'] for q in bank)
print('chapters:', built)
print('questions:', len(bank), ' PYQ:', sum(1 for q in bank if q['src'].startswith('PYQ')), ' practice:', sum(1 for q in bank if q['id'].startswith('AF-X')), ' trap:', sum(1 for q in bank if q['id'].startswith('AF-G')), ' case:', sum(1 for q in bank if q['id'].startswith('AF-H')))
print(' '.join(f'{c}:{cnt[c]}' for c in built))
print('levels', Counter(q['lv'] for q in bank)); print('exam by ch', ' '.join(f"{c}:{sum(1 for q in bank if q['ch']==c and q['lv']=='exam')}" for c in built))
print('answer spread', Counter(q['a'] for q in bank))
