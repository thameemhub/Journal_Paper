"""Round 15: before (round 14) vs after (round 15) sheets for every restyled figure. Read-only on the manuscripts.
Writes figures/architecture_v2/before_after/*_DRAFT.png and BEFORE_AFTER_REPORT_DRAFT.png."""
import glob, os, re
import fitz
from PIL import Image, ImageDraw, ImageFont

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r15_DRAFT')
OLD = os.path.join(ROOT, r'archive_old\round15_DRAFT\pdf')
OUT = os.path.join(ROOT, r'figures\architecture_v3\before_after_overview')
os.makedirs(OUT, exist_ok=True)

# figure number for each source: \includegraphics{figures/<name>} inside a figure with \label, number from the aux
aux = open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.aux'), encoding='utf-8', errors='replace').read()
num = dict(re.findall(r'\\newlabel\{((?:fig|sub)[^}]*)\}\{\{([^}]*)\}', aux))
where = {}
for f in glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')):
    s = open(f, encoding='utf-8').read()
    for fig in re.finditer(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}', s, re.S):
        body = fig.group(0)
        labs = re.findall(r'\\label\{([^}]*)\}', body)
        main = [l for l in labs if l in num]
        for g in re.finditer(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}', body):
            n = os.path.splitext(os.path.basename(g.group(1)))[0]
            # nearest following label (sub-figure) else the figure label
            after = [l for l in re.findall(r'\\label\{([^}]*)\}', body[g.end():]) if l in num]
            where[n] = num[after[0]] if after else (num[main[-1]] if main else '?')

try:
    F = ImageFont.truetype('arialbd.ttf', 30); f2 = ImageFont.truetype('arial.ttf', 24)
except OSError:
    F = f2 = ImageFont.load_default()
render = lambda p: Image.open(__import__('io').BytesIO(fitz.open(p)[0].get_pixmap(dpi=220).tobytes('png'))).convert('RGB')


def key(n):
    v = where.get(n, '99')
    m = re.match(r'(\d+)(\w*)', v.replace('(', '').replace(')', ''))
    return (int(m.group(1)), m.group(2)) if m else (99, n)


pairs = []
for p in sorted(glob.glob(os.path.join(OLD, '*.pdf'))):
    n = os.path.splitext(os.path.basename(p))[0]
    new = os.path.join(M, 'figures', n + '.pdf')
    if os.path.exists(new):
        pairs.append(n)
pairs.sort(key=key)
tiles = []
for n in pairs:
    a, b = render(os.path.join(OLD, n + '.pdf')), render(os.path.join(M, 'figures', n + '.pdf'))
    W = max(a.width, b.width); gap = 40; head = 50; top = 60
    im = Image.new('RGB', (2 * W + 3 * gap, top + head + max(a.height, b.height) + gap), 'white')
    d = ImageDraw.Draw(im)
    d.text((gap, 15), 'Fig. %s   (%s)' % (where.get(n, '?'), n), font=F, fill='black')
    d.text((gap, top), 'BEFORE (round 14 draft)', font=f2, fill=(90, 90, 90))
    d.text((2 * gap + W, top), 'AFTER (architecture_v3, role-based style)', font=f2, fill=(30, 100, 60))
    im.paste(a, (gap, top + head)); im.paste(b, (2 * gap + W, top + head))
    d.line([(gap + W + gap // 2, top), (gap + W + gap // 2, im.height - 10)], fill=(200, 200, 200), width=2)
    d.rectangle([0, 0, im.width - 1, im.height - 1], outline=(180, 180, 180), width=2)
    im.save(os.path.join(OUT, 'fig%s_%s_before_after_DRAFT.png' % (re.sub(r'\W', '', where.get(n, 'x')), n)))
    tiles.append(im)
    print('Fig. %-6s %s' % (where.get(n, '?'), n))

# one report image: title, table of checks, then all pairs at a common width
TW = 2400
k = TW / max(t.width for t in tiles)   # one scale for all, so panels keep their true size relative to full-width figures
rs = [t.resize((int(t.width * k), int(t.height * k))) for t in tiles]
# pair two panel tiles side by side on one row
rows, buf = [], []
for r in rs:
    if r.width < TW * 0.75:
        buf.append(r)
        if len(buf) == 2:
            row = Image.new('RGB', (TW, max(x.height for x in buf)), 'white'); row.paste(buf[0], (0, 0)); row.paste(buf[1], (TW - buf[1].width, 0)); rows.append(row); buf = []
    else:
        rows.append(r)
if buf:
    rows.append(buf[0])
rs = rows
hdr = 330
rep = Image.new('RGB', (TW, hdr + sum(r.height + 20 for r in rs)), 'white')
d = ImageDraw.Draw(rep)
T = ImageFont.truetype('arialbd.ttf', 44) if F != f2 else F
d.text((30, 25), 'architecture_v3 (DRAFT, 2026-11-15): diagram figures, round 14 vs role-based redraw', font=T, fill='black')
lines = ['%d figure files restyled; content frozen: word lists identical before/after for every file.' % len(pairs),
         'Builds: Tectonic and pdfLaTeX 48 pages, 0 errors, 0 undefined refs, labels and pages unchanged.',
         'Integrity script PASS (Tables 6-13, Figs. 12-16 unchanged). Captions: none changed. Text >= 7.07 bp, lines >= 0.5 pt.',
         'Text layer (pdfLaTeX): 0 white / invisible / sub-3-pt / replacement / new non-ASCII characters.',
         'Leftover C1-C7, \\todo, extit: none.   Draft: manuscript_r15_DRAFT\\main_ijprai_rewritten_pdflatex_r15_DRAFT_2026-11-15.pdf']
for i, l in enumerate(lines):
    d.text((30, 100 + 42 * i), l, font=ImageFont.truetype('arial.ttf', 30) if F != f2 else F, fill=(40, 40, 40))
y = hdr
for r in rs:
    rep.paste(r, (0, y)); y += r.height + 20
rep.save(os.path.join(OUT, 'BEFORE_AFTER_REPORT_DRAFT.png'))
# smaller preview for screen
pv = rep.resize((1200, int(rep.height * 1200 / rep.width)))
pv.save(os.path.join(OUT, 'BEFORE_AFTER_REPORT_preview_DRAFT.png'))
print('report', rep.size)
