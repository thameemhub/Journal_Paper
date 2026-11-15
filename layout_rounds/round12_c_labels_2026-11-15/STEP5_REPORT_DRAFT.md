# Round 12, Steps 3-5: C-labels removed, verification (draft, 2026-11-15)

**Current draft PDF:** `C:\Journal_Paper\layout_rounds\round12_c_labels_2026-11-15\main_ijprai_rewritten_pdflatex_r12_DRAFT_2026-11-15.pdf`

## 0. Your figure confirmation

Your approval left the three yes/no fields blank ("[AUTHOR: confirm after looking ...]"). I looked at all six before/after images in `png\step4\` before applying anything. They are as described:

| Question | My finding |
|---|---|
| Fig. 2 clear without the markers | yes. All blocks, arrows and labels as before; the three stream boxes are the same size to 0.00 pt |
| Fig. 3 connectors correct | yes. Seven continuous connectors, solid for the four modified blocks and dashed for the three new modules, same colour, width and arrow head |
| Figs. 8, 10, 11, 17 legends aligned | yes. "Defect Box" now sits under "Data Flow"; the other entries and all boxes are unchanged |

Please still answer the three questions yourself. If any answer is "no", I will restore that figure from `figures\old_pdf_before_2026-11-15_c_labels\`.

## 1. What was applied

| Item | Source | Commit |
|---|---|---|
| Step 2: Section 4.3 | `sections_rewritten/04_proposed_methodology.tex` | manuscript `33366fd` |
| S3-1: Fig. 2 caption, marker sentence deleted | same file, line 32 | manuscript `eae19a3` |
| S3-2: Section 4.2, pointer to Fig. 3 | line 36 | `eae19a3` |
| S3-3: Fig. 3 caption | line 41 | `eae19a3` |
| S3-4: Section 4.2, last sentence calibrated | line 47 | `eae19a3` |
| Step 4: Figs. 2 and 3 (markers, legend, connectors) | `figures/src/fig2_proposed_extreme_rcnn.tex`, `fig3_change_map.tex` | `eae19a3` |
| Step 4: shared legend of Figs. 8, 10, 11, 17 | `figures/src/figstyle.tex` (legend macro only) | `eae19a3` |
| Six figure PDFs rebuilt with pdfLaTeX | `figures/*.pdf` (git-ignored); old copies in `figures/old_pdf_before_2026-11-15_c_labels/` | |

The text edits and figure edits were made by the same scripts as the preview (`layout_tools/step3_text_edits.py`, `step4_figure_edits.py`). **The six rebuilt figures are pixel-identical to the preview figures you approved, and the paper is pixel-identical to the preview PDF on all 48 pages.**

Commits: before Steps 3-4, project `179b88d` and manuscript `33366fd`; after, manuscript `eae19a3` and the project commit that adds this report.

## 2. Builds

| Check | Tectonic | pdfLaTeX |
|---|---|---|
| Pages | 48 | 48 |
| Errors | 0 | 0 |
| Undefined references or citations | 0 | 0 |
| Warnings | the same two as before (class name, `caption` package) | the same two as before |
| Figure, table, equation numbers (98 labels) | unchanged | unchanged |
| Every label on the same page as the other engine | yes | yes |

**What moved, against the Step 2 draft:** only page 10. The Fig. 3 caption is shorter, so Fig. 3 sits 12 pt higher, and page 10 ends one line later in the text. Page 11 starts at the same word as before, and nothing after it moves.

**What moved in all of round 12, against round 11:** Fig. 4 moved from page 13 to page 12 and Fig. 7 from page 18 to page 17 (Section 4.3 is shorter). Equation 16 moved from page 17 to page 18. Still 48 pages.

## 3. Value integrity

**PASS** (`integrity_after_S3S4.txt`). Tables 6-13 and Figs. 12-16: all 13 byte-identical in source.

Every token removed from the sources in round 12 (`step5_checks.txt`, compared with manuscript `df856c6`):

| File | Removed | Expected? |
|---|---|---|
| `04_proposed_methodology.tex` (text and captions) | 21 C-label tokens: C1 ×5, C2 ×1, C3 ×2, C4 ×2, C5 ×3, C6 ×3, C7 ×5 | yes |
| same | the number `1` of "1-Stage" | yes (approved in Step 2; logged in the integrity script) |
| `fig2_proposed_extreme_rcnn.tex` | 6 marker labels (C1, C2, C3, C4, C5, C7) and 1 "Cn" | yes |
| `fig3_change_map.tex` | 7 marker labels (C1 to C7) and 1 "Cn" | yes |
| `figstyle.tex` | 1 "Cn" | yes |
| **Total** | **37 label tokens and the one `1`** | |

**No other number in the text changed. No citation key and no `\label` changed.** One `\ref` was added: `\ref{sec:ablation_study}` in Section 4.3 (approved in Step 2). In the figure sources only drawing coordinates changed (positions of legend entries and connector end points); they are not values of the paper.

## 4. Pattern search (source and both PDF text layers)

| Pattern | Printed hits left |
|---|---|
| C1 to C7, in every form, and "Cn" | **0** in the source text, **0** in both PDFs |
| "Change Marker", "change marker", "Red markers", "change map", "seven changes", "adaptation mechanisms", "numbered marker", "seven synchronized", "adaptation vectors", "Change Delta" | **0** printed |
| "Architectural Delta", "New Module" | 1 each, Fig. 3 legend, **kept as you decided** |
| "modified blocks", "new modules" | 1 each, the new Fig. 3 caption (your approved S3-3) |

Not printed, left on purpose:

- **Names you told me to keep:** `fig:change_map`, `subsec:change_mapping`, the file name `fig3_change_map.pdf`.
- **The colour `cMarkerRed`:** used by the Fig. 3 connectors.
- **Source comments in the figure files** that still say "marker" or "change map" (for example "CHANGE MAP" in the header comment of `fig3_change_map.tex`). They do not print. I can reword them if you want.
- **The marker styles and their two colours in `figstyle.tex`:** waiting for your review of the diff (section 7).

## 5. Look-alikes that had to stay

| Item | Before | After |
|---|---|---|
| `$C_2$ through $C_5$`, Section 4.1 | 1 | 1 (page 8 of the PDF) |
| `$C_1$--$C_5$`, Algorithm 1 line 8 | 1 | 1 |
| `$C_1$--$C_5$`, Section 8.1 | 1 | 1 |
| FC1 and FC2 in Fig. 5 (`fig_supp1a_head_cls.tex`) | 2 + 2 | 2 + 2 (page 14 of the PDF) |

## 6. Hidden text and damage

| Check | pdfLaTeX | Tectonic |
|---|---|---|
| White text | 0 | 0 |
| Invisible text (render mode 3) | 0 | 0 |
| Transparent text | 0 | 0 |
| Text under 4 pt | 0 | 0 |
| Tab or control characters | 0 | 8, pages 17 and 27: the known unmapped tall brackets of Eq. (15) and (20) from Flag 2, not present in the pdfLaTeX draft |
| Broken command fragments (`extit`, `ewline`, ...) | 0 | 0 |
| Source scan: control characters, commands without a backslash, non-ASCII | 0 | |

## 7. Unused marker styles: diff for your review (not applied)

`figstyle_marker_styles_DIFF_DRAFT.txt`. It removes the three marker styles (`change_marker_base`, `change_marker`, `change_marker_h`), the five comment lines describing them, and the colours `cMarkerFill` and `cMarkerText`. `cMarkerRed` stays, with its comment changed to "Red connector colour (Fig. 3)". Checks: no other figure source uses any of them. The preview was built with them removed, and its figures are pixel-identical to the figures now in the manuscript, so removing them changes no figure.

## 8. Section 4.3: did any claim change strength?

The text in the file is the approved draft with "but spatially critical" cut, checked character for character. The claim table of `STEP2_SECTION_4_3_DRAFT.md`, section 4, still holds: every changed claim is the same or weaker, none is stronger, and no number, result, reason or citation was added. The only new item is the pointer to Section 8.

## 9. Visual check at 120 dpi

`png\step5\`: pages 9 and 10 (Section 4.2, Figs. 2 and 3), 11 and 12 (Section 4.3), 19 (Fig. 8), 22 (Fig. 10), 23 (Fig. 11) and 42 (Fig. 17). I looked at each. No clipped label, no overlap, no new gap. The space below Algorithm 1 on page 21 (noted in Step 2) is unchanged.

## 10. Overleaf and archive

| | |
|---|---|
| New Overleaf folder | `C:\Journal_Paper\overleaf_upload_r12_DRAFT_2026-11-15\` (49 files, with `output\` photos). Compiles alone, 0 errors, 48 pages, under the job names `main_ijprai_rewritten` and `output`; identical to the draft PDF on every page |
| List | `OVERLEAF_UPLOAD_LIST_r12_DRAFT_2026-11-15.md` |
| Archived (`ARCHIVE_LOG.md`, with hashes) | the preview PDF, the Step 2 draft PDF, the round 11 draft PDF, and the round 11 Overleaf folder (49 files) |
| PDFs left in `layout_rounds\` | the current draft, and the two round 4 PDFs (before/after the Flag 1 fix), which you have not asked to archive |

## 11. Status files

`STATUS_DRAFT_r12_2026-11-15.md` (19 DONE, 12 NOT DONE, 5 UNKNOWN) and `BLOCKERS_FOR_AUTHORS_DRAFT_r12_2026-11-15.md`. The earlier files are unchanged. B1 and B3 to B9 stay open; round 12 closed none of them.

**Waiting for you:** the three figure answers, and approval of the marker-style diff.

## 12. After your approval (2026-11-15)

You approved. I read this as yes to the three figure questions and approval of the marker-style diff.

- The diff was applied exactly as reviewed (`figstyle_marker_styles_APPLIED.txt` is identical to the reviewed diff). No source uses the removed styles or colours.
- The six figures were rebuilt from the cleaned style file in a scratch folder: all six are pixel- and text-identical to the figures in the manuscript (`figstyle_styles_removed_figures_check.txt`). So the draft PDF and the Overleaf folder (which does not contain `figstyle.tex`) need no rebuild and stay current.
- `STATUS_DRAFT_r12_2026-11-15.md`, item 21, is now DONE (20 DONE, 11 NOT DONE, 5 UNKNOWN). The blockers are unchanged.
