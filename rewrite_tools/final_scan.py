import sys, os, re, io
sys.path.insert(0, os.path.dirname(__file__))
from section_stats import stats, plain, BANNED
from prose import prose_lines
M = r'C:\Journal_Paper\manuscript'
F = sorted(f for f in os.listdir(os.path.join(M, 'sections')) if f.endswith('.tex') and not f.startswith('13'))
tot = [0, 0]; rows = []
for f in F:
    a = stats(os.path.join(M, 'sections', f)); b = stats(os.path.join(M, 'sections_rewritten', f))
    tot[0] += a['words']; tot[1] += b['words']
    rows.append(f"| {f[:2]} | {a['words']} | {b['words']} | {100*(b['words']-a['words'])/a['words']:+.1f}% | {a['over35']} -> {b['over35']} | {a['banned']} -> {b['banned']} | {a['emdash']} -> {b['emdash']} | {a['caption_words']} -> {b['caption_words']} |")
print('| Sec | Words before | after | change | >35w | banned | em-dash | caption words |')
print('|---|---|---|---|---|---|---|---|')
print('\n'.join(rows))
print(f'| ALL | {tot[0]} | {tot[1]} | {100*(tot[1]-tot[0])/tot[0]:+.1f}% | | | | |')
# terminology scan over rewritten prose
TERMS = {'pristine': r'\bpristine\b', 'Seed 0 (no tilde)': r'Seed [0-2]\b', 'FNR_def in prose': r'\\mathrm\{FNR\}_\{\\mathrm\{def\}\}',
         'novel mAP / novel accuracy': r'novel (\$\\mathrm\{mAP|accuracy|category mean)', 'Figure~ref mid-sentence': r'[a-z,(] Figure~\\ref',
         'British spelling': r'\b(licence|formalis\w*|catalogu\w*|behaviour|colour)\b', 'em dash ---': r'---',
         'delineates/depicts/illustrates': r'\b(delineat\w*|depicts|illustrates)\b'}
print('\n## Terminology / pattern residue (rewritten, prose only; tables and captions excluded)')
for name, pat in TERMS.items():
    hits = []
    for f in F:
        for i, s in prose_lines(os.path.join(M, 'sections_rewritten', f), 1):
            if '\\caption' in s or '\\tablenote' in s:
                continue
            for m in re.finditer(pat, s):
                hits.append(f'{f[:2]}:L{i}')
    print(f'- {name}: {len(hits)} {sorted(set(hits))[:20]}')
