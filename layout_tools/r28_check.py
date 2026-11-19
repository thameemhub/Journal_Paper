"""Round 28 invariants: each humanizer edit keeps every number, math segment and reference of the old text;
r28 = r26 + r28_text.py edits and nothing else."""
import os, re, sys, tempfile, shutil
ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r26_DRAFT'), os.path.join(ROOT, 'manuscript_r28_DRAFT')
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r28_text.py'), encoding='utf-8').read(), g)
fail = []
for f, o, n, w in g['E']:
    num = lambda t: sorted(re.findall(r'\d+(?:\.\d+)?', t))
    mth = lambda t: sorted(re.findall(r'\$[^$]*\$', t))
    refs = re.findall(r'\\(?:ref|cite\w*)\{[^}]*\}', o)
    ok = num(o) == num(n) and set(mth(o)) <= set(mth(n)) and all(r in n for r in refs)
    print('%-45s numbers %s | math %s | refs %s' % (w[:45], num(o) == num(n), set(mth(o)) <= set(mth(n)), all(r in n for r in refs)))
    if not ok:
        fail.append(w)
tmp = tempfile.mkdtemp()
for f in {e[0] for e in g['E']}:
    os.makedirs(os.path.dirname(os.path.join(tmp, f)) or tmp, exist_ok=True)
    shutil.copy2(os.path.join(A, f), os.path.join(tmp, f))
g['apply'](tmp)
for d, _, fs in os.walk(B):
    rel = os.path.relpath(d, B)
    if rel.split(os.sep)[0] in ('.git', 'build_rewritten'):
        continue
    for f in fs:
        r = os.path.normpath(os.path.join(rel, f))
        if rel == '.' and (f.endswith(('.aux', '.log', '.out', '.bbl', '.blg')) or f.startswith('main_ijprai_rewritten_pdflatex_r28')):
            continue
        exp = os.path.join(tmp, r)
        if open(exp if os.path.exists(exp) else os.path.join(A, r), 'rb').read() != open(os.path.join(B, r), 'rb').read():
            fail.append('unlogged difference in ' + r)
shutil.rmtree(tmp)
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
