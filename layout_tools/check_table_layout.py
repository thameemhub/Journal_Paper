"""Checks the rendered layout test (report only).
Usage: python check_table_layout.py <round_dir>
Reads <round_dir>/test_table_layout_DRAFT.tex (column specs, in page order) and the pdfLaTeX and Tectonic PDFs.
For every NEW-layout table page: characters stay inside their column (never in the gap between columns),
no +- separated from its numbers, no hyphen at a line end in a text column, decimal points aligned per
numeric column, rule length <= 360 pt (358.65 bp). Renders 150 dpi PNGs and old/new side-by-side sheets.
Writes <round_dir>/CHECKS_DRAFT.md."""
import os, re, sys
import fitz
from PIL import Image

D = sys.argv[1]
TEX = open(os.path.join(D, 'test_table_layout_DRAFT.tex'), encoding='utf-8').read()
BP = 72 / 72.27            # PDF units are big points; TeX widths are in pt
COLSEP = 3.0 * BP
TEXTW = 360.0 * BP          # 360 pt text block = 358.65 bp
# decimal tolerance: TeX box positions are exact (Tectonic: 0.000); pdfTeX rounds glyph positions of
# Latin Modern Bold and drifts up to ~0.21 bp along a bold row (0.07 mm, < half a pixel at 150 dpi)
DEC_TOL = 0.25
PDFS = {'pdfLaTeX': os.path.join(D, 'test_table_layout_DRAFT.pdf'), 'Tectonic': os.path.join(D, 'tectonic', 'test_table_layout_DRAFT.pdf')}
PNG = os.path.join(D, 'png'); os.makedirs(PNG, exist_ok=True)


def parse_spec(spec):
    cols = []
    for m in re.finditer(r'([TN])\{([\d.]+)pt\}(?:\{(\d+)\}\{(\d+)\})?', spec):
        cols.append((m.group(1), float(m.group(2)) * BP))
    return cols


# table pages in order: each \caption{[OLD ...]} / \caption{[NEW ...]} starts one page
tables = []
for m in re.finditer(r'\\caption\{\[(OLD|NEW)([^\]]*)\]([^}]*)\}', TEX):
    kind, tag = m.group(1), m.group(2).strip(' ,').replace('\\_', '_')
    rest = TEX[m.end():]
    sp = re.match(r'(?:\s*\\renewcommand\{\\tlaystdfont\}\{\\scriptsize\})?\s*\\begin\{tlaybody\}\{(.*)\}\n', rest)
    tables.append({'kind': kind, 'tag': tag, 'title': m.group(3).strip(), 'cols': parse_spec(sp.group(1)) if sp else None})


def hrules(page):
    out = []
    for d in page.get_drawings():
        for it in d['items']:
            if it[0] == 're':
                r = it[1]
                if r.height < 1.5 and r.width > 100: out.append(r)
            elif it[0] == 'l':
                p, q = it[1], it[2]
                if abs(p.y - q.y) < 0.2 and abs(p.x - q.x) > 100: out.append(fitz.Rect(min(p.x, q.x), p.y - 0.2, max(p.x, q.x), p.y + 0.2))
        if d.get('rect') is not None and d['rect'].height < 1.5 and d['rect'].width > 100 and not d['items']:
            out.append(d['rect'])
    return out


def chars(page, clip):
    out = []
    raw = page.get_text('rawdict', clip=clip)
    for b in raw['blocks']:
        for li, l in enumerate(b.get('lines', [])):
            for s in l['spans']:
                for c in s['chars']:
                    if c['c'].strip():
                        out.append({'c': c['c'], 'bbox': fitz.Rect(c['bbox']), 'line': (id(l)), 'y': round(c['origin'][1], 1), 'x': c['origin'][0]})
    return out


def crop(page, path):
    blocks = [fitz.Rect(b[:4]) for b in page.get_text('blocks')]
    rs = hrules(page)
    r = fitz.Rect(blocks[0]) if blocks else fitz.Rect(rs[0])
    for x in blocks + rs: r |= x
    r = fitz.Rect(r.x0 - 8, r.y0 - 8, r.x1 + 8, r.y1 + 8)
    page.get_pixmap(dpi=150, clip=r).save(path)


report = ['# Layout test checks (DRAFT 2026-11-16)', '', 'Built by `layout_tools/check_table_layout.py`. Column boundaries come from each table\'s own column spec (widths + 6 pt gaps, flush with the rules). Character tolerance 0.3 bp; decimal-point tolerance 0.25 bp (see DEC_TOL in the script).', '']
for eng, pdf in PDFS.items():
    doc = fitz.open(pdf)
    report += ['## %s (%d pages)' % (eng, len(doc)), '',
               '| Page | Table | Rule length (bp; 360 pt = 358.65 bp) | Chars outside their column | +- split | Hyphen at line end | Decimal columns: max spread (bp) | Result |',
               '|---|---|---|---|---|---|---|---|']
    assert len(doc) == len(tables), (len(doc), len(tables))
    for i, (page, t) in enumerate(zip(doc, tables)):
        tag = ('%s %s' % (t['kind'], t['tag'])).strip()
        if eng == 'pdfLaTeX':
            crop(page, os.path.join(PNG, 'p%02d_%s.png' % (i + 1, re.sub(r'[^A-Za-z0-9]+', '_', tag).strip('_'))))
        rs = sorted(hrules(page), key=lambda r: r.y0)
        if not rs:
            report.append('| %d | %s | no rules found | | | | | ? |' % (i + 1, tag)); continue
        x0 = min(r.x0 for r in rs); length = max(r.x1 for r in rs) - x0
        if t['kind'] == 'OLD' or t['cols'] is None:
            report.append('| %d | %s | %.2f | (old layout, not checked) | | | | |' % (i + 1, tag, length)); continue
        top, bot = rs[0].y1, rs[-1].y0
        cs = chars(page, fitz.Rect(x0 - 20, top, x0 + length + 20, bot))
        # column intervals
        iv, x = [], x0
        for k, (typ, w) in enumerate(t['cols']):
            iv.append((typ, x, x + w)); x += w + 2 * COLSEP
        outside = [c for c in cs if not any(a - 0.3 <= c['bbox'].x0 and c['bbox'].x1 <= b + 0.3 for _, a, b in iv)]
        # +- split: every +- needs a digit on its baseline within 4 pt on both sides
        split = 0
        for c in cs:
            if c['c'] == '\u00b1':
                same = [d for d in cs if abs(d['y'] - c['y']) < 0.6 and d['c'].isdigit()]
                left = any(0 <= c['bbox'].x0 - d['bbox'].x1 < 4 for d in same)
                right = any(0 <= d['bbox'].x0 - c['bbox'].x1 < 4 for d in same)
                split += not (left and right)
        # hyphen at line end inside text columns
        hyph = 0
        for typ, a, b in iv:
            if typ != 'T': continue
            incol = [c for c in cs if a - 0.3 <= c['bbox'].x0 and c['bbox'].x1 <= b + 0.3]
            for y in set(c['y'] for c in incol):
                ln = sorted([c for c in incol if c['y'] == y], key=lambda c: c['x'])
                if ln and ln[-1]['c'] in '-\u2010\u2011':
                    hyph += 1
        # decimal alignment: '.' between digits, per numeric column, clustered (mean / std parts)
        spread = 0.0; ncl = 0
        for typ, a, b in iv:
            if typ != 'N': continue
            incol = sorted([c for c in cs if a - 0.3 <= c['bbox'].x0 and c['bbox'].x1 <= b + 0.3], key=lambda c: c['x'])
            pts = []
            for c in incol:
                if c['c'] == '.':
                    same = [d for d in incol if abs(d['y'] - c['y']) < 0.6 and d['c'].isdigit()]
                    if any(0 <= c['bbox'].x0 - d['bbox'].x1 < 0.6 for d in same) and any(0 <= d['bbox'].x0 - c['bbox'].x1 < 0.6 for d in same):
                        pts.append(c['x'])   # glyph origin = start of its box (ink side bearings differ bold/normal)
            pts.sort()
            cl = [[pts[0]]] if pts else []
            for p in pts[1:]:
                (cl[-1].append(p) if p - cl[-1][-1] < 4 else cl.append([p]))
            for g in cl:
                ncl += 1; spread = max(spread, g[-1] - g[0])
        ok = (not outside and not split and not hyph and spread <= DEC_TOL and length <= TEXTW + 0.05)
        report.append('| %d | %s | %.2f | %d%s | %d | %d | %s | %s |' % (
            i + 1, tag, length, len(outside), (' (%s)' % ''.join(c['c'] for c in outside[:12])) if outside else '', split, hyph,
            ('%.3f over %d groups' % (spread, ncl)) if ncl else 'no decimals', 'PASS' if ok else ('WIDTH > 360 pt' if not outside and not split and not hyph and spread <= DEC_TOL else 'FAIL')))
    report.append('')

# side-by-side old | new sheets (pdfLaTeX)
files = sorted(os.listdir(PNG))
for f in files:
    if '_OLD_' in f or f.split('_', 1)[1].startswith('OLD'):
        name = f.split('OLD_', 1)[1]
        new = [g for g in files if g.endswith('NEW_' + name)]
        if new:
            a, b = Image.open(os.path.join(PNG, f)), Image.open(os.path.join(PNG, new[0]))
            sheet = Image.new('RGB', (a.width + b.width + 30, max(a.height, b.height)), 'white')
            sheet.paste(a, (0, 0)); sheet.paste(b, (a.width + 30, 0))
            sheet.save(os.path.join(PNG, 'compare_%s' % name))
report.append('PNGs (150 dpi, pdfLaTeX): `png/`; `compare_*.png` = old layout (left) | new macros (right).')
open(os.path.join(D, 'CHECKS_DRAFT.md'), 'w', encoding='utf-8').write('\n'.join(report) + '\n')
print('\n'.join(report))
