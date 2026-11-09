# Unified Layout & Typesetting Style Guide

**Target Journal**: *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
**Document Class**: `ws-ijprai` (v1.5g)  
**Standard Column Geometry**:
- Text width: **5.0 inches** ($30\,\mathrm{pc} = 360.0\,\mathrm{pt} = 127.0\,\mathrm{mm}$)
- Text height: **7.68 inches** ($553.2\,\mathrm{pt} = 195.1\,\mathrm{mm}$)
- Left margin: $126.0\,\mathrm{pt}$ ($1.75\,\mathrm{in}$); Right margin: $486.0\,\mathrm{pt}$

---

## 1. Table Formatting Discipline
- **Rule Style**: `booktabs` only (`\toprule`, `\midrule`, `\bottomrule`, `\cmidrule(lr){...}`). Zero vertical rules.
- **Width Enclosure**: Every table must strictly fit within `\textwidth` ($360.0\,\mathrm{pt}$). Use `tabularx` with `L` / `Y` columns or explicit `p{...}` column widths.
- **Padding**: Compact `\tabcolsep` between $2.5\,\mathrm{pt}$ and $4.0\,\mathrm{pt}$ for tables with 6+ columns.
- **Font Size**: Standardize to `\tablefontsize` ($8.5\,\mathrm{pt}$ or $9\,\mathrm{pt}$ with proportionate leading).
- **Header Alignment**: Header text must be centered or left-aligned matching column data, wrapping via `\shortstack` or `p{}` to prevent adjacent header collisions.
- **Table Notes**: Use unified `\tablenote{...}` environment below `\bottomrule`, in $8\,\mathrm{pt}$ roman, defining all abbreviations and test conditions.

---

## 2. Figure Formatting & Micro-Geometry
- **Width Enclosure**: Single full-width figures must use `[width=\textwidth]`. Side-by-side subfigures must use `\begin{subfigure}[b]{0.48\textwidth}` with `\includegraphics[width=\textwidth]{...}` and `\hfill`.
- **TikZ Vector Diagrams**:
  - Bounding box must not exceed $16.0\,\mathrm{cm}$ width.
  - Rightmost label clearance: all text nodes must terminate $\ge 5\,\mathrm{mm}$ before the right border.
  - Minimum font size: strictly $\ge 7.5\,\mathrm{pt}$ at final column width.
  - Unified legend: maximum width $14.6\,\mathrm{cm}$ centered inside canvas.
- **Raster Figures**: High resolution ($\ge 300\,\mathrm{DPI}$); minimum axis text size readable without magnification.

---

## 3. Float Placement & White Space Management
- **Specifiers**: Use `[!t]` or `[tbp]`. Avoid rigid `[h]` or `[H]` to permit the LaTeX float engine to balance page density.
- **Float Fractions**: Maintain balanced float parameters (`\topfraction = 0.85`, `\bottomfraction = 0.65`, `\textfraction = 0.15`).
- **Gap Prevention**: Do not stack oversized floats back-to-back without interleaving text.

---

## 4. Typography & Mathematical Rigor
- **Non-Breaking Spaces**: Enforce non-breaking spaces before cross-references: `Fig.~\ref{...}`, `Table~\ref{...}`, `Section~\ref{...}`, `Algorithm~\ref{...}`, `Eq.~(\ref{...})`.
- **Equations**: Long displayed equations split across lines via `split` or `align` to ensure zero equation overflow past $486.0\,\mathrm{pt}$.
- **Code & Names**: Variable names with underscores (`cls_head`, `reg_head`, `Lrpn_cls`) must be enclosed in `\texttt{...}`.
- **Dashes & Ranges**: En dash (`--`) for numerical ranges ($1.5$--$2.5\,\mathrm{m/s}$, $K \in \{1, 5, 10, 15\}$). Em dash (`---`) with no spacing for parenthetical thought breaks.
- **Number & Unit Spacing**: Thin space (`\,`) between numerical values and physical units ($100\,\mathrm{ms}$, $1.5\,\mathrm{m/s}$, $21.4\,\mathrm{FPS}$). Percent signs written as `\%`.

