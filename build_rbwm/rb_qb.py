import random, re
QS = []
_cnt = {}
FIXED = re.compile(r'^(all|none|both|neither)\b', re.I)
def S(ch, stem, correct, wrongs, expl):
    assert len(wrongs) == 3 and correct not in wrongs
    _cnt[ch] = _cnt.get(ch, 0) + 1
    qid = f"RB-H-{ch}-{_cnt[ch]:02d}"
    opts = [correct] + list(wrongs)
    rnd = random.Random(qid)
    tail = [o for o in opts if FIXED.match(o)]
    head = [o for o in opts if o not in tail]
    combo = all(re.fullmatch(r'[IVX0-9,and& only]+', o) for o in opts)
    rnd.shuffle(head)
    o = head + tail
    assert not re.search(r'\boption [A-D]\b', expl)
    QS.append({'id': qid, 'ch': ch, 's': stem.strip(), 'o': o, 'a': o.index(correct), 'w': expl, 'src': 'Exam-style case (original)'})
