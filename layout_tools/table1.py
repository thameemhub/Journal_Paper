import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
s = io.open(p, encoding='utf-8', newline='').read()
R = [
    ('\\tablefontsize\n\\setlength{\\tabcolsep}{1.8pt}\n\\begin{tabular}{p{16pt} p{44pt} p{44pt} C{48pt} C{44pt} p{120pt}}\n',
     '\\tablesetupA\n\\begin{tabularboxA}\n\\begin{tabularx}{\\linewidth}{l l l c c >{\\raggedright\\arraybackslash}X}\n'),
    ('\\bottomrule\n\\end{tabular}\n\\tablenote{Layer specifications of the decoupled RoI head architecture.}',
     '\\bottomrule\n\\end{tabularx}\n\\end{tabularboxA}\n\\tablenoteA{Layer specifications of the decoupled RoI head architecture.}'),
]
nl = '\r\n' if '\r\n' in s else '\n'
for a, b in R:
    a, b = a.replace('\n', nl), b.replace('\n', nl)
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
