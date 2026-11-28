"""Parse Edutap AFM solved papers (May 23 - May 26) into raw PYQ records -> edutap_raw.json"""
import re, json, sys
import os
SRC = os.environ.get('SRC', '/home/claude/afm/src/JAIIB_AFM_Solved_Pre.txt')
L = open(SRC, encoding='utf-8').read().split('\n')
SESS0 = [('May 2023', 1, 824, 1), ('Oct 2023', 825, 2632, 1), ('Jun 2024', 2633, 4600, 1), ('Oct 2024', 4601, 5851, 1),
        ('May 2025', 5852, 7920, 2), ('Nov 2025', 7921, 10584, 2), ('May 2026', 10585, len(L), 2)]
SESS = [x for x in SESS0 if x[0] != 'May 2026'] if not os.environ.get('SRC') else [(os.environ['SESSNAME'], 1, len(L), 1)]
junk = re.compile(r'edutap|P a g e|\|\s*Page|^\s*\d+\s*$')
QRE = re.compile(r'^\s*Q\s?(\d+)(?:\s*\.|\s+(?=[A-Z]))\s*(.*)$')
ANS1 = re.compile(r'^\s*(?:Answer|Solution|Ans)\.?\s*[:\-]?\s*\(?([A-Da-d])\)?\s*\.?\s*$')
ANS2 = re.compile(r'^\s*Q\s?(\d+)\s*\.\s*Answer\s*[:\-]?\s*\(?([A-Da-d])\)?')
OPT1 = re.compile(r'^\s*\(?([a-dA-D])[\)\.]\s+(.*)$')
OPT2 = re.compile(r'^\s*([A-D])[\.\)]\s+(.*)$')
SEC2 = re.compile(r'Section\s*[-–]?\s*(2|II)\b', re.I)
SECSTART = re.compile(r'Section\s*[-–]?\s*(1|I)\b(?!I)', re.I)

def clean_expl(lines):
    out = []
    for x in lines:
        x = x.strip()
        if not x or junk.search(x): continue
        if re.search(r'Difficulty Level|^Explanation|Pg\.? ?No|Chapter No|correct answer|correct option|^Hence|^Therefore, (the )?option|option [A-D]\b|\([a-d]\)', x, re.I): continue
        out.append(x.lstrip('•o ').strip())
    t = ' '.join(out)
    t = re.sub(r'\s+', ' ', t)
    if len(t) > 600:
        cut = t[:600].rfind('. ')
        t = t[:cut+1] if cut > 200 else t[:600] + '…'
    return t

def ref_of(lines):
    for x in lines:
        m = re.search(r'Chapter No\.?\s*(\d+)[^\n]*?Module ([A-D])', x)
        if m: return f'IIBF book Module {m.group(2)}, Ch {m.group(1)}'
    return ''

recs = []
for name, a, b, fmt in SESS:
    seg = [x for x in L[a-1:b]]
    st = next(i for i, x in enumerate(seg) if QRE.match(x) and int(QRE.match(x).group(1)) == 1 and not ANS2.match(x))
    en = next((i for i in range(st+1, len(seg)) if SEC2.search(seg[i]) and '....' not in seg[i]), len(seg))
    sec = seg[st:en]
    answers, expls = {}, {}
    ex = next((i for i, x in enumerate(sec) if ANS2.match(x)), None)
    qpart, apart = (sec[:ex], sec[ex:]) if ex is not None else (sec, [])
    cur = None
    for x in apart:
        m = ANS2.match(x)
        if m: cur = int(m.group(1)); answers[cur] = m.group(2).upper(); expls[cur] = []; continue
        if cur: expls[cur].append(x)
    # questions
    blocks, cur = [], None
    for x in qpart:
        if junk.search(x): continue
        m = QRE.match(x)
        if m and not ANS2.match(x):
            cur = {'n': int(m.group(1)), 'lines': [m.group(2)]}; blocks.append(cur); continue
        if cur is not None: cur['lines'].append(x)
    for bl in blocks:
        stem, opts, ans, expl, mode = [], [], None, [], 'stem'
        for x in bl['lines']:
            if mode in ('stem', 'opt'):
                if ANS1.match(x): ans = ANS1.match(x).group(1).upper(); mode = 'expl'; continue
                mo = OPT1.match(x)
                if mo and (len(opts) < 4) and (mo.group(1).upper() == 'ABCD'[len(opts)]):
                    opts.append(mo.group(2).strip()); mode = 'opt'; continue
                if re.match(r'^\s*Module [A-D]\s*$', x) or re.match(r'^\s*(Answer Key|Explanations)', x): break
                if mode == 'opt':
                    if x.strip(): opts[-1] += '\n' + x.strip()
                else:
                    stem.append(x.rstrip())
            else:
                expl.append(x)
        if ans is None and bl['n'] in answers:
            ans = answers[bl['n']]; expl = expls.get(bl['n'], [])
        s = '\n'.join(t.strip() for t in stem if t.strip())
        s = re.sub(r'\n?\(Select the most appropriate answer from the options given below\)', '', s).strip()
        recs.append({'sess': name, 'n': bl['n'], 's': s, 'o': opts, 'ans': ans,
                     'w': clean_expl(expl), 'ref': ref_of(expl)})

ok = [r for r in recs if len(r['o']) == 4 and r['ans'] and r['s']]
from collections import Counter
print('parsed', len(recs), 'usable', len(ok))
print(Counter(r['sess'] for r in ok)); print('all', Counter(r['sess'] for r in recs))
json.dump(ok, open(os.environ.get('OUT','/home/claude/afm/build/edutap_raw.json'), 'w'), ensure_ascii=False, indent=0)
bad = [r for r in recs if not (len(r['o']) == 4 and r['ans'] and r['s'])]
json.dump(bad, open('/tmp/edutap_bad.json', 'w'), ensure_ascii=False, indent=0)
