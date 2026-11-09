"""Convert one of Tables 1-5 to the tablestyleA layout: \\tablesetupA, tabularboxA wrapper, new column spec,
\\tablenoteA. Cell contents are not touched. Usage: python apply_tableA.py <label> "<new spec>" """
import io, re, sys
label, newspec = sys.argv[1], sys.argv[2]
FILES = {'tab:dataset_counts': '05_dataset_experimental_design.tex', 'tab:box_scale_stats': '05_dataset_experimental_design.tex',
         'tab:related_datasets': '05_dataset_experimental_design.tex', 'tab:cross_dataset_specs': '05_dataset_experimental_design.tex'}
p = r'C:\Journal_Paper\manuscript\sections_rewritten\\' + FILES[label]
s = io.open(p, encoding='utf-8', newline='').read()
m = [x for x in re.finditer(r'\\begin\{table\}.*?\\end\{table\}', s, re.S) if '\\label{' + label + '}' in x.group(0)]
assert len(m) == 1
blk = m[0].group(0)
new = blk
new, n1 = re.subn(r'\\tablefontsize\s*\r?\n\\setlength\{\\tabcolsep\}\{[0-9.]+pt\}\s*\r?\n\\begin\{tabular\}\{(?:[^{}]|\{[^{}]*\})*\}',
                  lambda _: '\\tablesetupA\n\\begin{tabularboxA}\n\\begin{tabular}{' + newspec + '}', new)
new, n2 = re.subn(r'\\end\{tabular\}\s*\r?\n\\tablenote\{', lambda _: '\\end{tabular}\n\\end{tabularboxA}\n\\tablenoteA{', new)
assert n1 == 1 and n2 == 1, (n1, n2)
if '\r\n' in s:
    new = re.sub(r'(?<!\r)\n', '\r\n', new)
s = s.replace(blk, new)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', label)
