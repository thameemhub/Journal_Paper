"""Value-integrity check for the layout task: compares the document body (after \\begin{document})
of main_ijprai_rewritten.tex and every sections_rewritten/*.tex against a baseline git commit.
Reports (1) the multiset of numbers in running text, (2) every table's cell strings row by row
(LaTeX formatting stripped), (3) SHA-256 of Tables 6-13 / result-figure environments (must be identical).
Usage: python layout_integrity.py [baseline_commit]   (default 9075888, the pre-layout state)"""
import re, sys, subprocess, hashlib, os
from collections import Counter
sys.path.insert(0, r'C:\Journal_Paper\rewrite_tools')
from verify import numbers

M = r'C:\Journal_Paper\manuscript'
BASE = sys.argv[1] if len(sys.argv) > 1 else '9075888'
FILES = ['main_ijprai_rewritten.tex'] + ['sections_rewritten/' + f for f in sorted(os.listdir(os.path.join(M, 'sections_rewritten'))) if f.endswith('.tex')]
FROZEN_LABELS = ['tab:main_comparison', 'tab:kshot_progression', 'tab:per_class_metrics', 'tab:per_seed_extreme',
                 'tab:cross_dataset_transfer', 'tab:ablation_matrix', 'tab:confusion_matrices', 'tab:speed_benchmark',
                 'fig:kshot_progression', 'fig:fnr_ablation', 'fig:confusion_plots', 'fig:qualitative_shaded', 'fig:qualitative_overlay']


def git_show(path):
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=M, capture_output=True, text=True, encoding='utf-8').stdout


def body(s, path):
    return s.split('\\begin{document}', 1)[1] if path.startswith('main') else s


def strip_fmt(cell):
    c = re.sub(r'%.*', '', cell)
    c = re.sub(r'\\(multicolumn|multirow)\{[^}]*\}\{[^}]*\}', '', c)
    c = re.sub(r'\\(textbf|textit|mathbf|mbox|makecell|shortstack|tableheaderfont|text|mathrm)\b', '', c)
    c = re.sub(r'\\(,|;|!|quad|qquad|hfill|centering|arraybackslash|raggedright|raggedleft)', '', c)
    c = re.sub(r'\\(hphantom|vphantom|phantom)\{[^}]*\}', '', c)
    c = re.sub(r'\\(cmidrule|cline)(\([^)]*\))?\{[^}]*\}', '', c)
    c = re.sub(r'\\(toprule|midrule|bottomrule|colrule|botrule|hline|tablefontsize|tablenoteA?font)', '', c)
    c = re.sub(r'[{}\s~]', '', c)
    return c


# Author-approved text changes inside table cells: (label, before, after, reason)
APPROVED_CELL_CHANGES = [
    ('tab:cross_dataset_specs', 'Licence', 'License', 'American spelling, author-approved 2026-11-09'),
]


def apply_approved(lab, rows):
    for l, a, b, _ in APPROVED_CELL_CHANGES:
        if l == lab:
            rows = [tuple(b if c == a else c for c in r) for r in rows]
    return rows


def tables(s):
    out = {}
    for m in re.finditer(r'\\begin\{table\}.*?\\end\{table\}', s, re.S):
        blk = m.group(0)
        lab = re.search(r'\\label\{([^}]*)\}', blk)
        lab = lab.group(1) if lab else '?'
        tab = re.search(r'\\begin\{tabular\*?\}.*?\\end\{tabular\*?\}', blk, re.S) or re.search(r'\\begin\{tabularx\}.*?\\end\{tabularx\}', blk, re.S)
        rows = []
        if tab:
            inner = re.sub(r'^\\begin\{tabular[x*]?\}(\{[^}]*\})*(\{(?:[^{}]|\{[^{}]*\})*\})', '', tab.group(0))
            inner = re.sub(r'\\end\{tabular[x*]?\}$', '', inner)
            for r in re.split(r'\\\\', inner):
                cells = [strip_fmt(c) for c in r.split('&')]
                if any(cells):
                    rows.append(tuple(c for c in cells))
        out[lab] = (rows, blk)
    return out


def env_hash(s, lab):
    for m in re.finditer(r'\\begin\{(table|figure)\}.*?\\end\{\1\}', s, re.S):
        if '\\label{' + lab + '}' in m.group(0):
            return hashlib.sha256(m.group(0).encode()).hexdigest()[:12]
    return None


# Layout lengths (not values) removed with an approved layout change: (file, Counter, reason).
# Applied only to numbers *missing* after the edit; every other difference still fails.
APPROVED_REMOVED_LENGTHS = [
    ('main_ijprai_rewritten.tex', Counter({'10': 4, '1.15': 3, '0': 6, '3.7': 3, '14': 2}),
     'layout round 5: manual biography minipages replaced by the class \\biophoto macro '
     '(\\vspace*{10pt}, \\baselineskip=10pt x3, 1.15in x3, \\vspace{0pt} x6, 3.7in x3, \\vspace*{14pt} x2)'),
    ('sections_rewritten/04_proposed_methodology.tex', Counter({'1': 1}),
     'round 12 Step 2, author-approved 2026-11-15: Section 4.3 rewritten as prose; the bold item title '
     '"Training Schedule (1-Stage to Staged AdamW)" became "The baseline trains in a single stage". '
     'The C1-C7 labels are not counted as numbers by verify.numbers'),
]

ok = True
num_report, tab_report, frozen_report = [], [], []
for f in FILES:
    old, new = git_show(f), open(os.path.join(M, f), encoding='utf-8').read()
    if not old:
        continue
    bo, bn = body(old, f), body(new, f)
    # numbers outside tables
    strip_tab = lambda s: re.sub(r'\\begin\{tabular.*?\\end\{tabular[x*]?\}', ' ', s, flags=re.S)
    no, nn = numbers(strip_tab(bo)), numbers(strip_tab(bn))
    for ef, ec, why in APPROVED_REMOVED_LENGTHS:
        if ef == f and (no - nn) == ec and not (nn - no):
            num_report.append(f'{f}: approved removal of layout lengths only ({why})')
            nn = no
    if no != nn:
        ok = False
        num_report.append(f'{f}: +{dict(nn - no)} -{dict(no - nn)}')
    to, tn = tables(bo), tables(bn)
    for lab in to:
        if lab not in tn:
            ok = False; tab_report.append(f'{lab}: MISSING after edit'); continue
        same = apply_approved(lab, to[lab][0]) == tn[lab][0]
        if same and to[lab][0] != tn[lab][0]:
            tab_report.append(f'{lab}: approved cell change applied ({[c[1:3] for c in APPROVED_CELL_CHANGES if c[0] == lab]})')
        if not same:
            ok = False
        tab_report.append(f'{lab}: {len(to[lab][0])} rows, cells {"IDENTICAL" if same else "DIFFERENT"}')
        if not same:
            for a, b in zip(to[lab][0], tn[lab][0]):
                if a != b:
                    tab_report.append(f'    before {a}\n    after  {b}')
    for lab in FROZEN_LABELS:
        ho, hn = env_hash(bo, lab), env_hash(bn, lab)
        if ho:
            frozen_report.append(f'{lab}: {"byte-identical" if ho == hn else "CHANGED"}')
            if ho != hn:
                ok = False
print('Baseline commit:', BASE)
print('Running-text numbers:', 'identical in all files' if not num_report else '\n  ' + '\n  '.join(num_report))
print('Table cells:'); print('  ' + '\n  '.join(tab_report))
print('Frozen tables/figures (Tables 6-13, Figs 12-16):'); print('  ' + '\n  '.join(frozen_report))
print('RESULT:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
