"""Build, check errors/undefined refs/numbering, render the page of a label, run the integrity script.
Usage: python build_check.py <label> <tag> [round_dir]"""
import subprocess, re, sys, os, fitz
label, tag = sys.argv[1], sys.argv[2]
R = sys.argv[3] if len(sys.argv) > 3 else r'C:\Journal_Paper\layout_rounds\round2_tables_2026-11-09'
M = r'C:\Journal_Paper\manuscript'
B = os.path.join(M, 'build_rewritten')
r = subprocess.run([r'C:\Journal_Paper\working\tectonic_bin\tectonic.exe', '-X', 'compile', '--keep-logs', '--keep-intermediates',
                    '--outdir', 'build_rewritten', 'main_ijprai_rewritten.tex'], cwd=M, capture_output=True, text=True, timeout=580)
print('build exit', r.returncode)
for l in (r.stdout + r.stderr).splitlines():
    if l.startswith('error') or l.startswith('! '):
        print('  ', l)
log = open(os.path.join(B, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
print(re.search(r'Output written.*', log).group(0))
print('undefined refs/cites:', len(re.findall(r'(Reference|Citation) .* undefined', log)))
aux = open(os.path.join(B, 'main_ijprai_rewritten.aux'), encoding='utf-8', errors='replace').read()
cur = sorted(set(f'newlabel{{{a} = {b}' for a, b in re.findall(r'\\newlabel\{((?:fig|tab|eq|alg|sec|subsec)[^}]*)\}\{\{([^}]*)\}', aux)))
base = sorted(set(l.strip().rstrip('}') for l in open(r'C:\Journal_Paper\rewrite_tools\baseline_labels.txt', encoding='utf-8') if l.strip()))
cur = sorted(set(c.rstrip('}') for c in cur))
print('numbering', 'unchanged' if cur == base else 'CHANGED: ' + str(set(cur) ^ set(base)))
page = int(re.search(r'\\newlabel\{' + re.escape(label) + r'\}\{\{[^}]*\}\{(\d+)\}', aux).group(1))
d = fitz.open(os.path.join(B, 'main_ijprai_rewritten.pdf'))
os.makedirs(os.path.join(R, 'png'), exist_ok=True)
out = os.path.join(R, 'png', f'{tag}_after_p{page:02d}.png')
d[page - 1].get_pixmap(dpi=120).save(out)
print(label, 'on page', page, '| pages', d.page_count, '|', out)
ir = subprocess.run([sys.executable, r'C:\Journal_Paper\layout_tools\layout_integrity.py'], capture_output=True, text=True)
open(os.path.join(R, f'integrity_after_{tag}.txt'), 'w', encoding='utf-8').write(ir.stdout)
for l in ir.stdout.splitlines():
    if re.search(r'RESULT|Running-text|DIFFERENT|CHANGED|MISSING', l):
        print(l)
