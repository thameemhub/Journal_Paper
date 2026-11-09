# Layout changelog, group 1 (global fixes), 2026-11-09

Manuscript commits: before `9075888`, after `4a430a3`. Only `main_ijprai_rewritten.tex` (preamble) changed. Renders: `layout_png/round1_global_after/`.

| File / line | Change | Reason | Template rule |
|---|---|---|---|
| main L19–25 | Letter override (`\paperheight` 11in, `\paperwidth` 8.5in) commented out; `\paperheight{297mm}` and `\paperwidth{210mm}` set | A4 as in the template PDF. The class requests the `a4paper` option but never declares it, and Tectonic's default is Letter, so removing the override alone left the page at Letter (verified: 215.9 × 279.4 mm). A4 therefore has to be set explicitly. | Template PDF is A4 (210 × 297 mm); `ws-ijprai.cls:34` `\ExecuteOptions{a4paper,…}` |
| main L76–78 | `\renewcommand{\rmdefault}{lmr}` | Restores bold and italic. The class's `cmr` has no bold or italic shapes in XeTeX's TU encoding. | Class fonts: `\sectionfont` bold, `\rhfont` italic, `\affiliationfont` italic, `\titlefont` bold |
| main L80–82 | `\def\wsdraftnote{}`, with a comment saying how to restore the stamp | Removes the draft stamp "date time main\_ijprai\_rewritten" | Author decision (Q2) |
| main L96 (title) | `\\` tried and reverted | The title needs three lines at 10 pt bold either way, so the break changed nothing | n/a |

## Verification
- **Build:** Tectonic, 0 errors, 0 undefined references or citations.
  - The 4 `Font shape TU/cmr/... undefined` warnings are gone.
  - Other warnings are unchanged: algorithm.sty fonts, `.bbl` notes, rerun note, `wrapfig` and caption-package notices.
- **Fonts now embedded:** LMRoman10 Regular, Bold, Italic and BoldItalic (plus 7/8/9 pt cuts). Headings, `\textbf`, `\textit`, affiliations and running heads render correctly.
- **Page size:** 210.0 × 297.0 mm (A4). **Page count:** 47 before, 48 after.
  - The font change (bold headings, italic class names) accounts for the extra page.
  - Figure, table, algorithm and equation numbering is identical to the baseline.
  - Float pages moved by at most one page (e.g., Fig. 2 p.9 → p.10, Table 4 p.25 → p.26).
- **Value integrity** (`layout_tools/layout_integrity.py 9075888`): PASS.
  - Running-text numbers are identical.
  - All 13 tables' cells are identical row by row.
  - Tables 6–13 and Figs. 12–16 are byte-identical.
- **Diagnostic build** (`layout_tools/diag_overfull.py`): 0 overfull \hbox and 0 underfull \hbox. The per-page class \vbox artefacts are unchanged; one value changed with the A4 height (726.25 → 717.14 pt).
- **Visual check:** pp. 1, 2, 3, 15, 25 and 48.
  - Stamp gone; title, headings and bold labels bold; affiliations, *no-cap* and running heads italic.
  - **New regression:** the bold title now takes three lines, so the last keyword line ("feature hint distillation; metric learning.") moves to the top of p. 2. See the question in the report.

## pdfLaTeX compatibility (checked by inspection; pdfLaTeX is not installed)
- **Packages:** every preamble package is pdfLaTeX-compatible (xcolor, booktabs, multirow, array, tabularx, pifont, tikz, algorithm, algorithmic, url, hyperref, caption, subcaption). No `fontspec`, `unicode-math` or engine-specific commands.
- **Input:** no non-ASCII characters in `main_ijprai_rewritten.tex`, `sections_rewritten/*.tex`, `notation.tex` or `tablestyle.tex`.
- **Fonts:** `lmr` under pdfLaTeX uses the `lm` package's `.fd` files, which are standard in TeX Live and MiKTeX (Overleaf included).
- **Graphics:** all figures are PDF, PNG or JPG, which pdfLaTeX supports.
- **Line breaks:** a pdfLaTeX build may break some lines differently from XeTeX, so the page count should be re-checked on the first pdfLaTeX build.

## Not done
- **Running head (item 4):** the AUTHOR field was not filled in, so the author string ("M. T. S. Mohammed, L. N. and S. V. George") and title-page names are unchanged.
