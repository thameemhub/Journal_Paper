"""Fig. 17: move 'Defect Confirmed' off the dashed container edge, above the top routing segment
between the two containers (same words, set on two lines)."""
import io
p = r'C:\Journal_Paper\manuscript\figures\src\fig6_deployment_pipeline.tex'
s = io.open(p, encoding='utf-8', newline='').read()
a = r'node[pos=0.25, fill=white, inner sep=1.5pt, font=\fontsize{8.9}{10.1}\selectfont\bfseries, text=cLossDraw] {Defect Confirmed} (plc.west);'
b = r'node[pos=0.75, above=1pt, align=center, inner sep=1pt, font=\fontsize{8.9}{10.1}\selectfont\bfseries, text=cLossDraw] {Defect\\Confirmed} (plc.west);'
assert s.count(a) == 1, s.count(a)
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
print('ok')
