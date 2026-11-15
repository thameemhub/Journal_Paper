"""Round 14: list AI-writing tells (humanizer patterns) in the prose of a manuscript copy. Read-only.
Skips equations, tables, algorithms, the protected result figures, and 13_declarations.tex.
Usage: python r14_tell_scan.py <manuscript_dir>"""
import glob, os, re, sys

W = (r"\b(crucial(ly)?|furthermore|moreover|notably|additionally|pivotal|seamless(ly)?|leverag\w*|underscor\w*|showcas\w*|"
     r"delve\w*|intricate|landscape|meticulous\w*|testament|enhanc\w*|bolster\w*|garner\w*|vibrant|valuable|groundbreaking|"
     r"paramount|holistic|robust(ly|ness)?|ensur\w*|harmoniz\w*|synerg\w*|effectively|significantly|substantial(ly)?|key)\b"
     r"|not (just|only|merely)\b|---|\u2014|in essence|at its core|serves as|stands as|plays a (key|crucial|vital) role")
FROZEN = ['tab:main_comparison', 'tab:kshot_progression', 'tab:per_class_metrics', 'tab:per_seed_extreme', 'tab:cross_dataset_transfer',
          'tab:ablation_matrix', 'tab:confusion_matrices', 'tab:speed_benchmark', 'fig:kshot_progression', 'fig:fnr_ablation',
          'fig:confusion_plots', 'fig:qualitative_shaded', 'fig:qualitative_overlay']
tot = 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'sections_rewritten', '*.tex'))):
    if '13_declarations' in f:
        continue
    s = open(f, encoding='utf-8').read()
    spans = [m.span() for m in re.finditer(r'\\begin\{(table\*?|equation\*?|align\*?|algorithm|algorithmic|tabular\*?)\}.*?\\end\{\1\}', s, re.S)]
    for m in re.finditer(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}', s, re.S):
        if any('\\label{%s}' % l in m.group(0) for l in FROZEN):
            spans.append(m.span())
    for m in re.finditer(W, s, re.I):
        if any(a <= m.start() < b for a, b in spans):
            continue
        ln = s.count('\n', 0, m.start()) + 1
        tot += 1
        print('%s:%d [%s] %s' % (os.path.basename(f)[:14], ln, m.group(0), ' '.join(s[max(0, m.start() - 70):m.end() + 60].split())))
print('TOTAL', tot)
