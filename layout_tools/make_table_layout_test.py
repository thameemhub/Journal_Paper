"""Builds test_table_layout_DRAFT.tex (layout test only; nothing goes into the paper).
(a) Tables 1-5 copied verbatim from manuscript_r17_DRAFT (old macros) and, on the next page, the same cells
    converted mechanically to the new macros of layout_tools/table_layout_DRAFT.tex (cell text not retyped);
(b) one PLACEHOLDER table with the shape of the ablation table (all values 0.000).
Usage: python make_table_layout_test.py <out_dir>"""
import os, re, shutil, sys

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r17_DRAFT')
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
for f in ('ws-ijprai.cls', 'cmex-tounicode.tex'):           # copies, so both engines find the class next to the test
    shutil.copy2(os.path.join(M, f), os.path.join(OUT, f))
shutil.copy2(os.path.join(ROOT, r'layout_tools\table_layout_DRAFT.tex'), os.path.join(OUT, 'table_layout_DRAFT.tex'))
for f in ('tablestyle.tex', 'tablestyleA.tex', 'notation.tex'):
    shutil.copy2(os.path.join(M, 'figures', 'src', f), os.path.join(OUT, f))

TABLES = [('05_dataset_experimental_design.tex', None)]  # placeholder, replaced below
SRC = {'tab:head_layer_config': '04_proposed_methodology.tex', 'tab:dataset_counts': '05_dataset_experimental_design.tex',
       'tab:box_scale_stats': '05_dataset_experimental_design.tex', 'tab:related_datasets': '05_dataset_experimental_design.tex',
       'tab:cross_dataset_specs': '05_dataset_experimental_design.tex'}
# new column specs (widths chosen so the sum + 2*3pt*(n-1) = 360 pt) and which columns are numeric
# numeric: column index -> (int digits incl. thousands separator, decimals, unit text kept after the number)
SPEC = {
    'tab:head_layer_config': ('T{31pt} T{48pt} T{48pt} T{58pt} T{60pt} T{85pt}', {}),
    'tab:dataset_counts': ('T{56pt} T{82pt} N{48pt}{5}{0} N{48pt}{5}{0} N{48pt}{5}{0} N{48pt}{5}{0}', {2: 0, 3: 0, 4: 0, 5: 0}),
    'tab:box_scale_stats': ('T{58pt} T{30pt} N{30pt}{3}{0} N{50pt}{3}{1} N{50pt}{3}{1} N{40pt}{2}{1} N{66pt}{2}{1}',
                            {2: 0, 3: 1, 4: 1, 5: 1, 6: 1}),
    'tab:related_datasets': ('T{64pt} T{84pt} T{48pt} N{42pt}{7}{0} T{50pt} T{42pt}', {3: 0}),
    'tab:cross_dataset_specs': ('T{56pt} T{130pt} N{34pt}{1}{0} N{34pt}{1}{0} N{34pt}{3}{0} T{42pt}', {2: 0, 3: 0, 4: 0}),
}


def get_table(label):
    s = open(os.path.join(M, 'sections_rewritten', SRC[label]), encoding='utf-8').read()
    for m in re.finditer(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', s, re.S):
        if '\\label{%s}' % label in m.group(0):
            return m.group(0)
    raise KeyError(label)


def unstack(t):
    """\\shortstack[l]{A /\\\\B} -> 'A / B' so the header wraps inside its column width."""
    return re.sub(r'\\shortstack(\[[a-z]\])?\{([^{}]*)\}', lambda m: m.group(2).replace('\\\\', ' '), t)


NUM = re.compile(r'^\$?(\d[\d{},]*(?:\.\d+)?)(\\,\\mathrm\{([^}]*)\}|\\%)?\$?(\+?)$')


def convert_cell(c, numeric):
    c0 = c.strip()
    if not numeric:
        return c
    m = NUM.match(c0)
    if not m:
        return c                                   # header or text in a numeric column: unchanged
    unit = ''
    if m.group(2):
        unit = '\\%' if m.group(2) == '\\%' else '\\,' + m.group(3)
    return ' \\tlaynum{%s}%s%s ' % (m.group(1), unit, m.group(4))


def convert(label, t):
    spec, numcols = SPEC[label]
    t = unstack(t)
    t = t.replace('\\tablesetupA\n', '').replace('\\tableheaderfont', '\\tlayhead').replace('\\tablenoteA', '\\tlaynote')
    t = re.sub(r'\\begin\{tabularboxA\}\s*\\begin\{tabular\}\{.*?\}\n', lambda m: '\\begin{tlaybody}{%s}\n' % spec, t, count=1)
    t = re.sub(r'\\end\{tabular\}\s*\\end\{tabularboxA\}', '\\\\end{tlaybody}', t)
    out = []
    for line in t.split('\n'):
        if '&' in line and line.rstrip().endswith('\\\\'):
            body = line.rstrip()[:-2]
            cells = body.split('&')
            cells = [convert_cell(c, i in numcols) for i, c in enumerate(cells)]
            line = '&'.join(cells) + '\\\\'
        out.append(line)
    return '\n'.join(out)


def strip_label(t, tag):
    t = re.sub(r'\\label\{[^}]*\}', '', t)
    return t.replace('\\caption{', '\\caption{[%s] ' % tag, 1).replace('[!t]', '[p]').replace('[!htbp]', '[p]')


PLACEHOLDER_TEMPLATE = r'''
\begin{table}[p]
\centering
\caption{[NEW, @TAG@] PLACEHOLDER Layout Test: Ablation-Shaped Table (no results)}@STD@
\begin{tlaybody}{@SPEC@}
\toprule
\tlayhead Variant & \tlayhead Active Architectural Modules & \tlayhead $n\mathbf{AP}_{50}$ & \tlayhead $b\mathbf{AP}_{50}$ & \tlayhead $\mathbf{mAP}_{50}$ & \tlayhead $\mathbf{FNR}_{\mathrm{def}}$ & \tlayhead Params (M) \\
\midrule
$V0$ & TFA base: ResNet-50 + Cosine RoI Head & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlaynum{0.00} \\
$V1$ & $V0$ + Zero-Pad Sample Synthesis & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlaynum{0.00} \\
$V2$ & $V1$ + Unfrozen Backbone Fine-Tune & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlaynum{00.00} \\
$V3$ & $V2$ + Masked Hint Distillation ($\lambda_d{=}10$) & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlaynum{00.00} \\
\textbf{$V4$} & \textbf{$V3$ + Semi-Hard Triplet Loss ($m{=}0.3$)} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaynumb{00.00} \\
\bottomrule
\end{tlaybody}
\tlaynote{PLACEHOLDER. Every value in this table is a placeholder (0.000) used only to test the layout; none is a result. Row labels and module texts follow the ablation table so that wrapping is tested at real length.}
\end{table}
'''
# P-A: std at the template table size, columns at the width the content needs (measures the real width)
# P-B: optional compact std (\scriptsize = 7 pt), fitted to the 360 pt text block
PA_SPEC = 'T{32pt} T{57.5pt} N{55pt}{1}{3} N{55pt}{1}{3} N{55pt}{1}{3} N{55pt}{1}{3} N{32pt}{2}{2}'
PB_SPEC = 'T{32pt} T{57.5pt} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{32pt}{2}{2}'
# P-C: as P-B, but header 'Modules' instead of 'Active Architectural Modules' (wording change: needs approval)
PC_SPEC = 'T{32pt} T{48pt} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{32pt}{2}{2}'
PLACEHOLDER = (PLACEHOLDER_TEMPLATE.replace('@TAG@', 'P-A, std 8 pt').replace('@STD@', '').replace('@SPEC@', PA_SPEC)
               + '\n\\clearpage\n' +
               PLACEHOLDER_TEMPLATE.replace('@TAG@', 'P-B, std 7 pt').replace('@STD@', '\n\\renewcommand{\\tlaystdfont}{\\scriptsize}').replace('@SPEC@', PB_SPEC)
               + '\n\\clearpage\n' +
               PLACEHOLDER_TEMPLATE.replace('@TAG@', 'P-C, std 7 pt, short header').replace('@STD@', '\n\\renewcommand{\\tlaystdfont}{\\scriptsize}').replace('@SPEC@', PC_SPEC)
               .replace('Active Architectural Modules', 'Modules'))

doc = [r'''\documentclass{ws-ijprai}
% LAYOUT TEST ONLY (DRAFT). Not part of the paper.
\usepackage{iftex}
\ifPDFTeX
  \usepackage{cmap}
  \usepackage[T1]{fontenc}
  \input{glyphtounicode}
  \pdfgentounicode=1
  \IfFileExists{cmex-tounicode.tex}{\input{cmex-tounicode}}{}
\fi
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{array}
\setlength{\paperheight}{297mm}
\setlength{\paperwidth}{210mm}
\usepackage[font=footnotesize,labelfont=normalfont,labelsep=period]{caption}
\renewcommand{\rmdefault}{lmr}% same body font line as the paper (main_ijprai_rewritten.tex line 90)
\input{notation.tex}
\input{tablestyle.tex}
\input{tablestyleA.tex}
\input{table_layout_DRAFT.tex}
\providecommand{\citep}[1]{[#1]}
\renewcommand{\citep}[1]{[#1]}
\begin{document}
\hfuzz=0.1pt \hbadness=10000 % the class sets \hfuzz=\maxdimen; reset so overfull boxes are reported
''']
for label in SPEC:
    t = get_table(label)
    doc.append(strip_label(t, 'OLD ' + label.replace('_', '\_')))
    doc.append('\\clearpage')
    doc.append(strip_label(convert(label, t), 'NEW ' + label.replace('_', '\_')))
    doc.append('\\clearpage')
doc.append(PLACEHOLDER)
doc.append('\\end{document}\n')
open(os.path.join(OUT, 'test_table_layout_DRAFT.tex'), 'w', encoding='utf-8', newline='\n').write('\n'.join(doc))
print('written', os.path.join(OUT, 'test_table_layout_DRAFT.tex'))
