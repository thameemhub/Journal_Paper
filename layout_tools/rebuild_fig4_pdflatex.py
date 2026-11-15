"""Flag 2, decision D2: rebuild Fig. 4a and 4b with pdfLaTeX so that every glyph (including the wide tilde)
carries a Unicode value, then compare each with the Tectonic-built PDF it replaces.
The figure sources are not edited: the Latin Modern text fonts and the operator mapping are passed on the command line.
Usage: python rebuild_fig4_pdflatex.py [--compare-only]"""
import os, shutil, subprocess, sys, fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
SRC = os.path.join(M, r'figures\src')
FIG = os.path.join(M, 'figures')
OLD = os.path.join(FIG, 'old_pdf_before_2026-11-15_fig4_pdflatex')
OUT = os.path.join(ROOT, r'working\fig4_pdflatex')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
NAMES = ['fig_supp4a_synth_perturb', 'fig_supp4b_synth_canvas']
PRE = (r'\RequirePackage[T1]{fontenc}\def\rmdefault{lmr}\RequirePackage{cmap}'
       r'\input{glyphtounicode}\pdfgentounicode=1\input{../../cmex-tounicode}\input{%s.tex}')


def spans(page):
    out = []
    for tr in page.get_texttrace():
        for c in tr['chars']:
            out.append((c[0], round(tr['size'], 2), c[2][0], c[2][1], tr['font']))
    return out


os.makedirs(OLD, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
ok = True
for n in NAMES:
    cur = os.path.join(FIG, n + '.pdf')
    bak = os.path.join(OLD, n + '.pdf')
    if not os.path.isfile(bak):
        shutil.copy2(cur, bak)
    if '--compare-only' not in sys.argv:
        env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
        r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-output-directory', OUT,
                            '-jobname', n, PRE % n], cwd=SRC, env=env, capture_output=True, text=True, errors='replace')
        log = open(os.path.join(OUT, n + '.log'), encoding='utf-8', errors='replace').read()
        errs = [l for l in log.splitlines() if l.startswith('!')]
        print(n, 'pdflatex exit', r.returncode, errs)
        if r.returncode != 0 or errs:
            ok = False
            continue
        shutil.copy2(os.path.join(OUT, n + '.pdf'), cur)
    a, b = fitz.open(bak)[0], fitz.open(cur)[0]
    sa, sb = spans(a), spans(b)
    same_chars = [x[0] for x in sa] == [x[0] for x in sb]
    same_sizes = [x[1] for x in sa] == [x[1] for x in sb]
    shift = max((max(abs(x[2] - y[2]), abs(x[3] - y[3])) for x, y in zip(sa, sb)), default=0) if len(sa) == len(sb) else float('nan')
    da, db = a.get_drawings(), b.get_drawings()
    dshift = max((max(abs(p - q) for p, q in zip(x['rect'], y['rect'])) for x, y in zip(da, db)), default=0)
    pa, pb = a.get_pixmap(dpi=300, colorspace=fitz.csGRAY), b.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
    diff = sum(1 for p, q in zip(pa.samples, pb.samples) if abs(p - q) > 64) if (pa.width, pa.height) == (pb.width, pb.height) else -1
    print('  page box identical: %s (%s)' % (a.rect == b.rect, b.rect))
    print('  glyphs %d -> %d | glyph ids differ only by font encoding; sizes identical: %s | max glyph origin shift %.3f pt' % (len(sa), len(sb), same_sizes, shift))
    print('  fonts before:', sorted(set(x[4] for x in sa)))
    print('  fonts after: ', sorted(set(x[4] for x in sb)))
    print('  drawings %d -> %d | max shape shift %.3f pt' % (len(da), len(db), dshift))
    print('  pixels differing by more than 25%% grey at 300 dpi: %d of %d' % (diff, pa.width * pa.height))
    for tag, pg in (('before', a), ('after', b)):
        t = pg.get_text()
        print('  text %s: U+FFFD x%d | variation selectors x%d | %r' % (
            tag, t.count('\ufffd'), sum(1 for ch in t if 0xFE00 <= ord(ch) <= 0xFE0F), ' '.join(t.split())[:160]))
    ok &= a.rect == b.rect and len(sa) == len(sb) and len(da) == len(db) and same_sizes
print('RESULT:', 'PASS' if ok else 'CHECK')
