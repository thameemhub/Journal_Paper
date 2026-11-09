# Layout changelog, group 3 (non-result diagrams: Figs. 1–11 and 17), 2026-11-09

Manuscript commits:
- `849a586`: all 16 in-scope diagram sources and `figstyle.tex` redrawn at final size
- `61a440d`: legend "Cn" marker size and the Fig. 6(a) connector

Tools (project repo): `layout_tools/redraw_diagrams.py`, `fix_fig2.py`, `fix_figs_batch2.py`, `fix_figs_batch3.py`, `fix_fig10_17.py`, `fix_fig17_label.py`, `contact_sheet.py`.
PNGs in `png/`: `*_before.png` / `*_v1..v3.png` (iterations), `sheetA–F.png` (contact sheets), `round3_after_pNN.png` (final pages), `montage1.png`, `montage2.png` (all 12 diagram pages), `legend_after_fix.png`, `fig6a_after_fix.png`.

## Method

| Change | Detail | Reason |
|---|---|---|
| Final-size canvas | Every top-level `tikzpicture` gets `[scale=0.794, transform shape]`. Full-width diagrams now come out 360.1 pt wide (was 453.5 pt), half-width panels 172.9 pt (was 217.7 pt). The `\includegraphics[width=\textwidth]` calls are unchanged, so each diagram is included at 100 %. | Audit §5: every diagram was shrunk to 79 % on inclusion, so 5–8 pt labels printed at 4.0–6.3 pt |
| Minimum font | Every `\fontsize{a}{b}` with a < 8.9 pt is raised to 8.9 pt (leading scaled in proportion), in the diagram sources and in `figstyle.tex`. 8.9 pt × 0.794 = 7.07 pt printed. | ≥ 7 pt printed text (Task C) |
| Token sizes | `token_in` 6.0 → 8.0 mm, `token_in_h` 5.1 → 7.2 mm | "RoI" no longer clipped at the larger font |
| Legends | Unified legend (Figs. 2, 8, 10, 11, 17) set on two rows: same seven entries, same order. The legend "Cn" marker is no longer scaled to 0.85 (it printed at 5.98 pt). Baseline legend (Fig. 1) respaced and centred. | At ≥ 7 pt the seven entries do not fit on one row; audit noted "Pairwise Metric" running into the marker and "Change Marke[r]" clipped |

No label, caption or legend text was changed. Check: node and label strings in all 18 changed sources were compared against baseline `9075888`. The only difference is the `\fontsize` inside the Fig. 3 row labels ("Baseline Faster R-CNN", "Proposed Extreme R-CNN"); the words are identical.

## Per figure

| Fig. | Source | Before (audit §5) | After |
|---|---|---|---|
| 1 | `fig1_faster_rcnn_baseline` | smallest label 4.8 pt | 7.04 pt; legend respaced; RoI token enlarged |
| 2 | `fig2_proposed_extreme_rcnn` | 4.0 pt; "RoI" clipped ("Ro"); p_i(c), b_i clipped at right edge; stream titles about 5 pt | 7.04 pt; RoI whole; outputs inside the canvas; stream titles 7.04 pt |
| 3 | `fig3_change_map` | 4.8 pt; row labels about 5 pt; box labels touching borders | 7.04 pt; regular-weight box labels, wider column step, two-row legend |
| 4a/b | `fig_supp4a/4b` | 4.8 pt | 7.04 pt; boxes 3 and 4 separated, box 4 inside the frame |
| 5a/b | `fig_supp1a/1b` | 4.0 pt | 7.04 pt; panel title clear of Triplet Loss box; RoI token enlarged |
| 6a/b | `fig_supp2a/2b` | 6.0 / 4.0 pt | 7.04 pt. **6a:** both input connectors now fork from the image's right edge. Before, the line to Student Backbone ran through the "Input" label. |
| 7a/b | `fig_supp3a/3b` | 4.0 pt | 7.04 pt; 7b labels moved off the arrows |
| 8 | `fig3_loss_flow` | 4.4 pt | 7.04 pt; the two containers separated; "Backprop" above its arrow |
| 9 | `fig_supp5_training_schedule` | 5.6 pt | 7.04 pt; two-row legend, centred |
| 10 | `fig1_pipeline_overview` | 4.4 pt; legend overlaps; "Pass" touching "Deploy TFA"; dashed Fail path through the panel (b) title | 7.04 pt; legend on two rows; Fail path and panel (b) title separated; "Pass" clear |
| 11 | `fig5_dataset_splits` | 4.4 pt | 7.04 pt |
| 17 | `fig6_deployment_pipeline` | 4.4 pt; legend overlaps; "Timeout" on the dashed arrow | 7.04 pt; "Timeout" above the arrow; "Defect Confirmed" moved off the container edge (two lines, same words). The legend still lists items not drawn here (content, unchanged; see audit §5). |

**Printed sizes (measured in the figure PDFs):** all regular text is 7.04–7.12 pt (9.49 pt for the Fig. 8 Σ). Only math subscripts and superscripts are smaller (4.75–6 pt: i, ap, an, base, novel, conf, delay, syn, …). They follow TeX's script size for 7 pt text and were not enlarged.

## Verification
- **Build:** Tectonic, 0 errors, 0 undefined references or citations, 48 pages (unchanged). Figure, table, algorithm and equation numbering unchanged.
- **Placement:** Figs. 1–11 and 17 on pp. 8, 10, 11, 13, 14, 16, 18, 19, 20, 22, 23 and 42, the same pages as after group 2.
- **Value integrity** (`layout_integrity.py`, baseline `9075888`): **PASS** (`integrity_after_round3.txt`). Running-text numbers identical; 13 tables' cells identical (the approved "License" exception only); Tables 6–13 and Figs. 12–16 byte-identical.
- **Overfull boxes** (`diag_overfull.py`): 0 overfull \hbox, 0 underfull \hbox. The 183 overfull \vbox are the class's per-page crop-mark artefacts already described in the audit (§7).
- **Visual check:** contact sheets at 200 dpi and all 12 pages at 110 dpi (`montage1.png`, `montage2.png`). No clipped labels, no text touching a box border or crossing a line, and legends are readable.

## Not changed / still open
- The large white gap below Fig. 2 on p. 10 (float placement; audit §7) is untouched in this group.
- Photos in the diagrams are colour thumbnails (template: black-and-white photographs only). Not changed.
- T4 (`TABLE_FLAGS.md`): Fig. 17 says 1.2 m/s, the text says 1.5 m/s at 600 BPM. Content, so frozen.
