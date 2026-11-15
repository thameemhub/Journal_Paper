"""Round 13: build redrawn figure sources with pdfLaTeX and render PNGs. Writes nothing in the manuscript.
Usage: python r13_build.py <src_dir> <out_dir> <name> [<name> ...] [--pre=<tex>] [--png-dpi=200]
  --pre  TeX code put before the source (for the type-size test, e.g. \\def\\FigBase{10})
Prints errors, warnings about overfull boxes, and the PDF page size in mm."""
import os, re, shutil, subprocess, sys
import fitz

BIN = r'C:\Journal_Paper\working\pdflatex_portable\TinyTeX\bin\windows'
src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
names = [a for a in sys.argv[3:] if not a.startswith('--')]
pre = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--pre=')), '')
dpi = int(next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--png-dpi=')), '200'))
suffix = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--suffix=')), '')
os.makedirs(out, exist_ok=True)
env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
ok = True
for n in names:
    job = n + suffix
    arg = (pre + r'\input{%s.tex}' % n) if pre else n + '.tex'
    r = subprocess.run([os.path.join(BIN, 'pdflatex.exe'), '-interaction=nonstopmode', '-halt-on-error', '-output-directory', out, '-jobname', job, arg],
                       cwd=src, env=env, capture_output=True, text=True, errors='replace')
    log = open(os.path.join(out, job + '.log'), encoding='utf-8', errors='replace').read()
    errs = [l for l in log.splitlines() if l.startswith('!')]
    over = re.findall(r'Overfull \\[hv]box[^\n]*', log)
    warn = sorted(set(re.findall(r'^(?:LaTeX|Package)[^\n]*Warning[^\n]*', log, re.M)))
    if r.returncode or errs:
        ok = False
        i = log.find('!')
        print('%-32s FAILED %s\n%s' % (job, errs[:2], log[i:i + 800]))
        continue
    d = fitz.open(os.path.join(out, job + '.pdf'))
    pg = d[0]
    pg.get_pixmap(dpi=dpi).save(os.path.join(out, job + '.png'))
    print('%-32s ok | %.2f x %.2f mm | overfull %d | warnings %s' % (job, pg.rect.width / 72 * 25.4, pg.rect.height / 72 * 25.4, len(over), warn))
sys.exit(0 if ok else 1)
