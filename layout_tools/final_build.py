"""Build Journal_Final_Version_paper (copy of manuscript_r15_DRAFT) with pdfLaTeX and Tectonic, run integrity,
text-layer (hidden-text / replaced-character flags) and leftover checks. Writes Journal_Final_Version_paper.pdf."""
import glob, os, re, shutil, subprocess, sys
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'Journal_Final_Version_paper')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'], PYTHONIOENCODING='utf-8')
REF = os.path.join(ROOT, r'manuscript_r15_DRAFT\main_ijprai_rewritten_pdflatex_r15_DRAFT_2026-11-15.pdf')
out = []
# pdfLaTeX build in a scratch copy of the folder (keeps the folder clean)
T = os.path.join(ROOT, r'working\final_build')
if os.path.isdir(T):
    shutil.rmtree(T)
shutil.copytree(M, T, ignore=shutil.ignore_patterns('.git', 'build_rewritten', 'old', 'renders*', 'rendered_pages'))
run = lambda *a: subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=T, env=env, capture_output=True, text=True, errors='replace')
run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex'); run('bibtex', 'main_ijprai_rewritten')
for _ in range(3):
    r = run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
log = open(os.path.join(T, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
PDF = os.path.join(M, 'Journal_Final_Version_paper.pdf')
shutil.copy2(os.path.join(T, 'main_ijprai_rewritten.pdf'), PDF)
out.append('pdfLaTeX: exit %d | pages %d | errors %d | undefined %d' % (r.returncode, len(fitz.open(PDF)), len(re.findall(r'^!', log, re.M)),
           len(re.findall(r'(Reference|Citation) .* undefined', log))))
# text identical to the r15 draft (no prose or value change)
same = [p.get_text() for p in fitz.open(PDF)] == [p.get_text() for p in fitz.open(REF)]
out.append('text identical to r15 draft PDF: %s' % same)
# Tectonic
r = subprocess.run([os.path.join(ROOT, r'working\tectonic_bin\tectonic.exe'), '-X', 'compile', '--keep-logs', '--outdir', 'build_rewritten', 'main_ijprai_rewritten.tex'],
                   cwd=M, capture_output=True, text=True, timeout=580)
tl = open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
out.append('tectonic: exit %d | pages %d | errors %d | undefined %d' % (r.returncode, len(fitz.open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.pdf'))),
           len(re.findall(r'^!', tl, re.M)), len(re.findall(r'(Reference|Citation) .* undefined', tl))))
# integrity
ic = open(os.path.join(ROOT, r'working\r14chk\integrity_copy.py'), encoding='utf-8').read().replace('manuscript_r14_DRAFT', 'Journal_Final_Version_paper')
icp = os.path.join(ROOT, r'working\final_integrity.py'); open(icp, 'w', encoding='utf-8').write(ic)
r = subprocess.run([sys.executable, icp], capture_output=True, text=True, cwd=ROOT, env=env)
out.append('integrity: exit %d | %s' % (r.returncode, (r.stdout + r.stderr).strip().splitlines()[-1]))
# text layer (similarity-checker flags: hidden text, replaced characters)
r = subprocess.run([sys.executable, os.path.join(ROOT, r'layout_tools\r13_textlayer_scan.py'), REF, PDF], capture_output=True, text=True, env=env)
open(os.path.join(M, 'textlayer_scan.txt'), 'w', encoding='utf-8').write(r.stdout + r.stderr)
out += [l.strip() for l in r.stdout.splitlines() if re.match(r'\s+(white|invisible|transparent|under 3 pt|off page|replacement|private use|tab or control|command fragment|non-ASCII)', l)]
# leftovers
t = re.sub(r'C2\s+through\s+C5|C1\u2013C5', '', ''.join(p.get_text() for p in fitz.open(PDF)))
out.append('leftover C1-C7 / \\todo / extit / TODO in PDF: %s' % (re.findall(r'\bC[1-7]\b|\\todo|extit|TODO', t) or 'none'))
print('\n'.join(out))
open(os.path.join(M, 'BUILD_CHECKS.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
