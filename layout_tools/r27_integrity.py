"""Round 27 integrity: manuscript_r27_DRAFT equals manuscript_r26_DRAFT with r27_text.py applied (plus the rebuilt
figure PDFs of the two edited figure sources); no table environment changed; no number in the text changed except
in the edited sentences (each changed number is listed)."""
import os, re, sys, tempfile, shutil
ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r26_DRAFT'), os.path.join(ROOT, 'manuscript_r27_DRAFT')
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r27_text.py'), encoding='utf-8').read(), g)
tmp = tempfile.mkdtemp()
files = sorted({f for f, *_ in g['E']})
for f in files:
    os.makedirs(os.path.dirname(os.path.join(tmp, f)), exist_ok=True)
    shutil.copy2(os.path.join(A, f), os.path.join(tmp, f))
g['apply'](tmp)
REBUILT = {os.path.normpath(p) for p in ['figures/fig3_change_map.pdf', 'figures/fig6_deployment_pipeline.pdf',
                                         'figures/src/fig3_change_map.pdf', 'figures/src/fig6_deployment_pipeline.pdf',
                                         'figures/src/fig3_change_map.log', 'figures/src/fig6_deployment_pipeline.log',
                                         'figures/src/fig3_change_map.aux', 'figures/src/fig6_deployment_pipeline.aux']}
fail, rebuilt = [], []
for d, _, fs in os.walk(B):
    rel = os.path.relpath(d, B)
    if rel.split(os.sep)[0] in ('.git', 'build_rewritten'):
        continue
    for f in fs:
        r = os.path.normpath(os.path.join(rel, f))
        if rel == '.' and (f.endswith(('.aux', '.log', '.out', '.bbl', '.blg')) or f.startswith('main_ijprai_rewritten_pdflatex_r27')):
            continue
        pa = os.path.join(A, r)
        if not os.path.exists(pa):
            fail.append('new file ' + r); continue
        exp = os.path.join(tmp, r)
        same = open(exp if os.path.exists(exp) else pa, 'rb').read() == open(os.path.join(B, r), 'rb').read()
        if not same:
            (rebuilt if r in REBUILT else fail).append(r if r in REBUILT else 'unlogged difference in ' + r)
shutil.rmtree(tmp)
for f in os.listdir(os.path.join(A, 'sections_rewritten')):
    if f.endswith('.tex'):
        sa = open(os.path.join(A, 'sections_rewritten', f), 'rb').read().decode('utf-8')
        sb = open(os.path.join(B, 'sections_rewritten', f), 'rb').read().decode('utf-8')
        for t in re.findall(r'\\begin\{table\}.*?\\end\{table\}', sa, re.S):
            if t not in sb:
                fail.append('table changed in ' + f)
# numbers that appear in an edited old string but not in its new string (and the reverse)
num = re.compile(r'\d+(?:\.\d+)?')
for f, old, new, item in g['E']:
    a, b = sorted(num.findall(old)), sorted(num.findall(new))
    if a != b:
        print('numbers %-22s removed %s | added %s' % (item, sorted(set(a) - set(b)), sorted(set(b) - set(a))))
print('rebuilt figure files: %s' % rebuilt)
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
