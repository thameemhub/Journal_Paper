"""Audit-only diagnostic: build a temporary copy of the manuscript with overfull/underfull reporting
re-enabled (the ws-ijprai class sets \\sloppy, i.e. \\hfuzz=\\maxdimen, globally), parse the log, delete the copy.
The manuscript and class files are not modified."""
import io, os, re, subprocess, sys
M = r'C:\Journal_Paper\manuscript'
OUT = r'C:\Journal_Paper\layout_png\diag_build'
os.makedirs(OUT, exist_ok=True)
src = io.open(os.path.join(M, sys.argv[1] if len(sys.argv) > 1 else 'main_ijprai_rewritten.tex'), encoding='utf-8', newline='').read()
assert src.count('\\begin{document}') == 1
diag = src.replace('\\begin{document}', '\\begin{document}\\hfuzz=0.5pt\\hbadness=10000\\tolerance=9999\\vfuzz=0.5pt', 1)
tmp = os.path.join(M, '_diag_overfull.tex')
io.open(tmp, 'w', encoding='utf-8', newline='').write(diag)
try:
    r = subprocess.run([r'C:\Journal_Paper\working\tectonic_bin\tectonic.exe', '-X', 'compile', '--keep-logs', '--outdir', OUT, '_diag_overfull.tex'],
                       cwd=M, capture_output=True, text=True, timeout=580)
    print('exit', r.returncode)
finally:
    os.remove(tmp)
log = io.open(os.path.join(OUT, '_diag_overfull.log'), encoding='utf-8', errors='replace').read()
# Attribute each box message to the innermost open .tex file
stack, rows = [], []
for m in re.finditer(r'\(([^\s()]+\.tex)|\)|((Overfull|Underfull) \\([hv])box \(([^)]*)\)[^\n]*)', log):
    if m.group(1):
        stack.append(m.group(1))
    elif m.group(0) == ')':
        if stack:
            stack.pop()
    else:
        line = re.search(r'lines? (\d+)', m.group(2))
        rows.append((stack[-1].split('/')[-1] if stack else '?', m.group(3), m.group(4), m.group(5), line.group(1) if line else '-'))
from collections import Counter
print('Overfull:', sum(r[1] == 'Overfull' for r in rows), ' Underfull:', sum(r[1] == 'Underfull' for r in rows))
for r in rows:
    print(' | '.join(r))
