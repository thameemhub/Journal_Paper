"""Round 13: put redrawn figures into the manuscript, one batch at a time.
Usage: python r13_integrate.py <batch_title> <name> [<name> ...]
For each name:
  1. moves the old source  manuscript/figures/src/<name>.tex  and the old PDF  manuscript/figures/<name>.pdf
     into archive_old/figures_before_round13_2026-11-15/{src,pdf}/ (size and SHA-256 checked after the move)
  2. copies the new source from working/r13/src (and figjournal.tex, once)
  3. builds the PDF in manuscript/figures/src with pdfLaTeX and copies it to manuscript/figures/
  4. checks that the PDF is identical, page for page in pixels and text, to the reviewed build in working/r13/build
Appends a table to layout_rounds/round13_figures_2026-11-15/ARCHIVE_LOG.md."""
import hashlib, os, shutil, subprocess, sys
import fitz

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
SRC, FIG = os.path.join(M, 'figures', 'src'), os.path.join(M, 'figures')
NEW_SRC, NEW_BUILD = os.path.join(ROOT, r'working\r13\src'), os.path.join(ROOT, r'working\r13\build')
ARCH = os.path.join(ROOT, r'archive_old\figures_before_round13_2026-11-15')
BUILD = os.path.join(ROOT, r'working\r13\integrate_build')
LOG = os.path.join(ROOT, r'layout_rounds\round13_figures_2026-11-15\ARCHIVE_LOG.md')
BIN = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX\bin\windows')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
title, names = sys.argv[1], sys.argv[2:]
rows = []


def move(src, dst):
    assert os.path.isfile(src) and not os.path.exists(dst), (src, dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    h, n = sha(src), os.path.getsize(src)
    shutil.move(src, dst)
    assert sha(dst) == h and os.path.getsize(dst) == n and not os.path.exists(src)
    rows.append((os.path.relpath(src, ROOT), os.path.relpath(dst, ROOT), n, h[:12]))


if not os.path.isfile(os.path.join(SRC, 'figjournal.tex')):
    shutil.copy2(os.path.join(NEW_SRC, 'figjournal.tex'), os.path.join(SRC, 'figjournal.tex'))
    print('figjournal.tex added')
else:
    assert sha(os.path.join(SRC, 'figjournal.tex')) == sha(os.path.join(NEW_SRC, 'figjournal.tex')), 'style file differs from the reviewed one'
os.makedirs(BUILD, exist_ok=True)
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
for n in names:
    move(os.path.join(SRC, n + '.tex'), os.path.join(ARCH, 'src', n + '.tex'))
    move(os.path.join(FIG, n + '.pdf'), os.path.join(ARCH, 'pdf', n + '.pdf'))
    shutil.copy2(os.path.join(NEW_SRC, n + '.tex'), os.path.join(SRC, n + '.tex'))
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-halt-on-error', '-output-directory', BUILD, n + '.tex'],
                       cwd=SRC, env=env, capture_output=True, text=True, errors='replace')
    assert r.returncode == 0, (n, r.stdout[-1500:])
    shutil.copy2(os.path.join(BUILD, n + '.pdf'), os.path.join(FIG, n + '.pdf'))
    a, b = fitz.open(os.path.join(FIG, n + '.pdf'))[0], fitz.open(os.path.join(NEW_BUILD, n + '.pdf'))[0]
    same = a.get_pixmap(dpi=300).samples == b.get_pixmap(dpi=300).samples and \
        [(t['chars'], t['bbox']) for t in a.get_texttrace()] == [(t['chars'], t['bbox']) for t in b.get_texttrace()]
    print('%-30s integrated | identical to the reviewed build: %s | %.2f x %.2f mm' % (n, same, a.rect.width * 25.4 / 72, a.rect.height * 25.4 / 72))
    assert same

new = not os.path.exists(LOG)
with open(LOG, 'a', encoding='utf-8', newline='\n') as f:
    if new:
        f.write('# Archive log, round 13 (figure redraw)\n\nOld figure sources and PDFs moved to `C:\\Journal_Paper\\archive_old\\figures_before_round13_2026-11-15\\`. '
                '**Nothing was deleted.** Each file was checked after the move (same size and SHA-256).\n')
    f.write('\n## %s (%d files)\n\n| From | To | Bytes | SHA-256 (first 12) |\n|---|---|---|---|\n' % (title, len(rows)))
    for a_, b_, n_, h_ in rows:
        f.write('| `%s` | `%s` | %d | `%s` |\n' % (a_, b_, n_, h_))
