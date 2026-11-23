"""Fill glyphs missing from the Jun 2024 PDF text layer using OCR of the same pages."""
import json, difflib, re
def merge(orig, ocr):
    sm = difflib.SequenceMatcher(None, orig, ocr, autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        o, c = orig[i1:i2], ocr[j1:j2]
        if op == 'equal': out.append(o)
        elif op == 'insert':
            out.append(c if not re.fullmatch(r'[%=3]', c) or True else '')
        elif op == 'delete': out.append(o)
        else:  # replace
            out.append(c if o.strip() == '' or (len(o) < len(c) and '₹' not in o and not re.search(r'[%]', c)) else o)
    return ''.join(out)
def fix_record(r, o):
    r = dict(r)
    r['s'] = merge(r['s'], o['s'])
    if len(o['o']) == 4: r['o'] = [merge(a, b) for a, b in zip(r['o'], o['o'])]
    r['w'] = r['w'] if not o['w'] else (o['w'] if len(o['w']) > len(r['w']) else r['w'])
    return r
if __name__ == '__main__':
    raw = json.load(open('edutap_raw.json')); ocr = {r['n']: r for r in json.load(open('/tmp/jun24_ocr.json'))}
    # also take OCR records whose original wasn't parsed (none expected)
    out = []
    for r in raw:
        if r['sess'] == 'Jun 2024' and r['n'] in ocr: r = fix_record(r, ocr[r['n']])
        out.append(r)
    json.dump(out, open('edutap_fixed.json', 'w'), ensure_ascii=False, indent=0)
    for r in out:
        if r['sess'] == 'Jun 2024': print(r['n'], '|', r['s'].replace('\n', ' / ')[:150], '||', ' ## '.join(x.replace('\n', ' ')[:38] for x in r['o']))
