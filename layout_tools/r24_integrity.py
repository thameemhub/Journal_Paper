"""Round 24 integrity: manuscript_r24_DRAFT equals manuscript_r22_DRAFT with exactly the logged edits of r24_text.py
(8 text edits + 1 bib entry) applied; no other file differs. Tables 6-13 untouched (only a new table is added)."""
import os, sys, tempfile, shutil
ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r22_DRAFT'), os.path.join(ROOT, 'manuscript_r24_DRAFT')
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r24_text.py'), encoding='utf-8').read(), g)
SKIP = ('.git', 'build_rewritten', 'old', 'renders', 'rendered_pages')
# expected = r22 with the edits applied, in a temp copy
tmp = tempfile.mkdtemp()
for f in set(e[0] for e in g['E']) | {'references.bib'}:
    os.makedirs(os.path.dirname(os.path.join(tmp, f)) or tmp, exist_ok=True)
    shutil.copy2(os.path.join(A, f), os.path.join(tmp, f))
g['apply_to'](tmp)
fail, changed = [], []
for d, _, fs in os.walk(B):
    rel = os.path.relpath(d, B)
    if any(rel.split(os.sep)[0].startswith(s) for s in SKIP):
        continue
    for f in fs:
        r = os.path.normpath(os.path.join(rel, f))
        if rel == '.' and (f.endswith(('.aux', '.log', '.out', '.bbl', '.blg', '.synctex.gz')) or f.startswith('main_ijprai_rewritten_pdflatex_r24')):
            continue
        pa, pb = os.path.join(A, r), os.path.join(B, r)
        if not os.path.exists(pa):
            fail.append('new file ' + r); continue
        exp = os.path.join(tmp, r)
        a = open(exp if os.path.exists(exp) else pa, 'rb').read()
        if a != open(pb, 'rb').read():
            fail.append('unlogged difference in ' + r)
        elif os.path.exists(exp):
            changed.append(r)
shutil.rmtree(tmp)
# protected tables 6-13: every table environment of r22 still present verbatim in r24
import re
for f in ('07_results_comparative_analysis.tex', '08_ablation_study.tex', '09_error_analysis_discussion.tex', '10_deployment_considerations.tex'):
    sa = open(os.path.join(A, 'sections_rewritten', f), 'rb').read().decode('utf-8')
    sb = open(os.path.join(B, 'sections_rewritten', f), 'rb').read().decode('utf-8')
    for t in re.findall(r'\\begin\{table\}.*?\\end\{table\}', sa, re.S):
        if t not in sb:
            fail.append('existing table changed in ' + f)
print('files changed by the logged edits: %s' % sorted(changed))
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
