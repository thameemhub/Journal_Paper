"""Round 22 integrity: manuscript_r22_DRAFT equals manuscript_r21_DRAFT with exactly the logged edits (r22_text.py) applied,
in every .tex file; the only changed binary files are the four redrawn figure images (Figs. 12-14). Tables 6-13 unchanged."""
import hashlib, os, sys
ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r21_DRAFT'), os.path.join(ROOT, 'manuscript_r22_DRAFT')
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r22_text.py'), encoding='utf-8').read(), g)
E = g['E']
SKIP = ('.git', 'build_rewritten', 'old', 'renders', 'rendered_pages')
fail, changed = [], []
for d, _, fs in os.walk(B):
    rel = os.path.relpath(d, B)
    if any(rel.split(os.sep)[0].startswith(s) for s in SKIP):
        continue
    for f in fs:
        r = os.path.normpath(os.path.join(rel, f))
        if f.endswith(('.aux', '.log', '.pdf', '.out', '.bbl', '.blg', '.synctex.gz')) and rel == '.':
            continue
        pa, pb = os.path.join(A, r), os.path.join(B, r)
        if not os.path.exists(pa):
            fail.append('new file ' + r); continue
        a, b = open(pa, 'rb').read(), open(pb, 'rb').read()
        if f.endswith('.tex'):
            sa = a.decode('utf-8')
            for ef, _, old, new, _ in E:
                if os.path.normpath(ef) == r:
                    sa = sa.replace(old, new)
            if sa != b.decode('utf-8'):
                fail.append('unlogged difference in ' + r)
        elif a != b:
            changed.append(r)
exp = [os.path.normpath('figures/' + x) for x in ('ext_confusion_A_full_data.png', 'ext_confusion_B_V4_Extreme_RCNN_K10.png', 'fnr_ablation_comparison.png', 'fsod_kshot_benchmark.png')]
if sorted(changed) != sorted(exp):
    fail.append('changed binary files %s, expected %s' % (sorted(changed), exp))
print('tex files: r21 + %d logged edits == r22: %s' % (len(E), 'yes' if not [x for x in fail if 'unlogged' in x] else 'NO'))
print('changed binary files: %s' % sorted(changed))
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
