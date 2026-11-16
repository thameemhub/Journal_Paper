"""Round 19 item 1 (font fix). Builds manuscript_r20_DRAFT (copy of manuscript_r17_DRAFT + \\ttdefault{lmtt}) with
pdfLaTeX and Tectonic, runs integrity, text-layer scan, leftover check, font audit (Type 3) and a page-by-page
comparison against the current paper PDF. Writes into layout_rounds/round20_DRAFT."""
import os, re, shutil, subprocess, sys
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r20_DRAFT')
OUT = os.path.join(ROOT, r'layout_rounds\round20_DRAFT')
os.makedirs(OUT, exist_ok=True)
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'], PYTHONIOENCODING='utf-8')
REF = os.path.join(ROOT, r'manuscript_r19_DRAFT\main_ijprai_rewritten_pdflatex_r19_DRAFT_2026-11-16.pdf')
PDF = os.path.join(M, 'main_ijprai_rewritten_pdflatex_r20_DRAFT_2026-11-16.pdf')
out = []

# pdfLaTeX in a scratch copy
T = os.path.join(ROOT, r'working\r20_build')
if os.path.isdir(T):
    shutil.rmtree(T)
shutil.copytree(M, T, ignore=shutil.ignore_patterns('.git', 'build_rewritten', 'old', 'renders*', 'rendered_pages'))
run = lambda *a: subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=T, env=env, capture_output=True, text=True, errors='replace')
run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex'); run('bibtex', 'main_ijprai_rewritten')
for _ in range(3):
    r = run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
log = open(os.path.join(T, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
shutil.copy2(os.path.join(T, 'main_ijprai_rewritten.pdf'), PDF)
out.append('pdfLaTeX: exit %d | pages %d | errors %d | undefined %d | font warnings %d' % (
    r.returncode, len(fitz.open(PDF)), len(re.findall(r'^!', log, re.M)),
    len(re.findall(r'(Reference|Citation) .* undefined', log)), len(re.findall(r'LaTeX Font Warning', log))))

# Tectonic
r = subprocess.run([os.path.join(ROOT, r'working\tectonic_bin\tectonic.exe'), '-X', 'compile', '--keep-logs', '--outdir', 'build_rewritten',
                    'main_ijprai_rewritten.tex'], cwd=M, capture_output=True, text=True, timeout=580)
TPDF = os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.pdf')
tl = open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
out.append('tectonic: exit %d | pages %d | errors %d | undefined %d | font warnings %d' % (
    r.returncode, len(fitz.open(TPDF)), len(re.findall(r'^!', tl, re.M)),
    len(re.findall(r'(Reference|Citation) .* undefined', tl)), len(re.findall(r'LaTeX Font Warning', tl))))


# font audit
def fonts(p):
    seen = {}
    for i, pg in enumerate(fitz.open(p)):
        for f in pg.get_fonts():
            seen.setdefault((f[3], f[2]), set()).add(i + 1)       # (basefont, type) -> pages
    return seen


for name, p in (('before (Journal_Final_Version_paper.pdf)', REF), ('after pdfLaTeX r20', PDF), ('after Tectonic r20', TPDF)):
    fs = fonts(p)
    t3 = {k: v for k, v in fs.items() if k[1] == 'Type3'}
    tt = sorted({k[0] for k in fs if 'lmtt' in k[0].lower() or 'mono' in k[0].lower() or 'tt' in k[0].lower().split('+')[-1][:3]})
    out.append('fonts %s: %d fonts, Type 3: %s | typewriter: %s' % (
        name, len(fs), '; '.join('%s p.%s' % (k[0], ','.join(map(str, sorted(v)))) for k, v in t3.items()) or 'none', ', '.join(tt) or '-'))

# text and layout against the current paper
a, b = fitz.open(REF), fitz.open(PDF)
out.append('pages before/after: %d / %d' % (len(a), len(b)))
out.append('extracted text identical to r19 draft: %s' % ([p.get_text() for p in a] == [p.get_text() for p in b]))
moved = []
for i in range(min(len(a), len(b))):
    wa = [(round(w[0], 1), round(w[1], 1), w[4]) for w in a[i].get_text('words')]
    wb = [(round(w[0], 1), round(w[1], 1), w[4]) for w in b[i].get_text('words')]
    if wa != wb:
        moved.append(i + 1)
out.append('pages where any word moved (0.1 pt): %s' % (moved or 'none'))

# integrity (adapted for round 20)
r = subprocess.run([sys.executable, os.path.join(ROOT, r'layout_tools\r20_integrity.py')], capture_output=True, text=True, cwd=ROOT, env=env)
open(os.path.join(OUT, 'INTEGRITY_DRAFT.txt'), 'w', encoding='utf-8').write(r.stdout + r.stderr)
out.append('integrity: exit %d | %s' % (r.returncode, ' / '.join((r.stdout + r.stderr).strip().splitlines())))

# numbering of figures, tables, equations, sections against r19 (from the .aux)
def labels(aux):
    return dict(re.findall(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', open(aux, encoding='utf-8', errors='replace').read()))
la = labels(os.path.join(ROOT, r'working\r19_build\main_ijprai_rewritten.aux')); lb = labels(os.path.join(T, 'main_ijprai_rewritten.aux'))
chg = {k: (la.get(k), lb.get(k)) for k in set(la) | set(lb) if la.get(k) != lb.get(k)}
out.append('label numbers changed vs r19 (%d labels): %s' % (len(la), chg or 'none'))

# text layer, both PDFs
for nm, pp in (('pdfLaTeX', PDF), ('Tectonic', TPDF)):
    r = subprocess.run([sys.executable, os.path.join(ROOT, r'layout_tools\r13_textlayer_scan.py'), REF, pp], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    open(os.path.join(OUT, 'textlayer_scan_%s_DRAFT.txt' % nm), 'w', encoding='utf-8').write(r.stdout + r.stderr)
    out += ['textlayer %s: %s' % (nm, l.strip()) for l in r.stdout.splitlines() if re.match(r'\s+(white|invisible|transparent|under 3 pt|off page|replacement|private use|tab or control|command fragment)', l)]

# leftovers
t = re.sub(r'C2\s+through\s+C5|C1\u2013C5', '', ''.join(p.get_text() for p in b))
out.append('leftover C1-C7 / \\todo / extit / TODO in PDF: %s' % (re.findall(r'\bC[1-7]\b|\\todo|extit|TODO', t) or 'none'))

print('\n'.join(out))
open(os.path.join(OUT, 'BUILD_CHECKS_DRAFT.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
