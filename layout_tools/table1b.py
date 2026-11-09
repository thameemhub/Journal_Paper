import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
s = io.open(p, encoding='utf-8', newline='').read()
R = [(r'\begin{tabularx}{\linewidth}{l l l c c >{\raggedright\arraybackslash}X}', r'\begin{tabular}{l l l c c P{76pt}}'),
     (r'\end{tabularx}', r'\end{tabular}')]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
