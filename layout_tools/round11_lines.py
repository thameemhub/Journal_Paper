"""Round 11: print the text lines of a page region before and after, side by side. Read-only.
Usage: python round11_lines.py <before.pdf> <after.pdf> <page>:<start text>:<n lines> [...]"""
import sys, fitz


def lines(doc, page):
    out = []
    for blk in doc[page - 1].get_text('dict')['blocks']:
        for ln in blk.get('lines', []):
            t = ''.join(s['text'] for s in ln['spans']).strip()
            if t and 135 < ln['bbox'][1] < 712:
                out.append((round(ln['bbox'][1], 1), t))
    out.sort()
    # merge fragments on the same baseline
    merged = []
    for y, t in out:
        if merged and abs(merged[-1][0] - y) < 3:
            merged[-1] = (merged[-1][0], merged[-1][1] + ' ' + t)
        else:
            merged.append((y, t))
    return merged


a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
for spec in sys.argv[3:]:
    page, start, n = spec.split(':')
    page, n = int(page), int(n)
    print('--- page %d, from "%s"' % (page, start))
    for tag, d in (('before', a), ('after', b)):
        L = lines(d, page)
        k = next((i for i, (y, t) in enumerate(L) if start in t), None)
        print('  %s: %d lines on the page' % (tag, len(L)))
        if k is None:
            print('     (start text not found)')
            continue
        for y, t in L[k:k + n]:
            print('     y=%5.1f  %s' % (y, t[:120]))
