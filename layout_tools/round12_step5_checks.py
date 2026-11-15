"""Round 12, Step 5 checks (read-only).
Usage: python round12_step5_checks.py <base_commit> <pdf> [<pdf> ...]
 1. tokens removed from / added to the sources since <base_commit>: C-labels, numbers, \\cite keys, \\label and \\ref keys
 2. ResNet stage names (C_1..C_5 in math) and FC1/FC2 in Fig. 5: still present in source and PDF
 3. text layer of each PDF: white, invisible (render mode 3), transparent or tiny (< 4 pt) text; tabs and control characters"""
import collections, glob, os, re, subprocess, sys
import fitz

M = r'C:\Journal_Paper\manuscript'
BASE = sys.argv[1]
FILES = (['main_ijprai_rewritten.tex'] + ['sections_rewritten/' + os.path.basename(f) for f in sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')))]
         + ['figures/src/' + os.path.basename(f) for f in sorted(glob.glob(os.path.join(M, 'figures', 'src', '*.tex')))])
sys.path.insert(0, r'C:\Journal_Paper\rewrite_tools')
from verify import numbers


def old(path):
    return subprocess.run(['git', 'show', '%s:%s' % (BASE, path)], cwd=M, capture_output=True, text=True, encoding='utf-8').stdout


def strip_comments(s):
    return '\n'.join(re.sub(r'(?<!\\)%.*', '', l) for l in s.split('\n'))


print('=== 1. tokens per file, %s -> working tree' % BASE)
tot = collections.Counter()
for f in FILES:
    a, b = old(f), open(os.path.join(M, f), encoding='utf-8').read()
    if a == b:
        continue
    A, B = strip_comments(a), strip_comments(b)
    ca = collections.Counter(re.findall(r'\\textsf\{(C[1-7n])\}', A))
    cb = collections.Counter(re.findall(r'\\textsf\{(C[1-7n])\}', B))
    na, nb = numbers(A), numbers(B)
    ka = collections.Counter(re.findall(r'\\cite[pt]?\{([^}]*)\}', A)); kb = collections.Counter(re.findall(r'\\cite[pt]?\{([^}]*)\}', B))
    la = collections.Counter(re.findall(r'\\label\{([^}]*)\}', A)); lb = collections.Counter(re.findall(r'\\label\{([^}]*)\}', B))
    ra = collections.Counter(re.findall(r'\\ref\{([^}]*)\}', A)); rb = collections.Counter(re.findall(r'\\ref\{([^}]*)\}', B))
    print('  %s' % f)
    print('     C-label tokens removed: %s (%d) | added: %s' % (dict(sorted((ca - cb).items())), sum((ca - cb).values()), dict(cb - ca)))
    tot += ca - cb
    print('     numbers removed: %s | added: %s' % (dict(na - nb), dict(nb - na)))
    print('     cite keys removed: %s | added: %s' % (dict(ka - kb), dict(kb - ka)))
    print('     labels removed: %s | added: %s' % (dict(la - lb), dict(lb - la)))
    print('     refs removed: %s | added: %s' % (dict(ra - rb), dict(rb - ra)))
print('  C-label tokens removed in all files: %d %s' % (sum(tot.values()), dict(sorted(tot.items()))))

print('=== 2. look-alikes that must stay')
for f, rx in (('sections_rewritten/04_proposed_methodology.tex', r'\$C_2\$ through \$C_5\$'), ('sections_rewritten/04_proposed_methodology.tex', r'\$C_1\$--\$C_5\$'),
              ('sections_rewritten/08_ablation_study.tex', r'\$C_1\$--\$C_5\$'), ('figures/src/fig_supp1a_head_cls.tex', r'FC1'), ('figures/src/fig_supp1a_head_cls.tex', r'FC2')):
    a, b = len(re.findall(rx, old(f))), len(re.findall(rx, open(os.path.join(M, f), encoding='utf-8').read()))
    print('  %-48s %-22s before %d after %d %s' % (f, rx.replace('\\', ''), a, b, 'OK' if a == b and b > 0 else 'CHECK'))

for p in sys.argv[2:]:
    d = fitz.open(p)
    print('=== 3. %s' % p)
    stage, fc, white, invis, transp, tiny, ctrl = [], [], [], [], [], [], []
    for i, pg in enumerate(d):
        t = pg.get_text()
        if re.search(r'C2\s*through\s*C5', ' '.join(t.split())):
            stage.append(i + 1)
        if 'FC1' in t and 'FC2' in t:
            fc.append(i + 1)
        for m in re.finditer(r'[\x00-\x08\x0b-\x1f\x7f\t]', t):
            ctrl.append((i + 1, hex(ord(m.group(0)))))
        for tr in pg.get_texttrace():
            s = ''.join(chr(c[0]) for c in tr['chars']).strip()
            if not s:
                continue
            col = tr.get('color') or (0, 0, 0)
            if len(col) >= 3 and min(col[:3]) > 0.9:
                white.append((i + 1, s[:30]))
            if tr.get('type') == 3:
                invis.append((i + 1, s[:30]))
            if tr.get('opacity', 1) < 0.99:
                transp.append((i + 1, s[:30]))
            if tr['size'] * max(abs(tr['dir'][0]), abs(tr['dir'][1]), 1e-9) < 4.0 and tr['size'] < 4.0:
                tiny.append((i + 1, s[:20], round(tr['size'], 2)))
    print('  stage names "C2 through C5" on pages:', stage)
    print('  FC1 and FC2 (Fig. 5) on pages:', fc)
    print('  white text: %d %s' % (len(white), white[:10]))
    print('  invisible text (render mode 3): %d %s' % (len(invis), invis[:10]))
    print('  transparent text: %d %s' % (len(transp), transp[:10]))
    print('  text under 4 pt: %d %s' % (len(tiny), tiny[:10]))
    print('  tab or control characters: %d %s' % (len(ctrl), ctrl[:10]))
