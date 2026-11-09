"""Figs. 10 and 17 layout fixes + two-row unified legend (positions only; no text changed)."""
import io, re
SRC = 'C:\\Journal_Paper\\manuscript\\figures\\src\\'


def edit(fn, pairs):
    p = SRC + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', fn)


# --- Two-row unified legend (same seven entries, same order) ---
p = SRC + 'figstyle.tex'
s = io.open(p, encoding='utf-8', newline='').read()
i = s.index('\\newcommand{\\drawUnifiedLegend}[1]{%')
j = s.index('% --- Baseline Legend Strip', i)
new_legend = r'''\newcommand{\drawUnifiedLegend}[1]{%
% Two rows (layout round 3): at >= 7 pt final size the seven entries do not fit on one row.
\begin{scope}[shift={#1}]
    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (-0.2,-0.28) rectangle (9.05, 0.68);
    % Row 1
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.0, 0.40) {\tikzSnowflake[0.08]\,\textbf{Frozen}};
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (1.65, 0.40) {\tikzFlame[0.09]\,\textbf{Trainable}};
    \draw[aData] (3.80, 0.40) -- (4.30, 0.40);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.35, 0.40) {Data Flow};
    \draw[aGrad] (6.25, 0.40) -- (6.75, 0.40);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (6.80, 0.40) {Loss / Distill};
    % Row 2
    \draw[aOptional] (0.0, 0.0) -- (0.50, 0.0);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.55, 0.0) {Pairwise Metric};
    \node[change_marker, scale=0.85] at (3.35, 0.0) {\textsf{Cn}};
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (3.65, 0.0) {Change Marker};
    \draw[draw=red!80!black, fill=red!25, line width=0.6pt] (6.25, -0.16) rectangle (6.55, 0.16);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (6.65, 0.0) {Defect Box};
\end{scope}
}

'''
s = s[:i] + new_legend.replace('\n', '\r\n' if '\r\n' in s else '\n') + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok figstyle legend')

edit('fig1_pipeline_overview.tex', [
    (r'\path[use as bounding box] (0, 0) rectangle (16.0, 7.41);', r'\path[use as bounding box] (-0.15, 0) rectangle (15.85, 7.41);'),
    (r'(tfa_deploy) at (14.70, 5.4)', r'(tfa_deploy) at (14.85, 5.4)'),
    (r'\node[cLabel, anchor=south west] at ([yshift=1pt] cont_b.north west) {(b) Few-Shot Adaptation \& Industrial Deployment};',
     r'\node[cLabel, anchor=south east] at ([yshift=1pt] cont_b.north east) {(b) Few-Shot Adaptation \& Industrial Deployment};'),
    (r'\drawUnifiedLegend{(0.8, 0.45)}', r'\drawUnifiedLegend{(3.35, 0.45)}'),
])
edit('fig6_deployment_pipeline.tex', [
    (r'\path[use as bounding box] (0, 0) rectangle (16.0, 7.41);', r'\path[use as bounding box] (-0.8, 0) rectangle (15.2, 7.41);'),
    (r'\drawUnifiedLegend{(0.8, 0.45)}', r'\drawUnifiedLegend{(2.75, 0.45)}'),
])
