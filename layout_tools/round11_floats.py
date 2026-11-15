"""Round 11: where every float and every page break sits, before and after. Read-only.
Usage: python round11_floats.py <before.pdf> <after.pdf> [first_page last_page]"""
import re, sys, fitz

a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
p0, p1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, a.page_count)


def caps(doc):
    out = {}
    for i, pg in enumerate(doc):
        for blk in pg.get_text('blocks'):
            m = re.match(r'\s*(Table\s+\d+|Fig\.\s+\d+|Algorithm\s+\d+)[\.\s]', blk[4])
            if m and 135 < blk[1] < 720:
                out.setdefault(re.sub(r'\s+', ' ', m.group(1)), (i + 1, round(blk[1])))
    return out


ca, cb = caps(a), caps(b)
print('floats (caption page, y of caption) before -> after; only those that changed:')
n = 0
for k in sorted(ca, key=lambda s: (s.split()[0], int(s.split()[1]))):
    if ca[k] != cb.get(k):
        n += 1
        print('  %-12s p%d y=%d  ->  %s' % (k, ca[k][0], ca[k][1], 'p%d y=%d' % cb[k] if k in cb else 'NOT FOUND'))
print('  changed: %d of %d' % (n, len(ca)))


def body(pg):
    ws = [w for w in pg.get_text('words') if 140 < w[1] < 712]
    ws.sort(key=lambda w: (w[5], w[6], w[7]))
    return ws


print('\npage | body bottom before -> after (pt) | first words | last words')
for i in range(p0 - 1, p1):
    wa, wb = body(a[i]), body(b[i])
    fa, fb = ' '.join(w[4] for w in wa[:5]), ' '.join(w[4] for w in wb[:5])
    la, lb = ' '.join(w[4] for w in wa[-5:]), ' '.join(w[4] for w in wb[-5:])
    ba, bb = max(w[3] for w in wa), max(w[3] for w in wb)
    print('%2d | %5.0f -> %5.0f | %s%s | %s%s' % (i + 1, ba, bb, fa[:38], '' if fa == fb else '  =>  ' + fb[:38], la[:38], '' if la == lb else '  =>  ' + lb[:38]))
