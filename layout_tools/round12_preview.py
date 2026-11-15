"""Round 12: build a PREVIEW of the whole paper with the proposed Steps 3 and 4 applied, in a copy of the manuscript.
The manuscript itself is only read. Nothing here is applied to it.
Usage: python round12_preview.py <out_dir_for_pngs_and_pdf>
  1. copies the manuscript files needed for the build to working\\preview_r12
  2. applies step3_text_edits.py and step4_figure_edits.py to the copy
  3. rebuilds Figs. 2, 3, 8, 10, 11 and 17 in the copy with pdfLaTeX (same preamble additions as Fig. 4 in round 8)
  4. compares each rebuilt figure with the current one and writes before/after PNGs
  5. builds the paper from the copy with pdfLaTeX + BibTeX"""
import os, re, shutil, subprocess, sys
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
W = os.path.join(ROOT, r'working\preview_r12')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
OUT = sys.argv[1]
FIGS = [('fig2_proposed_extreme_rcnn', 'Fig2'), ('fig3_change_map', 'Fig3'), ('fig3_loss_flow', 'Fig8'),
        ('fig1_pipeline_overview', 'Fig10'), ('fig5_dataset_splits', 'Fig11'), ('fig6_deployment_pipeline', 'Fig17')]
PRE = (r'\RequirePackage[T1]{fontenc}\def\rmdefault{lmr}\RequirePackage{cmap}'
       r'\input{glyphtounicode}\pdfgentounicode=1\input{../../cmex-tounicode}\input{%s.tex}')
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])

if os.path.isdir(W):
    shutil.rmtree(W)
os.makedirs(W)
for f in ('ws-ijprai.cls', 'ws-ijprai.bst', 'references.bib', 'main_ijprai_rewritten.tex', 'cmex-tounicode.tex'):
    shutil.copy2(os.path.join(M, f), W)
shutil.copytree(os.path.join(M, 'sections_rewritten'), os.path.join(W, 'sections_rewritten'))
shutil.copytree(os.path.join(M, 'main_ijprai_rewritten'), os.path.join(W, 'main_ijprai_rewritten'))
shutil.copytree(os.path.join(M, 'figures'), os.path.join(W, 'figures'),
                ignore=shutil.ignore_patterns('old*', 'current_*'))
for f in os.listdir(os.path.join(M, 'figures')):  # PNG figures used by the paper
    if f.endswith('.png'):
        shutil.copy2(os.path.join(M, 'figures', f), os.path.join(W, 'figures'))
if os.path.isdir(os.path.join(M, 'thumbnails')):
    shutil.copytree(os.path.join(M, 'thumbnails'), os.path.join(W, 'thumbnails'))

py = sys.executable
for cmd in ([py, os.path.join(ROOT, r'layout_tools\step3_text_edits.py'), W, 'apply'],
            [py, os.path.join(ROOT, r'layout_tools\step4_figure_edits.py'), os.path.join(W, r'figures\src'), 'apply']):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(env, PYTHONIOENCODING='utf-8'))
    print(r.stdout[-1500:], r.stderr[-1500:])
    assert r.returncode == 0

src = os.path.join(W, r'figures\src')
build = os.path.join(W, 'figbuild')
os.makedirs(build)


def texts(pg):
    return [(''.join(chr(c[0]) for c in tr['chars']), round(tr['size'], 2), tuple(round(v, 1) for v in tr['bbox'])) for tr in pg.get_texttrace()]


for name, tag in FIGS:
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-output-directory', build, '-jobname', name, PRE % name],
                       cwd=src, env=env, capture_output=True, text=True, errors='replace')
    log = open(os.path.join(build, name + '.log'), encoding='utf-8', errors='replace').read()
    errs = [l for l in log.splitlines() if l.startswith('!')]
    over = re.findall(r'Overfull \\hbox[^\n]*', log)
    print('%-28s pdflatex exit %d errors %s overfull %d' % (name, r.returncode, errs, len(over)))
    assert r.returncode == 0 and not errs
    shutil.copy2(os.path.join(build, name + '.pdf'), os.path.join(W, 'figures', name + '.pdf'))
    a, b = fitz.open(os.path.join(M, 'figures', name + '.pdf'))[0], fitz.open(os.path.join(W, 'figures', name + '.pdf'))[0]
    ta, tb = texts(a), texts(b)
    sa, sb = [t[0] for t in ta], [t[0] for t in tb]
    gone = [x for x in sa if x not in sb]
    new = [x for x in sb if x not in sa]
    small = sorted(set(t[1] for t in tb))
    print('   page box %s -> %s | text objects %d -> %d | removed %s | added %s | font sizes (pt, before scaling) %s' % (
        tuple(round(v, 1) for v in a.rect), tuple(round(v, 1) for v in b.rect), len(ta), len(tb), gone, new, small))
    for t2, pg in (('before', a), ('after', b)):
        pg.get_pixmap(dpi=200).save(os.path.join(OUT, 'step4_%s_%s.png' % (tag, t2)))

# paper
def run(*a):
    return subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=W, env=env, capture_output=True, text=True, errors='replace')


run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
run('bibtex', 'main_ijprai_rewritten')
for _ in range(3):
    r = run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
log = open(os.path.join(W, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
print('paper: exit %d | errors %d | undefined refs/cites %d | %s' % (
    r.returncode, len(re.findall(r'^!', log, re.M)), len(re.findall(r'(Reference|Citation) .* undefined', log)),
    (re.search(r'Output written.*', log) or ['NO OUTPUT'])[0]))
for w in sorted(set(re.findall(r'^(?:LaTeX|Package|Class)[^\n]*Warning[^\n]*', log, re.M))):
    print('   ', w)
