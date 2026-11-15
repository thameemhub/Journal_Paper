# Plan, architecture_v3 (DRAFT, 2026-11-15)

Scope (/fig:scope): Figs. 1-11 and 17 (16 TikZ sources) in manuscript_r15_DRAFT. Out of scope: Figs. 12-16, tables, equations, algorithm, references, declarations, biography.
Environment (/fig:probe-environment, read-only): Python 3.10 with PyMuPDF and Pillow; pdfLaTeX (portable TinyTeX), Tectonic. Nothing installed.
Render stack (/fig:select-render-stack): not a data plot; TikZ standalone + pdfLaTeX chosen (the suite's Python stacks do not apply).
Style (/fig:style): STYLE_SPEC.md, figref.tex (role-based mapping, table 2.2).

Method per figure:
1. Copy the current source; change only style keys by exact substitutions (r15v3_restyle.py). Coordinates, nodes, arrows and labels stay.
2. Build at final size (r13_build.py, 400 dpi). Visual audit of the PNG; at most two refinement rounds (style-file or spacing only).
3. QC (r15v3_figure_qc.py): PDF/SVG/PNG/grayscale, content checklist (word lists), smallest text and stroke, text layer, BEFORE vs AFTER sheet.
4. Integrate (r15v3_integrate.py): archive old source/PDF with hashes, build in the copy, Tectonic + pdfLaTeX, integrity, text-layer scans, leftover search, Overleaf folder.
5. PROGRESS.md line, commit before and after.

Order: Fig. 2 (pilot), then 3, 9, 6, 5, 7, 4, 1, 10, 11, 8, 17.
Stop conditions: task section 7.
