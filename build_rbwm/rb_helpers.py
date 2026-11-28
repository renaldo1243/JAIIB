import re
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

