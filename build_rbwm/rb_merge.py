"""Build RBWM bank.json / notes.json: exam-level originals + recalled PYQs + paper references + 'asked in past papers' boxes."""
import json, re, os, sys, importlib, html as _h
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/JAIIB'
base = json.load(open(os.path.join(HERE, 'base_bank.json')))
notes = json.load(open(os.path.join(HERE, 'base_notes.json')))
is_basic = lambda q: len(q['s']) < 170 and '\n' not in q['s']
bank = [dict(q) for q in base if not is_basic(q)]
import rb_pyq
bank += rb_pyq.QS
for m in ['rb_case_A', 'rb_case_B', 'rb_case_C', 'rb_case_D', 'rb_case_E']:
    if os.path.exists(os.path.join(HERE, m + '.py')): importlib.import_module(m)
import rb_qb
bank += rb_qb.QS
for q in bank: q['lv'] = 'exam'
ids = [q['id'] for q in bank]; assert len(ids) == len(set(ids)), [i for i, c in Counter(ids).items() if c > 1]
for q in bank:
    assert len(q['o']) == 4 and 0 <= q['a'] < 4 and len(set(q['o'])) == 4, q['id']
    assert q['ch'] in notes, (q['id'], q['ch'])
# references for originals
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
ORDER = ['May 2026', 'Nov 2025', 'May 2025', 'Oct 2024', 'Jun 2024']
pyqs = [q for q in bank if q['src'].startswith('PYQ')]
meta = {q['id']: (re.search(r'PYQ · (\w+ \d{4})', q['src']).group(1), re.search(r'Q(\d+)$', q['id']).group(1)) for q in pyqs}
txt = lambda q: q['s'] + ' ' + ' '.join(q['o'])
vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words='english').fit([txt(q) for q in bank])
P = vec.transform([txt(q) for q in pyqs])
for q in bank:
    if q['src'].startswith('PYQ'): continue
    sims = cosine_similarity(vec.transform([txt(q)]), P)[0]
    cand = sorted([(sims[i], p) for i, p in enumerate(pyqs) if p['ch'] == q['ch']], key=lambda x: -x[0])
    kind = 'Exam-style case' if q['id'].startswith('RB-H') else ('New angle' if q['id'].startswith('RB-G') else 'Exam-level practice')
    if cand and cand[0][0] >= 0.12:
        refs = [f"{meta[p['id']][0]} Q{meta[p['id']][1]}" for sc, p in cand[:2] if sc >= 0.12]
        q['src'] = f"{kind} (original) · same concept as PYQ {' & '.join(refs)}"
    else:
        ss = sorted({meta[p['id']][0] for p in pyqs if p['ch'] == q['ch']}, key=ORDER.index)
        q['src'] = f"{kind} (original) · chapter asked in {', '.join(ss)}" if ss else f"{kind} (original)"
# notes: asked-in-past-papers box
def short(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.split(r'(?<=[?.])\s', s)[0]
    return s if len(s) <= 110 else s[:107].rsplit(' ', 1)[0] + '…'
by = defaultdict(list)
for q in pyqs: by[q['ch']].append(q)
for c in notes:
    qs = sorted(by.get(c, []), key=lambda q: ORDER.index(meta[q['id']][0]))
    if not qs: continue
    trs = ''.join(f"<tr><td>{meta[q['id']][0].replace(' 20', ' ')}</td><td>{_h.escape(short(q['s']))}</td><td>{_h.escape(q['o'][q['a']][:70])}</td></tr>" for q in qs)
    box = (f'<h3>Asked in past papers ({len(qs)} questions, Jun 2024 – May 2026)</h3>'
           '<p class="small">Each row is a real recalled question and its answer. Practise them under <b>Past papers</b> for this chapter.</p>'
           f'<table class="small"><tr><th>Paper</th><th>Question</th><th>Answer</th></tr>{trs}</table>')
    h = notes[c]; i = h.find('<h3>')
    notes[c] = (h[:i] + box + h[i:]) if i >= 0 else (box + h)
json.dump(bank, open(os.path.join(OUT, 'bank.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(notes, open(os.path.join(OUT, 'notes.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
cnt = Counter(q['ch'] for q in bank); pc = Counter(q['ch'] for q in pyqs)
print('total', len(bank), 'PYQ', len(pyqs), 'orig', len(bank) - len(pyqs))
print(' '.join(f"{c}:{pc[c]}/{cnt[c]}" for c in sorted(cnt, key=lambda x: (x[0], int(x[1:])))))
