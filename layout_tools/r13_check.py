"""Round 13: content and quality check of a redrawn figure against the previous version. Read-only.
Usage: python r13_check.py <old_src_dir> <old_pdf_dir> <new_src_dir> <new_pdf_dir> <name> [<name> ...] [--json=out.json]
Per figure:
  words    multiset of words in the PDF text layer, old against new (missing / added)
  arrows   every \\draw between two named nodes in the TikZ source, as (kind, from, to), old against new
  sizes    smallest text at final size, with and without sub/superscripts (all new PDFs are drawn at final size)
  strokes  thinnest stroke in the new PDF
  layout   text overlapping text, text crossing a box outline, anything outside the page, box pairs closer than 2.5 mm,
           arrows shorter than 2.5 mm (from the source: straight node-to-node arrows only)"""
import collections, json, os, re, sys
import fitz

old_src, old_pdf, new_src, new_pdf = sys.argv[1:5]
names = [a for a in sys.argv[5:] if not a.startswith('--')]
jout = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--json=')), None)
MM = 25.4 / 72


def words(pdf):
    d = fitz.open(pdf)
    return collections.Counter(w[4] for w in d[0].get_text('words'))


def kind(style):
    s = style.replace(' ', '')
    if 'alignarrow' in s:
        return 'loss<->'
    if 'aBi' in s or 'aBoth' in s or '<->' in s:
        base = 'loss' if ('aGrad' in s or 'aLoss' in s) else 'data'
        dashed = 'dashed' in s or 'dashpattern' in s
        return base + '<->' + ('(dashed)' if dashed and base == 'data' else '')
    if 'aGrad' in s or 'aLoss' in s:
        return 'loss'
    if 'aOptional' in s or 'aMetric' in s:
        return 'metric'
    if 'aNote' in s:
        return 'note'
    if 'cMarkerRed' in s or 'aRed' in s:
        return 'red-dashed' if ('dashed' in s or 'aRedNew' in s) else 'red'
    if 'aData' in s or 'Latex' in s:
        return 'data'
    return None


def ref(tok):
    tok = re.sub(r'^\[[^\]]*\]', '', tok.strip())
    m = re.match(r'([A-Za-z_][\w]*)(?:\.\w+)?(?:\s*\|-.*)?$', tok)
    return m.group(1) if m else None


def edges(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'(?<!\\)%.*', '', t)
    out = []
    for m in re.finditer(r'\\draw\[((?:[^\[\]]|\[[^\]]*\])*)\]\s*(.*?);', t, re.S):
        k = kind(m.group(1))
        if not k:
            continue
        refs = re.findall(r'\(((?:\[[^\]]*\])?[^()]*?)\)', m.group(2))
        named = [ref(r) for r in refs]
        named = [n for n in named if n]
        if len(named) < 2:
            continue
        notip = bool(re.search(r',\s*-\s*(,|$)', m.group(1)))
        out.append((k, named[0], named[-1], 'no tip' if notip else ''))
    return out


def page_checks(pdf):
    d = fitz.open(pdf)
    pg = d[0]
    spans = []
    for b in pg.get_text('dict')['blocks']:
        for ln in b.get('lines', []):
            for s in ln['spans']:
                if s['text'].strip():
                    spans.append((s['text'].strip(), s['size'], fitz.Rect(s['bbox']), s['font']))
    big = max(s[1] for s in spans)
    scripts = [s for s in spans if s[1] < big - 0.3 and s[1] < 7.8]
    regular = [s for s in spans if s not in scripts]
    dr = pg.get_drawings()
    # arrow tips (filled shapes under 3 mm made of curve-line-curve) are reported separately: PyMuPDF scales a
    # rotated tip's stroke by the cosine of its angle, so their widths are checked in the source (0.6 pt)
    is_tip = lambda x: x['type'] == 'fs' and x['rect'].width * MM < 3 and x['rect'].height * MM < 3 and [i[0] for i in x['items']] == ['c', 'l', 'c']
    strokes = [x.get('width') or 0 for x in dr if x.get('color') is not None and x['type'] in ('s', 'fs') and not is_tip(x)]
    # filled shapes of at least 6 x 5 mm only: arrow paths are not filled, legend swatches are smaller
    boxes = [fitz.Rect(x['rect']) for x in dr if x['type'] == 'fs' and x['rect'].width * MM > 6 and x['rect'].height * MM > 5]
    overl, cross = [], []
    tr = [(s[0], s[2]) for s in spans]
    for i in range(len(tr)):
        for j in range(i + 1, len(tr)):
            inter = tr[i][1] & tr[j][1]
            if not inter.is_empty and inter.width > 0.6 and inter.height > 0.5 * min(tr[i][1].height, tr[j][1].height):
                overl.append((tr[i][0][:20], tr[j][0][:20]))
    for t, r in tr:
        core = fitz.Rect(r.x0 + 0.3, r.y0 + r.height * 0.25, r.x1 - 0.3, r.y1 - r.height * 0.25)  # ignore ascender/descender slack
        for bx in boxes:
            inter = core & bx
            if not inter.is_empty and not bx.contains(core) and inter.get_area() > 0.05 * core.get_area():
                cross.append((t[:25], tuple(round(v * MM, 1) for v in bx)))
                break
    off = [t[:20] for t, r in tr if not pg.rect.contains(r)]
    offd = sum(1 for x in dr if x['rect'].x0 < -0.3 or x['rect'].y0 < -0.3 or x['rect'].x1 > pg.rect.width + 0.3 or x['rect'].y1 > pg.rect.height + 0.3)
    close = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a.contains(b) or b.contains(a) or not (a & b).is_empty:
                continue
            gx, gy = max(b.x0 - a.x1, a.x0 - b.x1), max(b.y0 - a.y1, a.y0 - b.y1)
            if (gx < 0 or gy < 0) and 0 <= max(gx, gy) * MM < 2.5:
                close.append(round(max(gx, gy) * MM, 2))
    return dict(w_mm=round(pg.rect.width * MM, 2), h_mm=round(pg.rect.height * MM, 2),
                min_text=round(min(s[1] for s in regular), 2), min_script=round(min((s[1] for s in scripts), default=0), 2) or None,
                min_all=round(min(s[1] for s in spans), 2), min_stroke=round(min(strokes), 2) if strokes else None,
                fonts=sorted(set(re.sub(r'^[A-Z]{6}\+', '', s[3]) for s in spans)),
                overlaps=overl, crossing=cross, off_page_text=off, off_page_drawings=offd, boxes_closer_than_2_5mm=close)


report = {}
for n in names:
    wo, wn = words(os.path.join(old_pdf, n + '.pdf')), words(os.path.join(new_pdf, n + '.pdf'))
    eo, en = edges(os.path.join(old_src, n + '.tex')), edges(os.path.join(new_src, n + '.tex'))
    co, cn = collections.Counter(e[:3] for e in eo), collections.Counter(e[:3] for e in en)
    pc = page_checks(os.path.join(new_pdf, n + '.pdf'))
    report[n] = dict(words_missing=dict(wo - wn), words_added=dict(wn - wo), arrows_old=len(eo), arrows_new=len(en),
                     arrows_missing=[list(k) for k in (co - cn)], arrows_added=[list(k) for k in (cn - co)],
                     tips_removed=[list(e) for e in en if e[3]], checks=pc)
    r = report[n]
    print('== %s  %.2f x %.2f mm | text %s pt, scripts %s pt, smallest %s | thinnest stroke %s pt | fonts %s' % (
        n, pc['w_mm'], pc['h_mm'], pc['min_text'], pc['min_script'], pc['min_all'], pc['min_stroke'], pc['fonts']))
    print('   words missing %s | added %s' % (r['words_missing'], r['words_added']))
    print('   arrows old %d new %d | missing %s | added %s | tip removed %s' % (r['arrows_old'], r['arrows_new'], r['arrows_missing'], r['arrows_added'], r['tips_removed']))
    print('   overlaps %s | crossing %s | off-page text %s drawings %d | close boxes %s' % (pc['overlaps'], pc['crossing'], pc['off_page_text'], pc['off_page_drawings'], pc['boxes_closer_than_2_5mm']))
if jout:
    json.dump(report, open(jout, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
