"""Round 9: assemble the Overleaf upload folder from the manuscript, test-compile a copy of it with pdfLaTeX,
and write the file list. The manuscript itself is only read.
Usage: python make_overleaf_folder.py <out_dir> <list.md>"""
import glob, hashlib, os, re, shutil, subprocess, sys

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r29_DRAFT')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
OUT, LIST = sys.argv[1], sys.argv[2]
assert not os.path.exists(OUT), 'output folder already exists; choose a new name'

main = open(os.path.join(M, 'main_ijprai_rewritten.tex'), encoding='utf-8').read()
files = [('main_ijprai_rewritten.tex', 'main file'), ('ws-ijprai.cls', 'journal class (official, unchanged)'),
         ('ws-ijprai.bst', 'journal bibliography style (official, unchanged)'), ('references.bib', 'bibliography'),
         ('cmex-tounicode.tex', 'text-layer mapping for large operators (pdfLaTeX)')]
for a in re.findall(r'^[^%\n]*\\input\{((?:sections_rewritten|figures)/[^}]+)\}', main, re.M):
    files.append((a if a.endswith('.tex') else a + '.tex', 'section' if a.startswith('sections') else 'style file read by the main file'))
gfx = set()
for f in [os.path.join(M, 'main_ijprai_rewritten.tex')] + glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'(?m)(?<!\\)%.*$', '', s)
    gfx |= set(re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', s))
for g in sorted(gfx):
    note = 'figure'
    if 'fig_supp4a' in g or 'fig_supp4b' in g:
        note = 'figure (Fig. 4, rebuilt with pdfLaTeX on 2026-11-15)'
    files.append((g, note))
for p in re.findall(r'\\biophoto\{([^}]+)\}', main):
    files.append(('main_ijprai_rewritten/' + p, 'author photo (grayscale, 1.0 x 1.3 in)'))
SRC_OF = {}
for p in re.findall(r'\\biophoto\{([^}]+)\}', main):
    # Overleaf names the compile job "output", and the class reads the photos from <job name>/
    files.append(('output/' + p, 'copy of the author photo, read when the job is named "output" (Overleaf)'))
    SRC_OF['output/' + p] = 'main_ijprai_rewritten/' + p

os.makedirs(OUT)
rows = []
for rel, note in files:
    src = os.path.join(M, SRC_OF.get(rel, rel).replace('/', os.sep))
    assert os.path.isfile(src), 'missing: ' + rel
    dst = os.path.join(OUT, rel.replace('/', os.sep))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    rows.append((rel, os.path.getsize(src), hashlib.sha256(open(src, 'rb').read()).hexdigest()[:12], note))

# test compile in a copy
T = os.path.join(ROOT, r'working\overleaf_test')
if os.path.isdir(T):
    shutil.rmtree(T)
shutil.copytree(OUT, T)
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
run = lambda *a: subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=T, env=env, capture_output=True, text=True, errors='replace')
run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
run('bibtex', 'main_ijprai_rewritten')
for _ in range(3):
    r = run('pdflatex', '-recorder', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
log = open(os.path.join(T, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
res = 'exit %d | errors %d | undefined references or citations %d | missing files %d | %s' % (
    r.returncode, len(re.findall(r'^!', log, re.M)), len(re.findall(r'(Reference|Citation) .* undefined', log)),
    len(re.findall(r'File `[^\']+\' not found', log)), (re.search(r'Output written.*', log) or [''])[0] if re.search(r'Output written.*', log) else 'NO OUTPUT')
print(res)
# second test compile under Overleaf's job name
T2 = T + '_jobname_output'
if os.path.isdir(T2):
    shutil.rmtree(T2)
shutil.copytree(OUT, T2)
run2 = lambda *a: subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=T2, env=env, capture_output=True, text=True, errors='replace')
run2('pdflatex', '-interaction=nonstopmode', '-jobname=output', 'main_ijprai_rewritten.tex')
run2('bibtex', 'output')
for _ in range(3):
    r2 = run2('pdflatex', '-interaction=nonstopmode', '-jobname=output', 'main_ijprai_rewritten.tex')
log2 = open(os.path.join(T2, 'output.log'), encoding='utf-8', errors='replace').read()
res2 = 'exit %d | errors %d | undefined references or citations %d | missing files %d | %s' % (
    r2.returncode, len(re.findall(r'^!', log2, re.M)), len(re.findall(r'(Reference|Citation) .* undefined', log2)),
    len(re.findall(r'File `[^\']+\' not found', log2)), (re.search(r'Output written.*', log2) or ['NO OUTPUT'])[0])
print('job name output:', res2)
# which uploaded files were actually read
fls = open(os.path.join(T, 'main_ijprai_rewritten.fls'), encoding='utf-8', errors='replace').read()
read = {os.path.normpath(x).replace('\\', '/').lstrip('./') for x in re.findall(r'^INPUT (.+)$', fls, re.M)}
unread = [rel for rel, *_ in rows if not any(x.endswith(rel) for x in read) and not rel.endswith(('.bst', '.bib')) and not rel.startswith('output/')]
print('uploaded files not read by the compile:', unread)

groups = [('Top level', lambda r: '/' not in r), ('sections_rewritten/', lambda r: r.startswith('sections_rewritten/')),
          ('figures/src/', lambda r: r.startswith('figures/src/')), ('figures/', lambda r: r.startswith('figures/') and not r.startswith('figures/src/')),
          ('main_ijprai_rewritten/', lambda r: r.startswith('main_ijprai_rewritten/')),
          ('output/ (needed on Overleaf)', lambda r: r.startswith('output/'))]
with open(LIST, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Overleaf upload list\n\nDate: 2026-11-18. Folder: `%s` (%d files, %.1f MB).\n\n' % (OUT, len(rows), sum(r[1] for r in rows) / 1e6))
    f.write('Upload the folder as it is and keep the sub-folders. On Overleaf set the compiler to **pdfLaTeX** and the main document to `main_ijprai_rewritten.tex`.\n\n')
    f.write('**Test compile of this folder alone (pdfLaTeX, TeX Live 2026):** %s\n\n' % res)
    f.write('**Same test with the job name `output`, as on Overleaf:** %s\n\n' % res2)
    f.write('The journal class reads the biography photos from a folder named after the compile job. Overleaf names the job `output`, '
            'so the three photos are in the folder twice: in `main_ijprai_rewritten/` and in `output/`.\n\n')
    for title, pred in groups:
        sel = [r for r in rows if pred(r[0])]
        f.write('## %s (%d)\n\n| File | Bytes | SHA-256 (first 12) | What it is |\n|---|---|---|---|\n' % (title, len(sel)))
        for rel, size, h, note in sel:
            f.write('| `%s` | %d | `%s` | %s |\n' % (rel, size, h, note))
        f.write('\n')
print('files: %d, bytes: %d' % (len(rows), sum(r[1] for r in rows)))
