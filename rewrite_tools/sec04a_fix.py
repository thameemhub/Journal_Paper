import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
s = io.open(p, encoding='utf-8', newline='').read()
for a, b in [('\nThe seven changes are:\n', '\nThe seven changes in Fig.~\\ref{fig:change_map} are:\n'),
             ('baseline\\textquoteright s', "baseline's")]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
