"""Replace the column spec of the tabular inside tabularboxA for one table label (cells untouched).
Usage: python set_spec.py <label> "<new spec>" """
import io, re, sys
label, newspec = sys.argv[1], sys.argv[2]
for fn in ['04_proposed_methodology.tex', '05_dataset_experimental_design.tex']:
    p = r'C:\Journal_Paper\manuscript\sections_rewritten\\' + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    m = [x for x in re.finditer(r'\\begin\{table\}.*?\\end\{table\}', s, re.S) if '\\label{' + label + '}' in x.group(0)]
    if not m:
        continue
    blk = m[0].group(0)
    new, n = re.subn(r'(\\begin\{tabularboxA\}\s*\\begin\{tabular\})\{(?:[^{}]|\{[^{}]*\})*\}', lambda mm: mm.group(1) + '{' + newspec + '}', blk)
    assert n == 1
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(blk, new))
    print('ok', label, newspec)
