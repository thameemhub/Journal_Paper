"""Round 9: horizontal gaps between neighbouring cell values in the rows of given tables. Read-only.
Usage: python table_cell_gaps.py <pdf> <page>:<ytop>:<ybottom> [...]
Characters are grouped per row (baseline within 2.5 pt, so that the small +-std part stays with its value) and
split into cell values with the pattern  d.ddd[+-d.ddd]  /  dd.dd M. For each pair of neighbouring values the gap
between the right edge of one and the left edge of the next is printed (negative = overlap)."""
import re, sys, fitz

d = fitz.open(sys.argv[1])
VAL = re.compile(r'\d+\.\d{3}±\d+\.\d{3}|\d+\.\d{3}|\d+\.\d{2}\s?M')
for spec in sys.argv[2:]:
    p, y0, y1 = [float(v) for v in spec.split(':')]
    pg = d[int(p) - 1]
    chars = []
    for blk in pg.get_text('rawdict', clip=fitz.Rect(110, y0, 495, y1))['blocks']:
        for ln in blk.get('lines', []):
            for sp in ln['spans']:
                for ch in sp['chars']:
                    if ch['c'].strip():
                        chars.append((ch['origin'][1], ch['bbox'][0], ch['bbox'][2], ch['c']))
    chars.sort()
    rows = []
    for c in chars:
        if rows and abs(c[0] - rows[-1][0]) <= 2.5:
            rows[-1][1].append(c)
        else:
            rows.append([c[0], [c]])
    print('page %d, y %.0f-%.0f' % (p, y0, y1))
    for y, cs in rows:
        cs.sort(key=lambda c: c[1])
        s = ''.join(c[3] for c in cs)
        vals = [(m.group(0), cs[m.start()][1], max(c[2] for c in cs[m.start():m.end()])) for m in VAL.finditer(s)]
        if len(vals) < 2:
            continue
        label = re.split(r'\d+\.\d', s)[0][:28]
        gaps = ['%s <%.1f> ' % (a[0], b[1] - a[2]) for a, b in zip(vals, vals[1:])]
        print('  y=%.0f %-28s %s%s' % (y, label, ''.join(gaps), vals[-1][0]))
