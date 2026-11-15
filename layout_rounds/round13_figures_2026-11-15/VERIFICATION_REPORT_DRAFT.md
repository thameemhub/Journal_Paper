# Round 13 verification report: redrawn Figs. 1-11 and 17 (draft of 2026-11-15)

**Current draft PDF:** `C:\Journal_Paper\layout_rounds\round13_figures_2026-11-15\main_ijprai_rewritten_pdflatex_r13_DRAFT_2026-11-15.pdf`
**Overleaf folder:** `C:\Journal_Paper\overleaf_upload_r13_DRAFT_2026-11-15\` (49 files; compiles alone with 0 errors under both job names; every page identical to the draft PDF)

## Commits

| Group | Manuscript | Project |
|---|---|---|
| start | `8adbd46` | `d141003` |
| working copy, checks and tools | | `8ba93fa` |
| pilot, Fig. 2 | `7bec964` | after it |
| batch 1, Figs. 1, 3, 4, 5 | `1f42795` | after it |
| batch 2, Figs. 6, 7, 8, 9 | `33053cb` | after it |
| batch 3, Figs. 10, 11, 17 | `6670b5e` | after it |
| reports | | `07bdde8` and the commit adding this report |

Old sources and PDFs of all 16 figure files: `archive_old\figures_before_round13_2026-11-15\`. Old draft PDF and old Overleaf folder: `archive_old\`. All moves are logged with SHA-256 in `ARCHIVE_LOG.md`. Each integrated PDF was checked to be identical, in pixels and text, to the version reviewed in the working copy.

## 1. Builds

| Check | Tectonic | pdfLaTeX |
|---|---|---|
| Pages | 48 | 48 |
| Errors / undefined references or citations | 0 / 0 | 0 / 0 |
| Warnings | the same two as before (class name, `caption` package) | the same two as before |
| Figure, table, equation numbers | unchanged (98 labels) | unchanged |
| Same page for every label in both engines | yes | yes |

**What moved:**
- **Fig. 1** is 21.8 mm shorter: the empty band is gone and its height went from 58.8 to 37.0 mm. **Fig. 10** is 2.8 mm shorter.
- Pages 1-7 are unchanged (identical rendering). From page 8 on the text moves up, and these labels changed page:

| Float or label | Before | After |
|---|---|---|
| Fig. 2 | p. 10 | p. 9 |
| Fig. 5 (and 5a, 5b) | p. 14 | p. 13 |
| Table 1 | p. 15 | p. 14 |
| Table 5 | p. 27 | p. 26 |
| Fig. 12 | p. 31 | p. 30 |
| Fig. 15 | p. 39 | p. 38 |
| Eq. (15), Sections 4.8 and 4.10, and some equations and subsections | | one page earlier |

All other floats are on the same page; some sit a few points higher. Raw output: `compare_pages_DRAFT.txt`.

## 2. Value integrity

**PASS** (`integrity_after_R13.txt`). No number, table cell, citation key or label in the text changed (no `.tex` file outside `figures\src` was touched in this round). Tables 6-13 and Figs. 12-16: all 13 byte-identical in source.

## 3. Text layer of both PDFs

`textlayer_scan_DRAFT.txt`

| Check | pdfLaTeX | Tectonic |
|---|---|---|
| White, invisible, transparent characters | 0 | 0 |
| Off-page characters | 0 | 0 |
| Characters under 3 pt | 0 | 0 |
| U+FFFD, private-use characters | 0 | 0 |
| Tabs, control characters | 0 | 8, pages 16 and 27 (the known Flag 2 bracket glyphs of Eq. (15) and (20), present before this round) |
| Command fragments | 0 | 0 |
| Non-ASCII characters new compared with before | none | none |

All figure text is real text in Latin Modern / Computer Modern (Section 5).

## 4. Grayscale and contrast

`grayscale_check_DRAFT.txt`; grayscale renders of all 16 figure files in `png_grayscale\`.

- **Frozen against trainable:** double outline against single outline, and 0.06 apart in grey. Clearly visible in grayscale (checked on Figs. 2, 6a, 9, 10).
- **Loss boxes:** square corners and the darkest fill (0.83).
- **Data flow against loss link:** solid against dashed. **Modified against new module (Fig. 3):** solid against dashed.
- **Data, control and step fills** print almost alike in grey (0.91, 0.93, 1.00). Every one of these boxes is named by its text, and no legend relies on them.
- **Fig. 3:** Baseline Block and Proposed Block are 0.06 apart in grey. They are also separated by row and by the row labels.
- **Text contrast:** at least 5.7:1 everywhere text is used. Red label text (`#B03030`) is only placed on white or container grey (6.3:1 and 5.9:1).

## 5. Every figure: size, text, lines, content

Sizes are at final print size. Each figure is placed at exactly its drawn width, scale 1.0. "Scripts" are sub- and superscripts. Arrows are counted from the TikZ source as (kind, from-node, to-node) and compared old against new.

| Fig. | File | Width x height (mm) | Smallest text, without scripts (pt) | Smallest script (pt) | Thinnest line (pt) | Arrows old / new | Words removed | Words added |
|---|---|---|---|---|---|---|---|---|
| 1 | `fig1_faster_rcnn_baseline` | 127.00 x 37.00 | 7.97 | 7.07 | 0.5 | 9 / 9 | legend "Loss Link" | none |
| 2 | `fig2_proposed_extreme_rcnn` | 127.00 x 61.90 | 7.97 | 7.07 | 0.5 | 17 / 17 | legend "Link" | legend "/ Distill" |
| 3 | `fig3_change_map` | 127.00 x 58.80 | 7.97 | none | 0.5 | 7 / 7 | none | none |
| 4a | `fig_supp4a_synth_perturb` | 60.96 x 43.10 | 7.97 | 7.07 | 0.6 | 3 / 3 | none | none |
| 4b | `fig_supp4b_synth_canvas` | 60.96 x 43.10 | 7.97 | 7.07 | 0.6 | 1 / 1 | none | none |
| 5a | `fig_supp1a_head_cls` | 60.96 x 43.10 | 7.97 | 7.07 | 0.5 | 6 / 6 | panel title | none |
| 5b | `fig_supp1b_head_reg` | 60.96 x 43.10 | 7.97 | 7.07 | 0.5 | 5 / 5 | panel title | none |
| 6a | `fig_supp2a_hint_extract` | 60.96 x 43.10 | 7.97 | none | 0.6 | 5 / 5 | panel title | none |
| 6b | `fig_supp2b_hint_loss` | 60.96 x 43.10 | 7.97 | 7.07 | 0.6 | 4 / 4 | none | none |
| 7a | `fig_supp3a_triplet_before` | 60.96 x 43.10 | 7.97 | 7.07 | 0.6 | 2 / 2 | "Before Triplet Loss:" | none |
| 7b | `fig_supp3b_triplet_after` | 60.96 x 43.10 | 7.97 | 7.07 | 0.5 | 2 / 2 | "After Triplet Loss:" | none (hat character, see `WORDING_CHANGES.md` section 7) |
| 8 | `fig3_loss_flow` | 127.00 x 58.80 | 7.97 | 7.07 | 0.5 | 11 / 11 | legend: Frozen, Pairwise Metric, Defect Box | none |
| 9 | `fig_supp5_training_schedule` | 127.00 x 58.80 | 7.97 | none | 0.5 | 14 / 14 | legend: "Parameter" ×2, "Weight /", "Supervisory Distillation" | legend "Loss / Distill" |
| 10 | `fig1_pipeline_overview` | 127.00 x 56.00 | 7.97 | 7.07 | 0.5 | 10 / 10 | legend: Trainable, Pairwise Metric, Defect Box | none |
| 11 | `fig5_dataset_splits` | 127.00 x 58.80 | 7.97 | 7.07 | 0.5 | 8 / 8 (one arrow restyled: Fixed Seeds) | legend: Frozen, Trainable, Loss / Distill, Pairwise Metric, Defect Box | none |
| 17 | `fig6_deployment_pipeline` | 127.00 x 58.80 | 7.97 | 7.07 | 0.5 | 8 / 8 | legend: Frozen, Trainable, Pairwise Metric, Defect Box | none |

**Content check result:**
- Every block, label, number and symbol of every old figure is in the new one. The only removed words are the legend entries and panel titles listed in `WORDING_CHANGES.md`; the only added words are the reworded legend entries.
- Every arrow connects the same two nodes in the same direction. The one arrow whose kind changed is "Fixed Seeds" (decision F7).
- Nothing was added.

Raw data: `content_check_DRAFT.txt`, `content_check_DRAFT.json`.

**Layout checks on the new figures:**
- No text overlaps text. The only hits are accents over their letters and the two-glyph "⟹".
- No text crosses a box outline, and nothing lies outside a figure.
- Connected boxes are at least 3 mm apart.

**Measurement note:** PyMuPDF under-reports the stroke width of a rotated arrow tip by the cosine of its angle. I confirmed this in a test file. Tip outlines are set to 0.6 pt in the source, and the "thinnest line" column excludes tips.

## 6. Defects from the inventory

| Defect | Status |
|---|---|
| Fig. 9 legend frame cut off | fixed |
| Fig. 10 panels clipped at both sides | fixed |
| Fig. 3 legend text past its frame; row label touching a box | fixed |
| Fig. 7b hook arrow heads; "push" far from its arrow | fixed (standard heads; label on the arrow) |
| Large empty bands in Figs. 1, 4b, 10 | fixed (Fig. 1 and Fig. 10 shorter; Fig. 4b rebalanced) |
| Low-contrast grey notes (Figs. 4b, 6b, 7a, 7b) | fixed (dark grey, 8.9:1) |
| Zero-length arrows (Figs. 2, 5a, 5b) | fixed, direction kept |
| Scripts at 4.74 pt | fixed (7.07 pt) |
| Strokes under 0.5 pt (legend icons, Figs. 7a and 9) | fixed (minimum 0.5 pt) |
| Five unrelated stroke widths | fixed (0.5 / 0.6 / 0.8 with fixed meanings) |
| Four different legends | fixed (one design, one order; Fig. 3 keeps its own entries) |
| Three styles of container title | fixed (bold dark grey, above top-left) |
| Varying box heights without meaning | fixed, except Fig. 10's Teacher Anchor (three lines, so taller) |
| Fig. 8 crowded gradient fork; Σ larger than all text | fixed |
| Fig. 10 fail line running through its text | fixed (label above the line) |
| Fig. 17 "Defect Confirmed" over the container edges | fixed (inside the gap) |
| **Fig. 9 crossing of two lines** | **not fixed** (FIGURE_FLAGS F12) |

## 7. Visual check at 120 dpi

`png_pages\`: pages 6, 8, 9, 10, 12, 13, 16, 17, 19, 20, 22, 23, 42. I looked at every one. No clipping, no overlap, figures sit within the text block, and every caption follows its figure. Before/after of every figure: `png_before_after\` and the contact sheets `CONTACT_SHEET_before_after_1_DRAFT.png` to `_3_DRAFT.png`.

**Note on the automatic page comparison.** In the pdfLaTeX PDF the running heads now measure 2.6 pt higher in the text layer on every page. The pages render identically (pages 1-7 have 0 pixels different), so this is a change in font metrics data only. pdfTeX now reuses the Latin Modern 8 pt italic font resource that the figures also embed.

## 8. Captions and text against the redrawn figures

No caption was edited. These do not match their figure (all but F11 were known before this round):

| Figure | Mismatch | Item |
|---|---|---|
| Fig. 1 | caption speaks of snowflake and flame icons | F4 |
| Fig. 2 | caption says "TwoMLP classification head"; block says "FC Head" | F8 |
| Fig. 8 | caption mentions the teacher (0×) | F5 |
| Fig. 9 | Section 4.9 text uses flame and snowflake icons to refer to Fig. 9; the new legend uses box swatches | **F11, new in this round** |
| Fig. 10 | caption mentions γ*_conf = 0.60 and pneumatic actuation | F5 |
| Fig. 17 | 1.2 m/s against 1.5 m/s in the text | F1 |

Suggested one-line fixes are in `FIGURE_FLAGS.md`. Every other caption still describes its figure. The Fig. 3 caption ("Solid connectors mark modified blocks, and dashed connectors mark new modules") matches the redraw.

## 9. What I could not fix

1. **Fig. 9 line crossing (F12).** One crossing remains, between the Support Set line and the dashed Teacher Stream to Hint Loss arrow.
2. **Section 4.9 icons (F11).** The text refers to icons that the new Fig. 9 legend no longer shows. Fixing it means editing body text, which needs your approval.
3. **Open caption mismatches (F1, F4, F5, F6, F8).** Left as you instructed.
4. **Fig. 10, Teacher Anchor box.** It is taller than the other boxes in its row; a third line was needed to leave room for "Pass".
5. **Data, control and step boxes print almost alike in grayscale.** They are told apart by their text, not by shape.
