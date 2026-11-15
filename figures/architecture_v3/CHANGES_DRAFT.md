# Changes, architecture_v3 (DRAFT, 2026-11-15)

- All 16 TikZ figure sources (Figs. 1-11, 17) in manuscript_r15_DRAFT now load figref_v3.tex (= architecture_v3/figref.tex). Old sources and PDFs archived with SHA-256 in archive_old/figures_before_r15/ (ARCHIVE_LOG.md here).
- Style only, by role (STYLE_SPEC.md): trapezoid backbones, stacked-slab FPNs, pink RPN, pentagon RoI, blue heads, dashed square loss boxes, peach synthesis steps, coloured output tags; frozen = double outline, trainable = single outline; legend swatches redrawn to match (labels unchanged).
- Content: no block, arrow, label, number or symbol added or removed (word lists identical per figure; node and draw commands unchanged except style keys, see layout_tools/r15v3_restyle.py).
- Captions: none changed (no caption became wrong). Prose, tables, equations, algorithm, references, declarations, biography: unchanged (integrity PASS).
- F1 (Fig. 17 belt speed) open and untouched. F4, F5, F6, F8, F11 were applied in round 14 at the user approval and are kept as they are.
- r15 decision 1 (layout only, no content change): Fig. 7a D_ap label moved 1.4 mm off its arrow; Fig. 10 Fail label anchored to end left of the dashed Fail path (label and path kept). Logged as layout fixes; no caption change.
