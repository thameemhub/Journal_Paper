"""Round 26 integrity: manuscript_r26_DRAFT equals manuscript_r25_DRAFT with r26_text.py applied; nothing else differs;
every other table environment unchanged."""
import os, re, sys, tempfile, shutil
ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r25_DRAFT'), os.path.join(ROOT, 'manuscript_r26_DRAFT')
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r26_text.py'), encoding='utf-8').read(), g)
tmp = tempfile.mkdtemp()
F = g['F']
os.makedirs(os.path.dirname(os.path.join(tmp, F)))
shutil.copy2(os.path.join(A, F), os.path.join(tmp, F))
g['apply_to'](tmp)
fail = []
for d, _, fs in os.walk(B):
    rel = os.path.relpath(d, B)
    if rel.split(os.sep)[0] in ('.git', 'build_rewritten'):
        continue
    for f in fs:
        r = os.path.normpath(os.path.join(rel, f))
        if rel == '.' and (f.endswith(('.aux', '.log', '.out', '.bbl', '.blg')) or f.startswith('main_ijprai_rewritten_pdflatex_r26')):
            continue
        pa = os.path.join(A, r)
        if not os.path.exists(pa):
            fail.append('new file ' + r)
            continue
        exp = os.path.join(tmp, r)
        if open(exp if os.path.exists(exp) else pa, 'rb').read() != open(os.path.join(B, r), 'rb').read():
            fail.append('unlogged difference in ' + r)
shutil.rmtree(tmp)
for f in os.listdir(os.path.join(A, 'sections_rewritten')):
    if not f.endswith('.tex'):
        continue
    sa = open(os.path.join(A, 'sections_rewritten', f), 'rb').read().decode('utf-8')
    sb = open(os.path.join(B, 'sections_rewritten', f), 'rb').read().decode('utf-8')
    for t in re.findall(r'\\begin\{table\}.*?\\end\{table\}', sa, re.S):
        if t not in sb and 'tab:external_e_fewshot' not in t:
            fail.append('other table changed in ' + f)
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
