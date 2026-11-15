"""Rebuild the six round-12 figures from the current sources into a scratch folder and confirm they are pixel- and
text-identical to the figure PDFs in the manuscript. The manuscript figures are not replaced. Read-only for the manuscript.
Usage: python verify_figs_unchanged.py"""
import os, shutil, subprocess
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
SRC = os.path.join(M, r'figures\src')
BUILD = os.path.join(ROOT, r'working\fig_r12_verify')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
FIGS = ['fig2_proposed_extreme_rcnn', 'fig3_change_map', 'fig3_loss_flow', 'fig1_pipeline_overview', 'fig5_dataset_splits', 'fig6_deployment_pipeline']
PRE = (r'\RequirePackage[T1]{fontenc}\def\rmdefault{lmr}\RequirePackage{cmap}'
       r'\input{glyphtounicode}\pdfgentounicode=1\input{../../cmex-tounicode}\input{%s.tex}')
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
if os.path.isdir(BUILD):
    shutil.rmtree(BUILD)
os.makedirs(BUILD)
ok = True
for n in FIGS:
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-output-directory', BUILD, '-jobname', n, PRE % n],
                       cwd=SRC, env=env, capture_output=True, text=True, errors='replace')
    log = open(os.path.join(BUILD, n + '.log'), encoding='utf-8', errors='replace').read()
    errs = [l for l in log.splitlines() if l.startswith('!')]
    a, b = fitz.open(os.path.join(BUILD, n + '.pdf'))[0], fitz.open(os.path.join(M, 'figures', n + '.pdf'))[0]
    px = a.get_pixmap(dpi=300).samples == b.get_pixmap(dpi=300).samples
    tx = [(t['chars'], t['bbox']) for t in a.get_texttrace()] == [(t['chars'], t['bbox']) for t in b.get_texttrace()]
    print('%-28s exit %d errors %d | identical to the figure in the manuscript: pixels %s, text %s' % (n, r.returncode, len(errs), px, tx))
    ok &= r.returncode == 0 and not errs and px and tx
print('RESULT:', 'PASS' if ok else 'FAIL')
