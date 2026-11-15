# Step 2 applied; Step 3 proposal and a preview of Steps 3 and 4 (draft, 2026-11-15)

## Part 1. Step 2 is applied

| | |
|---|---|
| Change | Section 4.3 replaced by the approved text, with "but spatially critical" cut ("...which are visually subtle.") |
| Heading and label | "Differences from the Baseline", `\label{subsec:change_mapping}` |
| Ten math expressions | byte-identical, checked before writing (`layout_tools/apply_section_4_3.py`) |
| Other bytes of the file | unchanged (checked) |
| Commits | before: project `ebdf8c2`, manuscript `df856c6`. After: manuscript `33366fd`, project `af12fa7` |
| Builds | Tectonic and pdfLaTeX: 48 pages, 0 errors, 0 undefined references, figure, table and equation numbers unchanged |
| Value integrity | **PASS** (`integrity_after_S2.txt`). One expected difference, logged in the script as an approved exception: the token `1` of "1-Stage". Tables 6-13 and Figs. 12-16 byte-identical |
| Draft PDF after Step 2 | `main_ijprai_rewritten_pdflatex_step2_DRAFT_2026-11-15.pdf` |

**What moved.** Section 4.3 is now shorter on the page, so the text from page 11 to page 24 moved up. Two floats changed page: **Fig. 4 moved from page 13 to page 12, and Fig. 7 from page 18 to page 17.** Table 3 sits 17 pt lower on page 24. Every label keeps its number. Page 24 onwards ends at the same place, and the paper still has 48 pages. I looked at pages 7 to 24 (`png\sheets_step2\`). One thing to note: on page 21 there is now about three lines of extra space between Algorithm 1 and the paragraph below it. The class stretches the space on a page that is short of text. I did not change anything for it.

## Part 2. Step 3 proposal (NOT applied to the manuscript)

All four edits are in `sections_rewritten/04_proposed_methodology.tex`. They change no number (checked: 0 numbers added or removed). The edits are stored exactly in `layout_tools/step3_text_edits.py`; each "before" string occurs exactly once.

### S3-1. Fig. 2 caption, last sentence

| Before | After |
|---|---|
| ...and a Conv-4 regression head for tight boundary localization. Red markers (C1–C7) denote specific adaptation mechanisms relative to the baseline. | ...and a Conv-4 regression head for tight boundary localization. |

The sentence is deleted. After Step 4 Fig. 2 has no markers and no other mark of difference from the baseline (the colors show frozen and trainable parts, as the legend says), so there is nothing left for the sentence to describe. The rest of the caption is unchanged.

### S3-2. Section 4.2, second paragraph, last sentence

| Before | After |
|---|---|
| Red markers C1–C5 and C7 indicate our changes to the baseline; the two-stage training schedule (C6) is described in Section 4.9 and Fig. 9. | Fig. 3 compares these components with their baseline counterparts, and the two-stage training schedule is described in Section 4.9 and Fig. 9. |

Source: `Fig.~\ref{fig:change_map} compares these components with their baseline counterparts, and the two-stage training schedule is described in Section~\ref{subsec:training_schedule} and Fig.~\ref{fig:training_schedule}.`

### S3-3. Fig. 3 caption

| Before | After |
|---|---|
| Architectural change map aligning baseline Faster R-CNN modules (top row) with the corresponding Extreme R-CNN modules (bottom row). Change markers C1 through C7 indicate modified blocks and newly introduced loss objectives. | Baseline Faster R-CNN modules (top row) aligned with the corresponding Extreme R-CNN modules (bottom row). Solid connectors mark modified blocks, and dashed connectors mark new modules. |

This describes what Fig. 3 shows after Step 4. The two kinds of connector are the two entries you kept in its legend, "Architectural Delta" (solid) and "New Module" (dashed). The words "change map" no longer print.

### S3-4. Section 4.2, last sentence (calibrated wording, your extra item)

| Before | After |
|---|---|
| By routing classification through a TwoMLP block paired with cosine hyperspherical normalization and metric triplet learning, while assigning regression to a dedicated four-layer convolutional sub-network, Extreme R-CNN ensures orthogonal gradient propagation and sharp categorical boundaries. | Extreme R-CNN routes classification through a TwoMLP block paired with cosine hyperspherical normalization and metric triplet learning, and assigns regression to a dedicated four-layer convolutional sub-network. This split is intended to provide orthogonal gradient propagation and sharp categorical boundaries. |

"ensures" becomes "is intended to provide": weaker. Same technical terms, no new reason. The 37-word sentence becomes two sentences of 25 and 13 words.

### Every other C-label token

After Step 2, the text has **8** C-label tokens left, all covered by S3-1 to S3-3:

| Line | Where | Tokens | Handled by |
|---|---|---|---|
| 32 | Fig. 2 caption | C1, C7 | S3-1 |
| 36 | Section 4.2 | C1, C5, C7, C6 | S3-2 |
| 41 | Fig. 3 caption | C1, C7 | S3-3 |

No other section file, caption, table note, the abstract or the main file has one (Step 1 inventory). The 13 markers and 6 "Cn" legend entries in the figures are Step 4. Not touched: the ResNet stage names `$C_2$ through $C_5$` and `$C_1$--$C_5$`, "FC1" and "FC2" in Fig. 5, and the internal names `fig3_change_map.pdf`, `fig:change_map`, `subsec:change_mapping`.

## Part 3. Preview of the whole paper with Steps 3 and 4 (NOT applied to the manuscript)

You asked me to stop after preparing Step 3, and also for the path of the complete revised paper. To give you both, I built the complete revision **in a separate copy** (`working\preview_r12\`). The manuscript and its figure files are untouched; nothing of Steps 3 and 4 is committed to it.

**Preview PDF:** `main_ijprai_rewritten_pdflatex_PREVIEW_steps3-4_DRAFT_2026-11-15.pdf` in this folder.

### Step 4 as built in the preview

Before and after PNGs at 200 dpi: `png\step4\step4_<Fig>_before_top_after_bottom.png` for Fig2, Fig3, Fig8, Fig10, Fig11 and Fig17. The source edits are in `layout_tools/step4_figure_edits.py`.

| Figure | Change | Check |
|---|---|---|
| Fig. 2 | six markers and the "Cn Change Marker" entry removed; Defect Box moved into the gap; legend shortened and centred | text objects 35 to 27, exactly the six labels and the legend entry. The three stream boxes are **identical in size** (0.00 pt). Their size was set by the markers, so the markers were replaced by invisible points at the markers' outer edges. Without that, the "Decoupled Heads" box shrank and its edge cut through p_i(c) and b_i |
| Fig. 3 | seven markers removed; each connector is now one continuous line from the top block to the bottom block, same colour, width, dash pattern and arrow head; "Cn Change Marker" removed; "Baseline Block" and "Proposed Block" aligned with the columns of "Architectural Delta" and "New Module"; legend shortened and centred | text objects 32 to 23, exactly the seven labels and the legend entry. Blocks and their wording unchanged |
| Figs. 8, 10, 11, 17 | shared legend: "Cn Change Marker" removed, Defect Box moved under "Data Flow" | text objects minus 2 each (only "Cn" and "Change Marker"); all dashed boxes identical (0.00 pt) |
| `figstyle.tex` | the three marker styles, two marker colours and their comments removed; nothing else used them (checked). `cMarkerRed` stays (Fig. 3 connectors) | |

All six figures were rebuilt with pdfLaTeX, as you asked: 0 errors, page boxes unchanged (360.1 pt wide, the text width). The smallest regular text stays 7.04 pt; 4.75 pt occurs only in subscripts, as before. No `\resizebox`, no text outlined, no hidden or white text. The only check that reports a label crossing a box edge (the "(" of p_i(c) in Fig. 2, and the "(b)" panel title in Fig. 10) reports the same in the current figures; neither is new.

**Fig. 3 connectors:** you asked to see this before it is applied. The preview shows it; I found no case where the connectors became unclear without the numbers, so I propose no further layout change.

### The preview PDF against the current draft (Step 2)

| Check | Result |
|---|---|
| Pages | 48 |
| Errors, undefined references | 0, 0 |
| Figure, table, equation numbers | unchanged; every label on the same page |
| Page breaks | only page 10 changes (the shorter Fig. 3 caption); page 11 onwards starts at the same word |
| Floats | Fig. 3 sits 12 pt higher on page 10; nothing else moves |
| C1-C7, "Cn", "Change Marker", "change map", "Red markers", "seven changes" in the text layer | **0** |
| Phrases that remain on purpose | "Architectural Delta" and "New Module" (Fig. 3 legend, kept by you); "modified blocks" and "new modules" (new Fig. 3 caption) |

Rendered pages: `png\preview_p09-11.png` (Sections 4.2 and 4.3, Figs. 2 and 3).

## If you approve

Steps 3 and 4 are applied to the manuscript with the same two scripts, the old figure PDFs are kept in `figures\old_pdf_before_2026-11-15_c_labels\`, both PDFs are rebuilt, and Step 5 runs: integrity script (only expected difference so far: the `1` of "1-Stage"), the pattern search in source and both PDFs, the sentence check of Section 4.3, the 120 dpi page check, and a new Overleaf folder with the `_DRAFT` suffix.

**Waiting for your approval of S3-1 to S3-4 and of the Step 4 figures.**
