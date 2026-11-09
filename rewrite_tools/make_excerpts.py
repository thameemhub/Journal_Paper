import io
M = 'C:\\Journal_Paper\\manuscript\\'


def line(path, n):
    return io.open(M + path, encoding='utf-8').read().split('\n')[n - 1].strip()


parts = [('Abstract', 'main_ijprai.tex', 'main_ijprai_rewritten.tex', [112]),
         ('Introduction, first paragraph', 'sections/01_introduction.tex', 'sections_rewritten/01_introduction.tex', [4]),
         ('Results, overall comparison (Section 7.1)', 'sections/07_results_comparative_analysis.tex', 'sections_rewritten/07_results_comparative_analysis.tex', [40, 42]),
         ('Conclusion', 'sections/12_conclusion.tex', 'sections_rewritten/12_conclusion.tex', [4, 6, 8])]
out = ['# Before/after excerpts', '',
       'LaTeX source as it appears in the original (`manuscript/sections/`, `main_ijprai.tex`) and in the working copy (`manuscript/sections_rewritten/`, `main_ijprai_rewritten.tex`).',
       'Sentences that describe the triplet loss are frozen (author decision OT1), so they appear unchanged in both versions.', '']
for title, a, b, ns in parts:
    out += [f'## {title}', '', '**Before**', '']
    out += ['> ' + line(a, n) + '\n>' for n in ns]
    out += ['', '**After**', '']
    out += ['> ' + line(b, n) + '\n>' for n in ns]
    out += ['']
io.open(r'C:\Journal_Paper\before_after_excerpts.md', 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
