"""Rebuild the six diagrams that use the change-marker style and compare each with its backup:
every text object (string, font, size; position within 0.05 pt) and every shape's outer edge (within 0.1 pt)
must be unchanged; only colours may differ.
Usage: python rebuild_marker_figs.py [--no-build]"""
import subprocess, shutil, os, sys, fitz
SRC = r'C:\Journal_Paper\manuscript\figures\src'
FIG = r'C:\Journal_Paper\manuscript\figures'
OLD = os.path.join(FIG, 'old_pdf_before_2026-11-11_markers')
NAMES = ['fig2_proposed_extreme_rcnn', 'fig3_change_map', 'fig3_loss_flow', 'fig1_pipeline_overview',
         'fig5_dataset_splits', 'fig6_deployment_pipeline']


def texts(page):
    out = []
    for tr in page.get_texttrace():
        s = ''.join(chr(c[0]) for c in tr['chars'])
        out.append((s, tr['font'], round(tr['size'], 2), tuple(round(v, 1) for v in tr['bbox']), tuple(round(c, 3) for c in tr['color'])))
    return out


def draws(page):
    return [(d['type'], tuple(round(v, 1) for v in d['rect']), d.get('fill'), d.get('color'), d.get('width')) for d in page.get_drawings()]


ok = True
for n in NAMES:
    if '--no-build' not in sys.argv:
        r = subprocess.run([r'C:\Journal_Paper\working\tectonic_bin\tectonic.exe', '-X', 'compile', n + '.tex'],
                           cwd=SRC, capture_output=True, text=True, timeout=300)
        errs = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith('error') or l.startswith('! ')]
        print(n, 'build exit', r.returncode, errs)
        if r.returncode != 0:
            ok = False; continue
        shutil.copy2(os.path.join(SRC, n + '.pdf'), os.path.join(FIG, n + '.pdf'))
    a, b = fitz.open(os.path.join(OLD, n + '.pdf'))[0], fitz.open(os.path.join(FIG, n + '.pdf'))[0]
    ta, tb = texts(a), texts(b)
    # text: same strings, fonts, sizes in the same order, and every box within 0.05 pt
    same_geom = [x[:3] for x in ta] == [x[:3] for x in tb]
    tshift = max((max(abs(p - q) for p, q in zip(x['bbox'], y['bbox'])) for x, y in zip(a.get_texttrace(), b.get_texttrace())), default=0)
    col = [(x[0], x[4], y[4]) for x, y in zip(ta, tb) if x[4] != y[4]]
    white = [x[0] for x in tb if min(x[4]) > 0.9]
    da, db = a.get_drawings(), b.get_drawings()
    # shapes: compare OUTER edges. A marker disc was fill-only and is now fill+stroke, so half its line width is added.
    dshift = 0
    for x, y in zip(da, db):
        w = (y.get('width') or 0) / 2 if (x['type'] == 'f' and y['type'] == 'fs') else 0
        dshift = max(dshift, max(abs(p - q) for p, q in zip(x['rect'], fitz.Rect(y['rect']) + (-w, -w, w, w))))
    restyled = sum(1 for x, y in zip(da, db) if (x['type'], x.get('fill'), x.get('color')) != (y['type'], y.get('fill'), y.get('color')))
    print(f'  page box identical: {a.rect == b.rect} | text objects {len(ta)} -> {len(tb)} | strings/fonts/sizes identical: {same_geom} | max text shift {tshift:.3f} pt')
    print(f'  recoloured text objects: {len(col)} {sorted(set(c[0] for c in col))} {sorted(set((c[1], c[2]) for c in col))}')
    print(f'  white text left: {white}')
    print(f'  drawings {len(da)} -> {len(db)} | max outer-edge shift {dshift:.3f} pt | restyled shapes: {restyled}')
    ok &= same_geom and tshift <= 0.05 and dshift <= 0.1 and len(da) == len(db) and not white and a.rect == b.rect
print('RESULT:', 'PASS' if ok else 'FAIL')
