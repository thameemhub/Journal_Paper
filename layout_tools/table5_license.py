"""Approved text fix (author, 2026-11-09): Table 5 header 'Licence' -> 'License'. Touches only that header cell."""
import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\05_dataset_experimental_design.tex'
s = io.open(p, encoding='utf-8', newline='').read()
a = r'& \tableheaderfont Images & \tableheaderfont Licence \\'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, a.replace('Licence', 'License'))
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('License fixed')
