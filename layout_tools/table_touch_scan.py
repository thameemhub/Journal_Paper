"""Round 9: find table cells that touch or overlap their neighbour in a PDF. Read-only.
Usage: python table_touch_scan.py <pdf> <out_dir>
Method: on every page that carries a 'Table N.' caption, characters are grouped into runs separated by a gap of
more than 0.25 em. Within one text line, two neighbouring number-like runs whose gap is under 2.0 pt (a normal
word space at this size is about 2.7 pt, a column gap about 6 pt or more) are reported, with the gap in points
(negative = overlap). Crops of each table are written to <out_dir>."""
import os, re, sys, fitz

d = fitz.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
NUM = re.compile(r'^[\d.,±%+\-−–]+(M|ms|min|px)?$')
for i, pg in enumerate(d):
    caps = [(b[1], b[4].strip().split('\n')[0]) for b in pg.get_text('blocks') if re.match(r'\s*Table\s+\d+\.', b[4])]
    if not caps:
        continue
    lines = {}
    for blk in pg.get_text('rawdict')['blocks']:
        for ln in blk.get('lines', []):
            for sp in ln['spans']:
                for ch in sp['chars']:
                    if ch['c'].strip():
                        key = round(ch['origin'][1] / 1.5)
                        lines.setdefault(key, []).append((ch['bbox'][0], ch['bbox'][2], ch['c'], sp['size'], ch['origin'][1]))
    hits = []
    for key in sorted(lines):
        chars = sorted(lines[key])
        runs = []
        for x0, x1, c, size, y in chars:
            if runs and x0 - runs[-1][1] <= 0.9 and not (c in '0' and False):
                # a new cell value normally starts after a visible gap; split also when a number pattern restarts
                runs[-1][1] = max(runs[-1][1], x1); runs[-1][2] += c
            else:
                runs.append([x0, x1, c, size, y])
        # split glued numeric runs: 0.924±0.0240.971±0.015 -> cells
        for r in runs:
            parts = re.findall(r'\d+\.\d{3}(?:±\d+\.\d{3})?|\d+\.\d{2}M', r[2])
            if len(parts) >= 2 and ''.join(parts) == r[2].replace(' ', ''):
                hits.append((r[4], r[0], 'glued in one run (gap under 0.9 pt)', ' | '.join(parts)))
        for a, b in zip(runs, runs[1:]):
            gap = b[0] - a[1]
            if gap < 2.0 and NUM.match(a[2]) and NUM.match(b[2]) and len(a[2]) > 3 and len(b[2]) > 3:
                hits.append((a[4], a[0], 'gap %.2f pt' % gap, a[2] + ' | ' + b[2]))
    for y, cap in caps:
        print('page %d: %s' % (i + 1, cap[:70]))
    for y, x, kind, s in sorted(hits):
        print('    y=%.0f x=%.0f  %-36s %s' % (y, x, kind, s))
    if not hits:
        print('    no touching numeric cells found')
    for y, cap in caps:
        n = re.match(r'Table\s+(\d+)', cap).group(1)
        nxt = min([c[0] for c in caps if c[0] > y] + [pg.rect.height - 130])
        pg.get_pixmap(dpi=200, clip=fitz.Rect(115, y - 4, 488, min(nxt, y + 330))).save(os.path.join(out, 'table%s_p%02d.png' % (n, i + 1)))
