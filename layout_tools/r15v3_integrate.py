"""Round 15: integrate restyled figures (figref.tex) into the copy manuscript_r15_DRAFT and run the checks.
Usage: python r15_integrate.py <name> [<name> ...]     (first run also creates the copy from manuscript_r14_DRAFT)
For each name: archive old source/PDF of the copy (SHA-256 in figures/architecture_v2/ARCHIVE_LOG.md), copy the
reviewed source from figures/architecture_v2/<name>_DRAFT.tex, build it in the copy with pdfLaTeX, and check
that its words equal the old figure's words (content frozen). Then: Tectonic build, Overleaf folder and pdfLaTeX
build, integrity script, text-layer scans, leftover search. The original manuscript\\ is never touched."""
import hashlib, os, re, shutil, subprocess, sys, glob
import fitz

ROOT = r'C:\Journal_Paper'
OLD = os.path.join(ROOT, 'manuscript_r14_DRAFT')
M = os.path.join(ROOT, 'manuscript_r15_DRAFT')
V = os.path.join(ROOT, r'figures\architecture_v3')   # architecture_v3 version of r15_integrate.py
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
ARCH = os.path.join(ROOT, r'archive_old\figures_before_r15')
LOG = os.path.join(V, 'ARCHIVE_LOG.md')
TAG = sys.argv[-1] if sys.argv[-1].startswith('--tag=') else '--tag=r15'
TAG = TAG.split('=', 1)[1]
names = [a for a in sys.argv[1:] if not a.startswith('--')]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
os.environ['PYTHONIOENCODING'] = 'utf-8'
fails = []


def log(rows):
    new = not os.path.exists(LOG)
    with open(LOG, 'a', encoding='utf-8', newline='\n') as f:
        if new:
            f.write('# Archive log, round 15 (DRAFT)\n\n| what | from | to | bytes | SHA-256 |\n|---|---|---|---|---|\n')
        for r in rows:
            f.write('| %s | `%s` | `%s` | %d | `%s` |\n' % r)


def archive(src, sub, what):
    dst = os.path.join(ARCH, sub, os.path.basename(src))
    k = 2
    while os.path.exists(dst):   # a figure archived before (re-integration): keep both, never overwrite
        dst = os.path.join(ARCH, sub, '%s_v%d%s' % (os.path.splitext(os.path.basename(src))[0], k, os.path.splitext(src)[1])); k += 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    h, n = sha(src), os.path.getsize(src)
    shutil.copy2(src, dst)
    assert sha(dst) == h
    log([(what, src, dst, n, h)])


if not os.path.isdir(M):
    shutil.copytree(OLD, M)
    # previous draft PDF and Overleaf folder -> archive (moved, hashes logged)
    for p in glob.glob(os.path.join(M, 'main_ijprai_rewritten_pdflatex_r14*_DRAFT_*.pdf')):
        os.remove(p)  # duplicate inside the new copy; the original is archived below
    src_pdf = os.path.join(OLD, 'main_ijprai_rewritten_pdflatex_r14c_DRAFT_2026-11-15.pdf')
    if os.path.exists(src_pdf):
        archive(src_pdf, 'pdf_builds', 'previous draft PDF (r14c)')
        os.remove(src_pdf)
    ol = os.path.join(ROOT, 'overleaf_upload_r14c_DRAFT')
    if os.path.isdir(ol):
        dst = os.path.join(ARCH, 'overleaf_upload_r14c_DRAFT')
        hs = {os.path.relpath(p, ol): sha(p) for p in glob.glob(ol + '/**/*', recursive=True) if os.path.isfile(p)}
        shutil.move(ol, dst)
        assert all(sha(os.path.join(dst, k)) == v for k, v in hs.items())
        log([('previous Overleaf folder (%d files, all hashes re-checked)' % len(hs), ol, dst, 0, hashlib.sha256(''.join(sorted(v for v in hs.values())).encode()).hexdigest())])
    shutil.copy2(os.path.join(V, 'figref.tex'), os.path.join(M, 'figures', 'src', 'figref.tex'))

SRC, FIG = os.path.join(M, 'figures', 'src'), os.path.join(M, 'figures')
shutil.copy2(os.path.join(V, 'figref.tex'), os.path.join(SRC, 'figref_v3.tex'))
words = lambda p: sorted(w[4] for w in fitz.open(p)[0].get_text('words'))
for n in names:
    old_src, old_pdf = os.path.join(SRC, n + '.tex'), os.path.join(FIG, n + '.pdf')
    before = words(old_pdf)
    archive(old_src, 'src', 'old source ' + n)
    archive(old_pdf, 'pdf', 'old PDF ' + n)
    shutil.copy2(os.path.join(V, n + '_DRAFT.tex'), old_src)
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-halt-on-error', n + '.tex'], cwd=SRC, env=env, capture_output=True, text=True, errors='replace')
    if r.returncode:
        fails.append('build ' + n)
        continue
    shutil.copy2(os.path.join(SRC, n + '.pdf'), old_pdf)
    same = words(old_pdf) == before
    print('figure %-34s built | words unchanged: %s' % (n, same))
    if not same:
        fails.append('words ' + n)

# Tectonic build
r = subprocess.run([os.path.join(ROOT, r'working\tectonic_bin\tectonic.exe'), '-X', 'compile', '--keep-logs', '--keep-intermediates',
                    '--outdir', 'build_rewritten', 'main_ijprai_rewritten.tex'], cwd=M, capture_output=True, text=True, timeout=580)
tlog = open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
tpdf = os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.pdf')
lab = lambda a: sorted(set(re.findall(r'\\newlabel\{((?:fig|tab|eq|alg|sec|subsec)[^}]*)\}\{\{([^}]*)\}\{([^}]*)\}', open(a, encoding='utf-8', errors='replace').read())))
same_labels = lab(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.aux')) == lab(os.path.join(OLD, 'build_rewritten', 'main_ijprai_rewritten.aux'))
print('tectonic: exit %d | pages %d | errors %d | undefined %d | labels and pages unchanged vs r14: %s' % (
    r.returncode, len(fitz.open(tpdf)), len(re.findall(r'^!', tlog, re.M)), len(re.findall(r'(Reference|Citation) .* undefined', tlog)), same_labels))
if r.returncode or not same_labels:
    fails.append('tectonic')

# Overleaf folder + pdfLaTeX build (script reads M from its own constant; patched copy)
mk = open(os.path.join(ROOT, r'working\r14chk\make_overleaf_copy.py'), encoding='utf-8').read().replace('manuscript_r14_DRAFT', 'manuscript_r15_DRAFT')
mkp = os.path.join(ROOT, r'working\r15chk\make_overleaf_copy.py')
os.makedirs(os.path.dirname(mkp), exist_ok=True)
open(mkp, 'w', encoding='utf-8').write(mk)
OL = os.path.join(ROOT, 'overleaf_upload_%s_DRAFT' % TAG)
if os.path.isdir(OL):
    dst = os.path.join(ARCH, 'superseded', os.path.basename(OL) + '_%d' % len(glob.glob(os.path.join(ARCH, 'superseded', '*'))))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.move(OL, dst)
    log([('superseded Overleaf folder', OL, dst, 0, '-')])
r = subprocess.run([sys.executable, mkp, OL, os.path.join(V, 'OVERLEAF_UPLOAD_LIST_%s_DRAFT.md' % TAG)], capture_output=True, text=True)
print(r.stdout.strip()[-600:])
ppdf_src = os.path.join(ROOT, r'working\overleaf_test\main_ijprai_rewritten.pdf')
PPDF = os.path.join(M, 'main_ijprai_rewritten_pdflatex_%s_DRAFT_2026-11-15.pdf' % TAG)
if os.path.exists(PPDF):
    archive(PPDF, 'pdf_builds', 'superseded draft PDF')
shutil.copy2(ppdf_src, PPDF)
print('pdfLaTeX PDF:', PPDF, '| pages', len(fitz.open(PPDF)))

# integrity on the copy
ic = open(os.path.join(ROOT, r'working\r14chk\integrity_copy.py'), encoding='utf-8').read().replace('manuscript_r14_DRAFT', 'manuscript_r15_DRAFT')
icp = os.path.join(ROOT, r'working\r15chk\integrity_copy.py')
open(icp, 'w', encoding='utf-8').write(ic)
r = subprocess.run([sys.executable, icp], capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
open(os.path.join(V, 'integrity_%s_DRAFT.txt' % TAG), 'w', encoding='utf-8').write(out)
print('integrity: exit %d | %s' % (r.returncode, out.splitlines()[-1] if out else ''))
if r.returncode:
    fails.append('integrity')

# text-layer scans
for lbl, a, b in [('tectonic', os.path.join(OLD, 'build_rewritten', 'main_ijprai_rewritten.pdf'), tpdf),
                  ('pdflatex', os.path.join(ROOT, r'archive_old\round15_DRAFT\pdf_builds\main_ijprai_rewritten_pdflatex_r14c_DRAFT_2026-11-15.pdf'), PPDF)]:
    r = subprocess.run([sys.executable, os.path.join(ROOT, r'layout_tools\r13_textlayer_scan.py'), a, b], capture_output=True, text=True)
    open(os.path.join(V, 'textlayer_%s_%s_DRAFT.txt' % (lbl, TAG)), 'w', encoding='utf-8').write(r.stdout + r.stderr)
    bad = [l for l in r.stdout.splitlines() if re.match(r'\s+(white|invisible|transparent|under 3 pt|off page|replacement U\+FFFD|private use|tab or control|command fragment)\s+[1-9]', l)]
    newc = re.search(r'new in the after PDF: (\{.*\})', r.stdout)
    print('text layer %s: flagged lines %s | new non-ASCII %s' % (lbl, bad, newc.group(1) if newc else '?'))
    if r.returncode or (newc and newc.group(1) != '{}'):
        print(r.stdout[-1500:])
    if bad and lbl == 'pdflatex':
        fails.append('textlayer ' + lbl)

# leftovers
hits = []
for p in glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')) + glob.glob(os.path.join(SRC, '*.tex')) + [os.path.join(M, 'main_ijprai_rewritten.tex')]:
    s = open(p, encoding='utf-8', errors='replace').read()
    s = re.sub(r'\\definecolor\{[^}]*\}\{HTML\}\{[0-9A-F]{6}\}', '', s)   # hex colours
    s = re.sub(r'C2 through C5|C1(--|\u2013)C5', '', s)                   # ResNet stage names (paper content)
    s = s.replace(r'\newcommand{\todo}', '')                             # macro definition, no uses
    for pat in [r'(?<![A-Za-z\\])C[1-7](?![0-9])', r'\\todo', r'(?<!\\t)extit']:
        hits += ['%s:%s' % (os.path.basename(p), m.group(0)) for m in re.finditer(pat, s)]
for pdf in (tpdf, PPDF):
    t = ''.join(pg.get_text() for pg in fitz.open(pdf))
    t = re.sub(r'C2\s+through\s+C5|C1–C5', '', t)
    hits += ['%s:%s' % (os.path.basename(pdf), m) for m in re.findall(r'\bC[1-7]\b|\\todo|extit|TODO:', t)]
print('leftover C1-C7 / \\todo / extit:', hits or 'none')
if hits:
    fails.append('leftovers')
print('RESULT:', 'PASS' if not fails else 'FAIL ' + str(fails))
sys.exit(1 if fails else 0)
