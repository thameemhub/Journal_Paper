"""Redraw the in-scope architecture/pipeline diagrams at final size.
- Each top-level tikzpicture gets [scale=0.794, transform shape], so the standalone PDF canvas is the
  final printed size (160 mm -> 127 mm = 5 in; 76.8 mm half-width panels -> 61 mm) and the figure is
  included at 100 %.
- Every \\fontsize{a}{b} with a < 8.9 is raised to 8.9 pt (leading scaled), so text prints at >= 7.07 pt.
- figstyle.tex (used only by these diagrams) gets the same font rule.
Nothing a diagram says is changed. Usage: python redraw_diagrams.py [name ...]  (default: all 16)"""
import io, re, os, sys, subprocess, shutil
SRC = r'C:\Journal_Paper\manuscript\figures\src'
FIG = r'C:\Journal_Paper\manuscript\figures'
ALL = ['fig1_faster_rcnn_baseline', 'fig2_proposed_extreme_rcnn', 'fig3_change_map', 'fig3_loss_flow', 'fig5_dataset_splits',
       'fig6_deployment_pipeline', 'fig1_pipeline_overview', 'fig_supp1a_head_cls', 'fig_supp1b_head_reg',
       'fig_supp2a_hint_extract', 'fig_supp2b_hint_loss', 'fig_supp3a_triplet_before', 'fig_supp3b_triplet_after',
       'fig_supp4a_synth_perturb', 'fig_supp4b_synth_canvas', 'fig_supp5_training_schedule']
SCALE, MINFONT = 0.794, 8.9


def fix_fonts(s):
    def rep(m):
        a, b = float(m.group(1)), float(m.group(2))
        if a >= MINFONT:
            return m.group(0)
        a2 = MINFONT
        b2 = round(a2 * b / a, 1)
        return '\\fontsize{%g}{%g}' % (a2, b2)
    return re.sub(r'\\fontsize\{([0-9.]+)\}\{([0-9.]+)\}', rep, s)


def transform(path, picture=True):
    s = io.open(path, encoding='utf-8', newline='').read()
    n = s
    if picture and '[scale=%g, transform shape]' % SCALE not in n:
        n, k = re.subn(r'\\begin\{tikzpicture\}(?!\[)', '\\\\begin{tikzpicture}[scale=%g, transform shape]' % SCALE, n, count=1)
        assert k == 1, path
    n = fix_fonts(n)
    if n != s:
        io.open(path, 'w', encoding='utf-8', newline='').write(n)


def build(name):
    r = subprocess.run([r'C:\Journal_Paper\working\tectonic_bin\tectonic.exe', '-X', 'compile', name + '.tex'],
                       cwd=SRC, capture_output=True, text=True, timeout=300)
    ok = r.returncode == 0
    if ok:
        shutil.copy2(os.path.join(SRC, name + '.pdf'), os.path.join(FIG, name + '.pdf'))
    return ok, [l for l in (r.stdout + r.stderr).splitlines() if l.startswith('error')][:3]


if __name__ == '__main__':
    names = sys.argv[1:] or ALL
    transform(os.path.join(SRC, 'figstyle.tex'), picture=False)
    import fitz
    for nm in names:
        transform(os.path.join(SRC, nm + '.tex'))
        ok, err = build(nm)
        d = fitz.open(os.path.join(FIG, nm + '.pdf'))
        sizes = sorted({round(sp['size'], 1) for b in d[0].get_text('dict')['blocks'] for l in b.get('lines', [])
                        for sp in l['spans'] if sp['text'].strip()})
        print(f'{nm:30s} build={"ok" if ok else "FAIL"} {err} width={d[0].rect.width:.1f}pt sizes={sizes}')
