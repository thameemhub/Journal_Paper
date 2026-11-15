"""Round 12: apply the approved Steps 3 and 4 to the manuscript (same edit scripts as the preview), with the unused
marker styles left in figstyle.tex for now (their removal is shown as a diff first). Rebuilds the six figures with
pdfLaTeX, keeps the old figure PDFs, and compares each new figure with the preview figure.
Usage: python apply_step3_step4.py"""
import hashlib, os, shutil, subprocess, sys
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
SRC = os.path.join(M, r'figures\src')
FIG = os.path.join(M, 'figures')
OLD = os.path.join(FIG, 'old_pdf_before_2026-11-15_c_labels')
PREV = os.path.join(ROOT, r'working\preview_r12\figures')
BUILD = os.path.join(ROOT, r'working\fig_r12_build')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
FIGS = ['fig2_proposed_extreme_rcnn', 'fig3_change_map', 'fig3_loss_flow', 'fig1_pipeline_overview', 'fig5_dataset_splits', 'fig6_deployment_pipeline']
PRE = (r'\RequirePackage[T1]{fontenc}\def\rmdefault{lmr}\RequirePackage{cmap}'
       r'\input{glyphtounicode}\pdfgentounicode=1\input{../../cmex-tounicode}\input{%s.tex}')
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'], PYTHONIOENCODING='utf-8')
py = sys.executable
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()

for cmd in ([py, os.path.join(ROOT, r'layout_tools\step3_text_edits.py'), M, 'apply'],
            [py, os.path.join(ROOT, r'layout_tools\step4_figure_edits.py'), SRC, 'apply-figures']):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print(r.stdout, r.stderr)
    assert r.returncode == 0

os.makedirs(OLD, exist_ok=True)
if os.path.isdir(BUILD):
    shutil.rmtree(BUILD)
os.makedirs(BUILD)
for n in FIGS:
    cur = os.path.join(FIG, n + '.pdf')
    bak = os.path.join(OLD, n + '.pdf')
    assert not os.path.exists(bak), 'backup exists already: ' + bak
    shutil.copy2(cur, bak)
    assert sha(bak) == sha(cur)
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-output-directory', BUILD, '-jobname', n, PRE % n],
                       cwd=SRC, env=env, capture_output=True, text=True, errors='replace')
    log = open(os.path.join(BUILD, n + '.log'), encoding='utf-8', errors='replace').read()
    errs = [l for l in log.splitlines() if l.startswith('!')]
    assert r.returncode == 0 and not errs, (n, errs)
    shutil.copy2(os.path.join(BUILD, n + '.pdf'), cur)
    a, b = fitz.open(cur), fitz.open(os.path.join(PREV, n + '.pdf'))
    pa, pb = a[0].get_pixmap(dpi=300), b[0].get_pixmap(dpi=300)
    same_px = pa.samples == pb.samples
    same_txt = [(t['chars'], t['bbox']) for t in a[0].get_texttrace()] == [(t['chars'], t['bbox']) for t in b[0].get_texttrace()]
    print('%-28s rebuilt | old kept: %s | identical to the preview figure: pixels %s, text %s' % (n, os.path.relpath(bak, M), same_px, same_txt))
    assert same_px and same_txt
