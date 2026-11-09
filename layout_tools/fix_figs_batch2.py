"""Layout fixes for Figs. 1, 3 (change map), 4a, 5a, 7b, 8 (loss flow), 9 (training schedule).
Positions, spacing, box sizes and font weight only; no label text is changed."""
import io, re
SRC = 'C:\\Journal_Paper\\manuscript\\figures\\src\\'


def edit(fn, pairs, regex=False):
    p = SRC + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if regex:
            s, n = re.subn(a, b, s)
            assert n >= 1, (fn, a)
        else:
            assert s.count(a) == 1, (fn, a[:70], s.count(a))
            s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', fn)


# Shared: plain pentagon token large enough for "RoI" at >= 7 pt (Figs. 1, 5a, 5b)
p = SRC + 'figstyle.tex'
s = io.open(p, encoding='utf-8', newline='').read()
m = re.search(r'(token_in/\.style=\{.*?minimum size=)6\.0mm', s, re.S)
assert m
s = s[:m.start()] + m.group(1) + '8.0mm' + s[m.end():]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok figstyle token_in 6.0mm -> 8.0mm')

# Fig. 1: legend respaced and centred
edit('fig1_faster_rcnn_baseline.tex', [
    (r'\begin{scope}[shift={(2.5, 0.35)}]', r'\begin{scope}[shift={(3.0, 0.35)}]'),
    (r'(0.0, -0.15) rectangle (11.0, 0.40);', r'(0.0, -0.15) rectangle (10.0, 0.40);'),
    (r'\draw[aData] (2.2, 0.12) -- (2.7, 0.12);', r'\draw[aData] (2.55, 0.12) -- (3.05, 0.12);'),
    (r'at (2.8, 0.12) {Data Flow};', r'at (3.15, 0.12) {Data Flow};'),
    (r'\draw[aGrad] (4.9, 0.12) -- (5.4, 0.12);', r'\draw[aGrad] (5.1, 0.12) -- (5.6, 0.12);'),
    (r'at (5.5, 0.12) {Loss Link};', r'at (5.7, 0.12) {Loss Link};'),
    (r'(7.6, -0.02) rectangle (7.95, 0.26);', r'(7.55, -0.02) rectangle (7.9, 0.26);'),
    (r'at (8.05, 0.12) {Defect Box};', r'at (8.0, 0.12) {Defect Box};'),
])

# Fig. 3 change map: regular-weight box labels, wider column step, two-row legend
cols_old = ['3.15', '5.05', '6.95', '8.85', '10.75', '12.65', '14.55']
cols_new = ['2.75', '4.70', '6.65', '8.60', '10.55', '12.50', '14.45']
p = SRC + 'fig3_change_map.tex'
s = io.open(p, encoding='utf-8', newline='').read()
for o, n in zip(cols_old, cols_new):
    s, k = re.subn(r'at \(' + re.escape(o) + r', ', 'at (' + n + ', ', s)
    assert k == 3, (o, k)
s = s.replace('        font=\\fontsize{8.9}{10.7}\\selectfont\\bfseries\n    },\n    cmap_absent', '        font=\\fontsize{8.9}{10.7}\\selectfont\n    },\n    cmap_absent') \
     .replace('        font=\\fontsize{8.9}{10.7}\\selectfont\\bfseries\r\n    },\r\n    cmap_absent', '        font=\\fontsize{8.9}{10.7}\\selectfont\r\n    },\r\n    cmap_absent')
assert 'selectfont\\bfseries\n    },\n    cmap_absent' not in s and 'selectfont\\bfseries\r\n    },\r\n    cmap_absent' not in s
s = s.replace('\\node[cLabel, anchor=west, align=left] at (0.35, 5.60)', '\\node[cLabel, anchor=west, align=left] at (0.15, 5.60)') \
     .replace('\\node[cLabel, anchor=west, align=left] at (0.35, 2.20)', '\\node[cLabel, anchor=west, align=left] at (0.15, 2.20)')
i = s.index('\\begin{scope}[shift={(0.4, 0.40)}]')
j = s.index('\\end{scope}', i) + len('\\end{scope}')
nl = '\r\n' if '\r\n' in s else '\n'
legend = nl.join([
    r'\begin{scope}[shift={(3.1, 0.30)}]',
    r'    % Two rows (layout round 3): five entries do not fit on one row at >= 7 pt.',
    r'    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.30) rectangle (9.8, 0.66);',
    r'    \node[change_marker_h] at (0.35, 0.40) {\textsf{Cn}};',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.6, 0.40) {Change Marker};',
    r'    \draw[fill=cFrozenFill, draw=cFrozenDraw, line width=0.5pt, rounded corners=1.5pt] (3.25, 0.26) rectangle (3.65, 0.54);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (3.75, 0.40) {Baseline Block};',
    r'    \draw[fill=cTrainedFill, draw=cTrainedDraw, line width=0.5pt, rounded corners=1.5pt] (6.5, 0.26) rectangle (6.9, 0.54);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (7.0, 0.40) {Proposed Block};',
    r'    \draw[-{Latex[length=3pt,width=2.5pt]}, line width=0.7pt, draw=cMarkerRed] (0.1, 0.0) -- (0.6, 0.0);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.7, 0.0) {Architectural Delta};',
    r'    \draw[-{Latex[length=3pt,width=2.5pt]}, line width=0.7pt, draw=cMarkerRed, dashed] (4.1, 0.0) -- (4.6, 0.0);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.7, 0.0) {New Module};',
    r'\end{scope}'])
s = s[:i] + legend + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok fig3_change_map')

# Fig. 8 loss flow: separate the two containers and give "Backprop" room above the arrow
edit('fig3_loss_flow.tex', [
    (r'(sum_total) at (6.0, 3.8)', r'(sum_total) at (6.2, 3.8)'),
    (r'(total_loss) at (8.3, 3.8)', r'(total_loss) at (8.45, 3.8)'),
    (r'(grad_disp) at (11.5, 3.8)', r'(grad_disp) at (12.05, 3.8)'),
    (r'\coordinate (grad_split) at (13.0, 3.8);', r'\coordinate (grad_split) at (13.35, 3.8);'),
    (r'node[midway, above=2pt, fill=white, inner sep=1.5pt, font=\fontsize{8.9}{10.1}\selectfont\bfseries, text=cLossDraw] {Backprop}',
     r'node[midway, above=16pt, fill=white, inner sep=1.5pt, font=\fontsize{8.9}{10.1}\selectfont\bfseries, text=cLossDraw] {Backprop}'),
])

# Fig. 9 training schedule: two-row legend, centred
p = SRC + 'fig_supp5_training_schedule.tex'
s = io.open(p, encoding='utf-8', newline='').read()
i = s.index('\\begin{scope}[shift={(0.4, 0.35)}]')
j = s.index('\\end{scope}', i) + len('\\end{scope}')
nl = '\r\n' if '\r\n' in s else '\n'
legend = nl.join([
    r'\begin{scope}[shift={(3.7, 0.22)}]',
    r'    % Two rows (layout round 3): four entries do not fit on one row at >= 7 pt.',
    r'    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.28) rectangle (8.6, 0.68);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.3, 0.40) {\tikzSnowflake[0.08]\,\textbf{Frozen Parameter}};',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.1, 0.40) {\tikzFlame[0.09]\,\textbf{Trainable Parameter}};',
    r'    \draw[aData] (0.3, 0.0) -- (0.8, 0.0);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.9, 0.0) {Weight / Data Flow};',
    r'    \draw[aGrad] (4.1, 0.0) -- (4.6, 0.0);',
    r'    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.7, 0.0) {Supervisory Distillation};',
    r'\end{scope}'])
s = s[:i] + legend + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok fig_supp5_training_schedule')

# Fig. 5a: panel title clear of the Triplet Loss box
edit('fig_supp1a_head_cls.tex', [
    (r'at (5mm, 49mm) {TwoMLP Classification Branch};', r'at (5mm, 51.5mm) {TwoMLP Classification Branch};'),
    (r'(triplet) at (63mm, 44.0mm)', r'(triplet) at (63mm, 41.5mm)'),
])
# Fig. 7b: labels off the arrows
edit('fig_supp3b_triplet_after.tex', [
    (r'node[midway, below=2pt, font=\fontsize{8.9}{10.1}\selectfont] {pull}', r'node[midway, left=5pt, font=\fontsize{8.9}{10.1}\selectfont] {pull}'),
    (r'node[midway, above=2pt, font=\fontsize{8.9}{10.1}\selectfont] {push}', r'node[midway, above=7pt, font=\fontsize{8.9}{10.1}\selectfont] {push}'),
])
# Fig. 4a: separate boxes 3 and 4, keep box 4 inside the frame
edit('fig_supp4a_synth_perturb.tex', [
    (r'(s2) at (36mm, 35mm)', r'(s2) at (33.5mm, 35mm)'),
    (r'(s3) at (36mm, 15mm)', r'(s3) at (33.5mm, 15mm)'),
    (r'(s4) at (63mm, 15mm)', r'(s4) at (63.5mm, 15mm)'),
])
