"""Flag 2, Step 2: build pdfLaTeX variants of the paper in scratch folders (the manuscript repo is not touched)
and report the text-layer classes of each.

Usage: python mathflag_pdflatex_variants.py <variant> [<variant> ...]
  N  = source with the \\ifPDFTeX block removed
  A  = source as committed
  B  = A + cmex-tounicode.tex overrides (large operators mapped to the plain Unicode operator)
  C  = B + T1 font encoding in the pdfTeX branch
Builds go to C:\\Journal_Paper\\working\\pdflatex_variants\\<variant>.
"""
import os, re, shutil, subprocess, sys

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript')
TL = os.path.join(ROOT, r'working\pdflatex_portable\TinyTeX')
BIN = os.path.join(TL, r'bin\windows')
W = os.path.join(ROOT, r'working\pdflatex_variants')
BLOCK = re.compile(r'\\usepackage\{iftex\}\n\\ifPDFTeX\n.*?\\fi\n', re.S)


def cmex_overrides():
    """Entries of the LaTeX kernel file glyphtounicode-cmex.tex that carry a variation selector (U+FE00-FE0F),
    rewritten without the selector, plus the two extensible bar pieces mapped to the bar characters."""
    src = open(os.path.join(TL, r'texmf-dist\tex\latex\base\glyphtounicode-cmex.tex'), encoding='utf-8').read()
    out = []
    for name, val in re.findall(r'\\pdfglyphtounicode\{(\w+)\}\{([0-9A-F ]+)\}', src):
        parts = val.split()
        keep = [p for p in parts if not re.fullmatch(r'FE0[0-9A-F]', p)]
        if keep != parts:
            out.append('\\pdfglyphtounicode{%s}{%s}' % (name, ' '.join(keep)))
    out.append('\\pdfglyphtounicode{vextendsingle}{007C}')
    out.append('\\pdfglyphtounicode{vextenddouble}{2225}')
    return out


def make(variant):
    d = os.path.join(W, variant)
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    for f in ('ws-ijprai.cls', 'ws-ijprai.bst', 'references.bib', 'main_ijprai_rewritten.tex'):
        shutil.copy(os.path.join(M, f), d)
    for sub in ('sections_rewritten', 'figures', 'main_ijprai_rewritten'):
        shutil.copytree(os.path.join(M, sub), os.path.join(d, sub))
    if os.path.isfile(os.path.join(M, 'cmex-tounicode.tex')):
        shutil.copy(os.path.join(M, 'cmex-tounicode.tex'), d)
    p = os.path.join(d, 'main_ijprai_rewritten.tex')
    s = open(p, encoding='utf-8', newline='').read()
    assert len(BLOCK.findall(s)) == 1, 'pdfTeX block not found'
    blk = BLOCK.search(s).group(0)
    if variant == 'N':
        s = s.replace(blk, '')
    elif variant in ('B', 'C'):
        if 'cmex-tounicode' not in blk:
            new = blk.replace('  \\pdfgentounicode=1\n', '  \\pdfgentounicode=1\n  \\input{cmex-tounicode}\n')
            assert new != blk
            if variant == 'C':
                new = new.replace('  \\usepackage{cmap}\n', '  \\usepackage[T1]{fontenc}\n  \\usepackage{cmap}\n')
            s = s.replace(blk, new)
            open(os.path.join(d, 'cmex-tounicode.tex'), 'w', encoding='utf-8', newline='\n').write(
                '% test copy\n' + '\n'.join(cmex_overrides()) + '\n')
        elif variant == 'C':
            s = s.replace(blk, blk.replace('  \\usepackage{cmap}\n', '  \\usepackage[T1]{fontenc}\n  \\usepackage{cmap}\n'))
    open(p, 'w', encoding='utf-8', newline='').write(s)
    env = dict(os.environ, PATH=BIN + os.pathsep + os.environ['PATH'])
    run = lambda *a: subprocess.run([os.path.join(BIN, a[0] + '.exe')] + list(a[1:]), cwd=d, env=env, capture_output=True, text=True, errors='replace')
    r = run('pdflatex', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
    run('bibtex', 'main_ijprai_rewritten')
    for _ in range(3):
        r = run('pdflatex', '-synctex=1', '-interaction=nonstopmode', 'main_ijprai_rewritten.tex')
    log = open(os.path.join(d, 'main_ijprai_rewritten.log'), encoding='utf-8', errors='replace').read()
    print('variant %s: exit %d | errors %d | undefined refs/cites %d | overfull %d | %s' % (
        variant, r.returncode, len(re.findall(r'^!', log, re.M)),
        len(re.findall(r'(Reference|Citation) .* undefined', log)), len(re.findall(r'Overfull', log)),
        (re.search(r'Output written.*', log) or [''])[0] if re.search(r'Output written.*', log) else 'NO OUTPUT'))
    for w in sorted(set(re.findall(r'^(?:LaTeX|Package|Class)[^\n]*Warning[^\n]*', log, re.M))):
        print('   ', w)


if __name__ == '__main__':
    if sys.argv[1:] == ['--print-overrides']:
        print('\n'.join(cmex_overrides()))
    else:
        for v in sys.argv[1:]:
            make(v)
