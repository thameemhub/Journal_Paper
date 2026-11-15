# C-label inventory (Step 1, report only, nothing edited)

Date: 2026-11-15. Source state: manuscript commit `df856c6`, project commit `3a67bf2`. PDFs scanned: the current pdfLaTeX draft and the current Tectonic build of the same source.

## Result in brief

| | Count |
|---|---|
| Change labels C1 to C7 printed in running text and captions | **21** label tokens, on 14 source lines of one file |
| Numbered markers drawn in figures | **13** (Fig. 2: six, Fig. 3: seven) |
| "Cn Change Marker" legend entries printed | **6** (Figs. 2, 3, 8, 10, 11, 17), from 3 places in the figure sources |
| Other printed phrases from your pattern list | 12 (Table A) plus two more legend entries in Fig. 3 |
| Pages of the PDF with at least one hit | **8**: pages 9, 10, 11, 12, 19, 22, 23, 42 |
| **Hits inside protected content** | **0** |

1. **Everything printed is in Section 4.2, Section 4.3, the captions of Fig. 2 and Fig. 3, and six figure graphics.** The abstract, introduction, results, ablation, discussion, conclusion, declarations, biography, references, all tables, all table notes, all equations and Algorithm 1 have no hit.
2. **Nothing is in protected content**, so there is nothing to add to `OUT_OF_SCOPE_NOTES.md`.
3. **The project has no cover files** (no cover letter, highlights or separate abstract file), so none was searched.
4. Both PDFs give the same result: 34 printed C1-C7 tokens (21 in text, 13 in figures) and 6 "Cn".

### Patterns with no printed hit

"Change Delta" (those exact words), "numbered marker", "seven synchronized", "adaptation vectors": 0 in the text and in both PDFs. The nearest matches are the Fig. 3 legend entry "Architectural Delta" (Table B) and one source comment, "Synchronized markers C1 to C7", in `fig3_change_map.tex` line 13 (Table C, not printed).

## What the figures contain now

| Figure | Page | Source file | Numbered markers | Legend |
|---|---|---|---|---|
| Fig. 2 | 10 | `fig2_proposed_extreme_rcnn.tex` | C1, C2, C3, C4, C5, C7 (no C6) | own legend: "Cn Change Marker" |
| Fig. 3 | 10 | `fig3_change_map.tex` | C1 to C7, one on each connector | own legend: "Cn Change Marker", "Baseline Block", "Proposed Block", "Architectural Delta", "New Module" |
| Fig. 8 | 19 | `fig3_loss_flow.tex` | none | shared legend macro: "Cn Change Marker" |
| Fig. 10 | 22 | `fig1_pipeline_overview.tex` | none | shared legend macro |
| Fig. 11 | 23 | `fig5_dataset_splits.tex` | none | shared legend macro |
| Fig. 17 | 42 | `fig6_deployment_pipeline.tex` | none | shared legend macro |

Figs. 1, 4, 5, 6, 7 and 9 have no marker and no "Cn" entry. Current look: `png\step1_p10_fig2_fig3_current.png`, `png\step1_p19_fig8_legend_current.png`.

## Points for your decision before the later steps

1. **Figs. 2 and 3 also have the "Cn Change Marker" legend entry.** Your Step 4 names the legend entry for Figs. 8, 10, 11 and 17 only. I assume it goes from Figs. 2 and 3 as well, since no marker will be left to explain. Please confirm.
2. **Fig. 3 legend: "Architectural Delta" and "New Module".** These explain the solid and the dashed red connectors, which you want kept. They contain no C-label. I would leave both entries as they are unless you say otherwise.
3. **Figs. 8, 10, 11 and 17 share one legend macro** (`\drawUnifiedLegend` in `figstyle.tex`, lines 305-306). One edit there changes all four. The entry sits in the middle of the second row, between "Pairwise Metric" and "Defect Box", so "Defect Box" has to move left to close the gap.
4. **The red colour `cMarkerRed` must stay** in `figstyle.tex`: the Fig. 3 connectors use it (16 drawing commands). The three marker styles and the two other marker colours can go once the markers are gone; I will confirm that nothing else uses them at that point.
5. **Label keys and one file name contain "change_map"**: `fig:change_map`, `subsec:change_mapping`, `figures/fig3_change_map.pdf`. None is printed. You said to keep the label key; I will also keep the other two unless you want them renamed.
6. **Look-alikes (Table D).** `$C_2$ through $C_5$` (Section 4.1), `$C_1$--$C_5$` (Algorithm 1 line 8 and Section 8.1) are the names of ResNet stages. They are not change labels and will not be touched. In Fig. 5, "FC1" and "FC2" are layer names.
7. **Wording to carry over unchanged in Step 2.** Section 4.3 now says "online semi-hard cosine triplet metric loss" and "a missing closure thread". Both stay as they are. The open questions on them (OT1/OT2 and Q8 in `AUTHOR_QUESTIONS.md`) stay logged.
8. **Value-integrity script.** Removing the labels removes 21 tokens that contain a digit (`C1` to `C7`). In Step 5 they will be listed one by one as the only expected differences.
9. **Not part of the paper, not touched:** the earlier manuscript versions in `manuscript\sections\` and `manuscript\sections_humanized\` (12 label tokens each), and the copies in `overleaf_upload_DRAFT_2026-11-15\` and `archive_old\`. The Overleaf folder is rebuilt in Step 5.

10. **Fig. 3 connectors are drawn in two pieces**, from the top block to the marker and from the marker to the bottom block (`fig3_change_map.tex`, lines 94-125). If only the marker is removed, each connector has a gap in the middle. The smallest fix is to draw each connector as one line from the top block to the bottom block, with the same colour, width, dash pattern and arrow head. I will show it to you in Step 4 before applying.

One remark outside this task: the last sentence of Section 4.2 says the design "ensures orthogonal gradient propagation and sharp categorical boundaries". It has no C-label, so it is not in the inventory, and your rewrite rules cover Section 4.3 only. I have not touched it.

## Full inventory

"Text" shows the source line around the hit. A line with several hits has one row per hit.

### Table A. Printed text in the section files (25 hits)

All in `sections_rewritten/04_proposed_methodology.tex`. No other section file, the main file (title, abstract, keywords, biography) or `references.bib` has a hit.

| # | Line | Where | Kind | Pattern | Text |
|---|---|---|---|---|---|
| A1 | 32 | Fig. 2 caption | caption | red marker | ...0.3$), and a Conv-4 regression head for tight boundary localization. Red markers (\textsf{C1}--\textsf{C7}) denote specific adaptation mechanisms rela... |
| A2 | 32 | Fig. 2 caption | caption | C-label | ...Conv-4 regression head for tight boundary localization. Red markers (\textsf{C1}--\textsf{C7}) denote specific adaptation mechanisms relative to the baseline.}... |
| A3 | 32 | Fig. 2 caption | caption | adaptation mechanisms | ...localization. Red markers (\textsf{C1}--\textsf{C7}) denote specific adaptation mechanisms relative to the baseline.}... |
| A4 | 36 | Section 4.2, paragraph 2, last sentence | body text | red marker | ...while the \textbf{Conv Head} predicts bounding-box adjustments $b_i$. Red markers \textsf{C1}--\textsf{C5} and \textsf{C7} indicate our changes to the... |
| A5 | 36 | Section 4.2, paragraph 2, last sentence | body text | C-label | ...extbf{Conv Head} predicts bounding-box adjustments $b_i$. Red markers \textsf{C1}--\textsf{C5} and \textsf{C7} indicate our changes to the baseline; the two-stage training schedule... |
| A6 | 36 | Section 4.2, paragraph 2, last sentence | body text | C-label | ...ndicate our changes to the baseline; the two-stage training schedule (\textsf{C6}) is described in Section~\ref{subsec:training_schedule} and Fig.~\ref... |
| A7 | 41 | Fig. 3 caption | caption | change map | ...\caption{Architectural change map aligning baseline Faster R-CNN modules (top row) with the correspondi... |
| A8 | 41 | Fig. 3 caption | caption | change marker | ...(top row) with the corresponding Extreme R-CNN modules (bottom row). Change markers \textsf{C1} through \textsf{C7} indicate modified blocks and newly in... |
| A9 | 41 | Fig. 3 caption | caption | C-label | ...the corresponding Extreme R-CNN modules (bottom row). Change markers \textsf{C1} through \textsf{C7} indicate modified blocks and newly introduced loss objectives.}... |
| A10 | 41 | Fig. 3 caption | caption | modification, labeled | ...(bottom row). Change markers \textsf{C1} through \textsf{C7} indicate modified blocks and newly introduced loss objectives.}... |
| A11 | 49 | Section 4.3 heading | heading | change map | ...\subsection{Architectural Alignment and Change Mapping}... |
| A12 | 51 | Section 4.3, paragraph 1 | body text | modification, labeled | ...ounterpart in our adaptation (bottom row). Each vertical connector is one modification, labeled \textsf{C1} through \textsf{C7}, so the figure shows which c... |
| A13 | 51 | Section 4.3, paragraph 1 | body text | C-label | ...on (bottom row). Each vertical connector is one modification, labeled \textsf{C1} through \textsf{C7}, so the figure shows which components are kept, which are modified, a... |
| A14 | 53 | Section 4.3, lead-in to the list | body text | seven changes | ...The seven changes in Fig.~\ref{fig:change_map} are:... |
| A15 | 55 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C1}] \textbf{Backbone Architecture (Single to Dual-Branch):} The baseline... |
| A16 | 56 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C2}] \textbf{Target Taxonomy (Generic to Bottle Defects):} The baseline u... |
| A17 | 57 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C3}] \textbf{RoI Predictor Heads (Shared to Decoupled):} The baseline use... |
| A18 | 58 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C4}] \textbf{Metric Learning Branch (Added Triplet Loss):} The baseline r... |
| A19 | 59 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C5}] \textbf{Intermediate Distillation (Added Hint Loss):} The baseline h... |
| A20 | 60 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C6}] \textbf{Training Schedule (1-Stage to Staged AdamW):} The baseline u... |
| A21 | 61 | Section 4.3, list item | body text (list item label) | C-label | ...\item[\textsf{C7}] \textbf{Sample Synthesis (Added Zero-Padded Placement):} The baselin... |
| A22 | 64 | Section 4.3, last paragraph | body text | C-label | ...e-tuning and shared heads are insufficient here. By decoupling heads (\textsf{C3}) and introducing metric clustering (\textsf{C4}), the network acquire... |
| A23 | 64 | Section 4.3, last paragraph | body text | C-label | ...By decoupling heads (\textsf{C3}) and introducing metric clustering (\textsf{C4}), the network acquires the requisite sensitivity to resolve fine-grai... |
| A24 | 64 | Section 4.3, last paragraph | body text | C-label | ...g shared representations. Concurrently, base-gated hint distillation (\textsf{C5}) and staged optimization (\textsf{C6}) prevent catastrophic degradati... |
| A25 | 64 | Section 4.3, last paragraph | body text | C-label | ..., base-gated hint distillation (\textsf{C5}) and staged optimization (\textsf{C6}) prevent catastrophic degradation of base-class packaging accuracy, e... |

### Table B. Printed labels and legend entries in the figure sources (37 hits)

| # | File | Line | Figure | Kind | Text |
|---|---|---|---|---|---|
| B1 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 22 | Fig. 2 | figure label | `change_marker_h` |
| B2 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 22 | Fig. 2 | figure label | `\textsf{C2}` |
| B3 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 28 | Fig. 2 | figure label | `change_marker_h` |
| B4 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 28 | Fig. 2 | figure label | `\textsf{C7}` |
| B5 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 44 | Fig. 2 | figure label | `change_marker_h` |
| B6 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 44 | Fig. 2 | figure label | `\textsf{C1}` |
| B7 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 64 | Fig. 2 | figure label | `change_marker_h` |
| B8 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 64 | Fig. 2 | figure label | `\textsf{C5}` |
| B9 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 92 | Fig. 2 | figure label | `change_marker_h` |
| B10 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 92 | Fig. 2 | figure label | `\textsf{C3}` |
| B11 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 104 | Fig. 2 | figure label | `change_marker_h` |
| B12 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 104 | Fig. 2 | figure label | `\textsf{C4}` |
| B13 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 140 | Fig. 2 | legend | `change_marker_h` |
| B14 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 140 | Fig. 2 | legend | `\textsf{Cn}` |
| B15 | `figures/src/fig2_proposed_extreme_rcnn.tex` | 141 | Fig. 2 | legend | `Change Marker` |
| B16 | `figures/src/fig3_change_map.tex` | 93 | Fig. 3 | figure label | `change_marker_h` |
| B17 | `figures/src/fig3_change_map.tex` | 93 | Fig. 3 | figure label | `\textsf{C1}` |
| B18 | `figures/src/fig3_change_map.tex` | 98 | Fig. 3 | figure label | `change_marker_h` |
| B19 | `figures/src/fig3_change_map.tex` | 98 | Fig. 3 | figure label | `\textsf{C2}` |
| B20 | `figures/src/fig3_change_map.tex` | 103 | Fig. 3 | figure label | `change_marker_h` |
| B21 | `figures/src/fig3_change_map.tex` | 103 | Fig. 3 | figure label | `\textsf{C3}` |
| B22 | `figures/src/fig3_change_map.tex` | 108 | Fig. 3 | figure label | `change_marker_h` |
| B23 | `figures/src/fig3_change_map.tex` | 108 | Fig. 3 | figure label | `\textsf{C4}` |
| B24 | `figures/src/fig3_change_map.tex` | 113 | Fig. 3 | figure label | `change_marker_h` |
| B25 | `figures/src/fig3_change_map.tex` | 113 | Fig. 3 | figure label | `\textsf{C5}` |
| B26 | `figures/src/fig3_change_map.tex` | 118 | Fig. 3 | figure label | `change_marker_h` |
| B27 | `figures/src/fig3_change_map.tex` | 118 | Fig. 3 | figure label | `\textsf{C6}` |
| B28 | `figures/src/fig3_change_map.tex` | 123 | Fig. 3 | figure label | `change_marker_h` |
| B29 | `figures/src/fig3_change_map.tex` | 123 | Fig. 3 | figure label | `\textsf{C7}` |
| B30 | `figures/src/fig3_change_map.tex` | 133 | Fig. 3 | legend | `change_marker_h` |
| B31 | `figures/src/fig3_change_map.tex` | 133 | Fig. 3 | legend | `\textsf{Cn}` |
| B32 | `figures/src/fig3_change_map.tex` | 134 | Fig. 3 | legend | `Change Marker` |
| B33 | `figures/src/fig3_change_map.tex` | 140 | Fig. 3 | legend | `Architectural Delta` |
| B34 | `figures/src/fig3_change_map.tex` | 142 | Fig. 3 | legend | `New Module` |
| B35 | `figures/src/figstyle.tex` | 305 | shared style file | legend (shared macro \drawUnifiedLegend) | `change_marker` |
| B36 | `figures/src/figstyle.tex` | 305 | shared style file | legend (shared macro \drawUnifiedLegend) | `\textsf{Cn}` |
| B37 | `figures/src/figstyle.tex` | 306 | shared style file | legend (shared macro \drawUnifiedLegend) | `Change Marker` |

### Table C. Hits that are not printed (54 hits)

Label keys, source comments, style definitions and colour names. They do not appear on any page. Listed so that Step 4 can clean them up.

| File | Kind | Count | Lines | What |
|---|---|---|---|---|
| `sections_rewritten/04_proposed_methodology.tex` | label key (not printed) | 5 | 40, 42, 50, 51, 53 | `change_map, change_mapping` |
| `figures/src/fig2_proposed_extreme_rcnn.tex` | comment (not printed) | 4 | 14, 116 | `C1-C5, C7, Change markers, markers` |
| `figures/src/fig3_change_map.tex` | comment (not printed) | 12 | 10, 13, 17, 90, 92, 97, 102, 107, 112, 117, 122 | `C1, C1 to C7, C2, C3, C4, C5, C6, C7, CHANGE MAP, CHANGE MARKERS, change map, markers` |
| `figures/src/fig3_change_map.tex` | drawing command (colour or style name, not printed) | 16 | 94, 95, 99, 100, 104, 105, 109, 110, 114, 115, 119, 120, 124, 125, 139, 141 | `cMarkerRed` |
| `figures/src/figstyle.tex` | style definition (not printed) | 11 | 41, 42, 43, 143, 144, 148, 149, 233, 234 | `cMarkerFill, cMarkerRed, cMarkerText, change_marker, change_marker_base, change_marker_h` |
| `figures/src/figstyle.tex` | comment (not printed) | 6 | 41, 42, 43, 138, 139, 312 | `Change Marker, Change marker, change markers, marker` |

### Table D. Look-alikes that are NOT change labels (3 places, do not touch)

`C` with a subscript is the standard name of a ResNet stage. It is set in math italic, not in the sans-serif font of the change labels.

| File | Line | Text | Inside |
|---|---|---|---|
| `sections_rewritten/04_proposed_methodology.tex` | 15 | `$C_2$ through $C_5$` | body text |
| `sections_rewritten/04_proposed_methodology.tex` | 291 | `$C_1$--$C_5$` | algorithm, algorithmic |
| `sections_rewritten/08_ablation_study.tex` | 12 | `$C_1$--$C_5$` | body text |

### PDF text layer: `A/main_ijprai_rewritten.pdf`

| Page | C1-C7 tokens | "Cn" | Phrases |
|---|---|---|---|
| 9 | 4 | 0 | Red markers |
| 10 | 17 | 2 | Change Marker x2, Change markers, change map, Architectural Delta, New Module, Red markers, adaptation mechanisms, modified blocks |
| 11 | 8 | 0 | Change Mapping, seven changes, one modification |
| 12 | 5 | 0 |  |
| 19 | 0 | 1 | Change Marker |
| 22 | 0 | 1 | Change Marker |
| 23 | 0 | 1 | Change Marker |
| 42 | 0 | 1 | Change Marker |
| **Total** | **34** | **6** | |

### PDF text layer: `build_rewritten/main_ijprai_rewritten.pdf`

| Page | C1-C7 tokens | "Cn" | Phrases |
|---|---|---|---|
| 9 | 4 | 0 | Red markers |
| 10 | 17 | 2 | Change Marker x2, Change markers, change map, Architectural Delta, New Module, Red markers, adaptation mechanisms, modified blocks |
| 11 | 8 | 0 | Change Mapping, seven changes, one modification |
| 12 | 5 | 0 |  |
| 19 | 0 | 1 | Change Marker |
| 22 | 0 | 1 | Change Marker |
| 23 | 0 | 1 | Change Marker |
| 42 | 0 | 1 | Change Marker |
| **Total** | **34** | **6** | |

## How the search was done

`layout_tools/c_label_inventory.py` and `c_label_inventory_md.py`; raw output in `c_label_inventory.json`.

- **Files:** `main_ijprai_rewritten.tex` (title, abstract, keywords, biography), the 13 files in `sections_rewritten\` (all captions and table notes), `references.bib`, `cmex-tounicode.tex`, and all 20 files in `figures\src\`.
- **Patterns:** C1 to C7 in every written form (`\textsf{C1}`, bare `C1`, ranges with `--`, `-`, an en dash, "through", "to", "and"), `Cn`, "change marker", "change map" and "change mapping", "change delta" and "architectural delta", "red marker", "numbered marker", any other "marker", "seven changes", "seven synchronized", "adaptation vectors", "adaptation mechanisms", "one modification", "modified blocks", "New Module", and the style and colour names `change_marker*` and `cMarker*`.
- **PDF text layers:** every `C` followed by 1 to 7 or `n`, and the phrases above, on all 48 pages of both PDFs. This also reads the text inside the embedded figure PDFs.
- **Table B counts a marker line twice**, once for the style name `change_marker_h` and once for the label. The 37 hits are on 20 source lines and stand for 13 markers and 5 legend entries.

**Stopped here. Nothing was edited. Waiting for your approval before Step 2.**
