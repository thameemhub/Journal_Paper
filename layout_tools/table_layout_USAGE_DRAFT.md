# Table layout macros: usage (DRAFT 2026-11-16)

File: `layout_tools/table_layout_DRAFT.tex`. Not loaded by the paper and not applied to any table yet.
To use it in a copy of the manuscript, add one line after the existing table styles in the preamble:

```latex
\input{figures/src/tablestyleA.tex}
\input{table_layout_DRAFT.tex}   % new: \tlay... macros, column types T and N
```

It needs only `array` and `booktabs`, which the paper already loads. It defines new names only and changes none of the macros used by Tables 1-5 (`tablestyleA.tex`) or Tables 6-13 (`tablestyle.tex`).

## The pieces

| Macro | What it does |
|---|---|
| `\begin{tlaybody}{spec} ... \end{tlaybody}` | The table body. Template table size (`\footnotesize`, 8/10 pt), row stretch 1.15, 3 pt padding per side (6 pt between columns), no padding at the outer edges. Writes the measured width to the log and warns if it is wider than the 360 pt text block. |
| `T{w}` | Text column of fixed width `w`: ragged right, wraps, never hyphenates or splits a word. |
| `N{w}{i}{d}` | Numeric column of width `w` for numbers with up to `i` integer digits and exactly `d` decimals. Decimal points line up, including bold values. |
| `\tlaynum{0.842}`, `\tlaynumb{0.842}` | A number (normal / bold). Warns in the log if it has a different number of decimals than the column. |
| `\tlayms{0.842}{0.021}`, `\tlaymsb{...}{...}` | Mean ± std as one unbreakable unit (normal / bold). |
| `\tlayhead` | Header style (bold, table size). Headers wrap inside their column; no `\shortstack` needed. |
| `\tlaynote{...}` | Note under the table, at exactly the table's width, bold "Note:", flush left (same style as Tables 1-5). |
| `\renewcommand{\tlaystdfont}{\scriptsize}` | Optional: std part at 7 pt. Put it inside the `table` environment, only for a table that cannot fit at full size. |

Caption above: write `\caption` before `tlaybody`, as now.

## Width rule

Table width = sum of column widths + 6 pt × (columns − 1). Keep it at or below 360 pt. Example: 6 columns leave 330 pt for the column widths, 7 columns leave 324 pt.

A column is too narrow when the log shows `Overfull \hbox` (the macros switch this warning back on inside each cell; the class switches it off elsewhere).

## Example 1: a table with text columns

```latex
\begin{table}[!t]
\centering
\caption{Related Industrial Defect Detection Benchmarks}
\label{tab:related_datasets}
\begin{tlaybody}{T{64pt} T{84pt} T{48pt} N{42pt}{7}{0} T{50pt} T{42pt}}
\toprule
\tlayhead Benchmark & \tlayhead Domain / Inspection Focus & \tlayhead Defect Types &
\tlayhead Images & \tlayhead Annotation Type & \tlayhead Access \\
\midrule
\textbf{VisA} & Electronics, packaging, mechanical parts & Multi-subset & \tlaynum{10{,}821} & Mask, BBox & Academic \\
\bottomrule
\end{tlaybody}
\tlaynote{Surveyed from official benchmark sources.}
\end{table}
```

Widths: 64 + 84 + 48 + 42 + 50 + 42 = 330, plus 5 × 6 = 360 pt.

## Example 2: a table with mean ± std columns

```latex
\begin{table}[!htbp]
\centering
\caption{Progressive Component Ablation Results}
\label{tab:ablation_matrix}
\renewcommand{\tlaystdfont}{\scriptsize}   % only if needed to fit (see the report)
\begin{tlaybody}{T{32pt} T{48pt} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{53pt}{1}{3} N{32pt}{2}{2}}
\toprule
\tlayhead Variant & \tlayhead Modules & \tlayhead $n\mathbf{AP}_{50}$ & \tlayhead $b\mathbf{AP}_{50}$ &
\tlayhead $\mathbf{mAP}_{50}$ & \tlayhead $\mathbf{FNR}_{\mathrm{def}}$ & \tlayhead Params (M) \\
\midrule
$V0$ & ... & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlayms{0.000}{0.000} & \tlaynum{0.00} \\
\textbf{$V4$} & \textbf{...} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaymsb{0.000}{0.000} & \tlaynumb{00.00} \\
\bottomrule
\end{tlaybody}
\tlaynote{...}
\end{table}
```

Values are placeholders. When results tables are rebuilt, the cell lines should be written by a script from the raw files, never typed.

## Measured cell widths (Latin Modern, 8 pt)

| Cell | Width needed |
|---|---|
| `\tlayms` / `\tlaymsb`, 1 integer digit, 3 decimals, std 8 pt | 55 pt |
| same, std 7 pt (`\scriptsize`) | 53 pt |
| header word "Variant" (bold) | 32 pt |
| header word "Architectural" (bold) | 57.5 pt |
| header "Params (M)" (wraps to two lines) | 32 pt |
