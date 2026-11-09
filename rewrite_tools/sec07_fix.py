import io, re, sys
sys.path.insert(0, r'C:\Journal_Paper\rewrite_tools')
from verify import numbers
p = r'C:\Journal_Paper\manuscript\sections_rewritten\07_results_comparative_analysis.tex'
s = io.open(p, encoding='utf-8', newline='').read()
R = [(r'With target-domain few-shot adaptation ($K=10$), Extreme R-CNN reaches $n\mathrm{AP}_{50}$ above $0.82$ on all four external benchmarks (Table~\ref{tab:cross_dataset_transfer}). The highest values are on',
      r'With target-domain few-shot adaptation ($K=10$), the highest $n\mathrm{AP}_{50}$ values in Table~\ref{tab:cross_dataset_transfer} are on'),
     (r'For line screening, the defect-level false negative rate matters most. Extreme R-CNN has the lowest',
      r'From a manufacturing perspective, Extreme R-CNN also has the lowest'),
     (r'(Students $t$', r"(Student's $t$")]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
# per-line number diff vs original
o = io.open(r'C:\Journal_Paper\manuscript\sections\07_results_comparative_analysis.tex', encoding='utf-8').read().split('\n')
r = s.split('\n')
for i, (a, b) in enumerate(zip(o, r), 1):
    if a != b:
        na, nb = numbers(a), numbers(b)
        if na != nb:
            print(i, '+', dict(nb - na), '-', dict(na - nb))
