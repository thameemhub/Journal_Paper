"""Round 13, Step 1: inventory of the architecture and pipeline figures (Figs. 1-11 and 17). Read-only.
Usage: python figure_inventory.py <aux_file> <out_dir>
For each figure: number, label, caption, source files, placed width, PDF size, the smallest text at final print size,
text lines (the content checklist), line widths and dash patterns used, arrow-style names used in the TikZ source,
and automatic defect checks:
  - two text objects that overlap
  - a text object that crosses the edge of a drawn box (partly inside, partly outside)
  - text or drawing outside the page box (clipped)
Writes <out_dir>/inventory.json and 200 dpi PNG renders to <out_dir>/png/."""
import collections, glob, io, json, os, re, sys
import fitz

M = r'C:\Journal_Paper\manuscript'
AUX, OUT = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(OUT, 'png'), exist_ok=True)
TEXTWIDTH = 5 * 72.27 * 72 / 72.27  # 5 in in PDF points (bp): 360 bp

aux = open(AUX, encoding='utf-8', errors='replace').read()
num = {k: (n, p) for k, n, p in re.findall(r'\\newlabel\{(fig:[^}]+)\}\{\{([^}]*)\}\{(\d+)\}', aux)}

figs = []
for sec in sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex'))):
    s = open(sec, encoding='utf-8').read().replace('\r\n', '\n')
    for m in re.finditer(r'\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}', s, re.S):
        blk = m.group(1)
        labels = re.findall(r'\\label\{(fig:[^}]+)\}', blk)
        main = labels[-1]
        caps = re.findall(r'\\caption\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', blk)
        subs = []
        for sm in re.finditer(r'\\begin\{subfigure\}\[[^\]]*\]\{([\d.]+)\\textwidth\}(.*?)\\end\{subfigure\}', blk, re.S):
            g = re.search(r'\\includegraphics\[width=([^\]]*)\]\{([^}]+)\}', sm.group(2)).group(2)
            c = re.search(r'\\caption\{([^}]*)\}', sm.group(2))
            lb = re.search(r'\\label\{([^}]*)\}', sm.group(2))
            subs.append((float(sm.group(1)), g, c.group(1) if c else '', lb.group(1) if lb else ''))
        if not subs:
            w, g = re.search(r'\\includegraphics\[width=([^\]]*)\]\{([^}]+)\}', blk).groups()
            frac = 1.0 if w == r'\textwidth' else float(re.match(r'([\d.]+)', w).group(1))
            subs.append((frac, g, '', ''))
        figs.append(dict(label=main, number=num.get(main, ('?', '?'))[0], page=num.get(main, ('?', '?'))[1], caption=caps[-1],
                         section=os.path.basename(sec), line=s[:m.start()].count('\n') + 1, parts=subs))

WANT = [str(i) for i in range(1, 12)] + ['17']
figs = [f for f in figs if f['number'] in WANT and not f['parts'][0][1].endswith('.png')]
figs.sort(key=lambda f: int(f['number']))


def tikz_info(src):
    if not os.path.isfile(src):
        return {}
    t = open(src, encoding='utf-8').read()
    t = re.sub(r'(?<!\\)%.*', '', t)
    styles = collections.Counter(re.findall(r'\\(?:draw|path)\[([A-Za-z_]+)', t))
    arrow_specs = collections.Counter(re.findall(r'-\{?(Latex|Stealth|Triangle|>|Straight Barb)[^,\]]*', t))
    nodes = len(re.findall(r'\\node\b', t))
    draws = len(re.findall(r'\\draw\b', t))
    scale = re.search(r'scale=([\d.]+)', t)
    resize = 'resizebox' in t
    fonts = sorted(set(re.findall(r'\\fontsize\{([\d.]+)\}', t)))
    return dict(nodes=nodes, draws=draws, draw_styles=dict(styles), arrow_tips=dict(arrow_specs),
                tikz_scale=scale.group(1) if scale else '1', resizebox=resize, fontsize_settings=fonts)


def pdf_info(path, placed_w):
    d = fitz.open(path)
    pg = d[0]
    k = placed_w / pg.rect.width
    spans, lines = [], []
    for b in pg.get_text('dict')['blocks']:
        for ln in b.get('lines', []):
            txt = ' '.join(s['text'] for s in ln['spans']).strip()
            if txt:
                lines.append(' '.join(txt.split()))
            for s in ln['spans']:
                if s['text'].strip():
                    spans.append(dict(t=s['text'].strip(), size=s['size'], font=s['font'], bbox=s['bbox']))
    sizes = sorted(set(round(s['size'] * k, 2) for s in spans))
    # regular text = not a sub/superscript: spans of the smallest size that are 1-3 characters are treated as scripts
    regular = [s for s in spans if not (len(s['t']) <= 3 and s['size'] < max(x['size'] for x in spans) * 0.8)]
    min_regular = round(min(s['size'] for s in regular) * k, 2) if regular else None
    smallest = sorted(spans, key=lambda s: s['size'])[:3]
    dr = pg.get_drawings()
    widths = collections.Counter(round((x.get('width') or 0) * k, 2) for x in dr if x.get('color') is not None)
    dashes = collections.Counter(x.get('dashes') for x in dr if x.get('dashes') and x.get('dashes') not in ('[] 0', '[] 0.0'))
    colors = collections.Counter(tuple(round(c, 2) for c in x['fill']) for x in dr if x.get('fill') and x['type'] in ('f', 'fs'))
    # defects
    tr = [(s['t'], fitz.Rect(s['bbox'])) for s in spans]
    overl = []
    for i in range(len(tr)):
        for j in range(i + 1, len(tr)):
            a, b = tr[i][1], tr[j][1]
            inter = a & b
            if not inter.is_empty and inter.width > 0.6 and inter.height > 0.6 * min(a.height, b.height):
                overl.append((tr[i][0][:25], tr[j][0][:25], round(inter.width * k, 1)))
    boxes = [fitz.Rect(x['rect']) for x in dr if x['type'] in ('s', 'fs') and x['rect'].width > 15 and x['rect'].height > 8]
    cross = []
    for t, r in tr:
        for bx in boxes:
            inter = r & bx
            if not inter.is_empty and inter.get_area() > 0.15 * r.get_area() and not (bx + (-0.3, -0.3, 0.3, 0.3)).contains(r) \
                    and inter.get_area() < 0.92 * r.get_area():
                cross.append((t[:30], round(max(bx.x0 - r.x0, r.x1 - bx.x1, bx.y0 - r.y0, r.y1 - bx.y1, 0) * k, 1)))
                break
    page = pg.rect
    outside_text = [t[:25] for t, r in tr if not (page + (0.5, 0.5, -0.5, -0.5)).intersects(r) or not page.contains(r)]
    outside_draw = sum(1 for x in dr if not page.contains(fitz.Rect(x['rect']) + (0.2, 0.2, -0.2, -0.2)))
    # tight gaps: horizontal or vertical clearance between neighbouring boxes under 2 pt at final size
    tight = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a.contains(b) or b.contains(a):
                continue
            if (a & b).is_empty:
                gx = max(b.x0 - a.x1, a.x0 - b.x1)
                gy = max(b.y0 - a.y1, a.y0 - b.y1)
                g = max(gx, gy)
                if 0 <= g * k < 2.0 and (gx < 0 or gy < 0):
                    tight.append(round(g * k, 2))
    return dict(pdf_w_pt=round(page.width, 1), pdf_h_pt=round(page.height, 1), placed_w_pt=round(placed_w, 1), placed_h_pt=round(page.height * k, 1),
                placed_w_mm=round(placed_w / 72 * 25.4, 1), placed_h_mm=round(page.height * k / 72 * 25.4, 1), scale_on_page=round(k, 3),
                text_sizes_final_pt=sizes, min_regular_text_pt=min_regular, smallest_spans=[(s['t'][:20], round(s['size'] * k, 2)) for s in smallest],
                fonts=sorted(set(re.sub(r'^[A-Z]{6}\+', '', s['font']) for s in spans)), text_lines=lines,
                stroke_widths_final_pt=dict(sorted(widths.items())), dash_patterns=dict(dashes), fill_colors=len(colors),
                defects_auto=dict(text_overlaps=overl[:12], text_crossing_box_edge=cross[:12], text_off_page=outside_text,
                                  drawings_off_page=outside_draw, boxes_closer_than_2pt=len(tight)))


for f in figs:
    for frac, g, subcap, sublab in f['parts']:
        pdf = os.path.join(M, g)
        src = os.path.join(M, 'figures', 'src', os.path.basename(g).replace('.pdf', '.tex'))
        placed = TEXTWIDTH * frac
        info = pdf_info(pdf, placed)
        info.update(file=g, source=os.path.relpath(src, M).replace('\\', '/'), subcaption=subcap, sublabel=sublab, tikz=tikz_info(src))
        f.setdefault('files', []).append(info)
        d = fitz.open(pdf)
        tag = 'fig%02d%s' % (int(f['number']), ('_' + sublab.split(':')[1]) if sublab else '')
        d[0].get_pixmap(dpi=200).save(os.path.join(OUT, 'png', tag + '_current_200dpi.png'))
        info['png'] = 'png/' + tag + '_current_200dpi.png'
json.dump(figs, io.open(os.path.join(OUT, 'inventory.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for f in figs:
    for p in f['files']:
        da = p['defects_auto']
        print('Fig %-3s %-40s %5.1fx%5.1f mm | min text %s pt | sizes %s | widths %s | dashes %d | overlaps %d | edge %d | offpage t%d d%d | tight %d | %s' % (
            f['number'], p['file'].split('/')[-1], p['placed_w_mm'], p['placed_h_mm'], p['min_regular_text_pt'], p['text_sizes_final_pt'],
            list(p['stroke_widths_final_pt'].keys()), len(p['dash_patterns']), len(da['text_overlaps']), len(da['text_crossing_box_edge']),
            len(da['text_off_page']), da['drawings_off_page'], da['boxes_closer_than_2pt'], p['fonts']))
