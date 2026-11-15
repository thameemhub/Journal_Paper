# Status, draft of 2026-11-15, after round 12 (report only; none of the open items was started)

This file updates `round11_todo_removed_2026-11-15\STATUS_DRAFT_2026-11-15.md`, which is kept unchanged, as are the earlier status files. The file name follows your rule for this round: draft suffix, and neither "final" nor "submission" in the name.

**The paper is not ready to submit.** The layout and the text layer are finished. What blocks submission is content that only the authors can settle: the reported results, the unreadable table rows, the author names, the biography claims and the AI-use declaration.

## Current build

| | |
|---|---|
| Source | `manuscript/main_ijprai_rewritten.tex`, manuscript commit `eae19a3` |
| Current draft PDF | pdfLaTeX: `round12_c_labels_2026-11-15\main_ijprai_rewritten_pdflatex_r12_DRAFT_2026-11-15.pdf`. All earlier draft PDFs are in `archive_old\pdf_builds\`. 48 pages, A4, 0 errors, 0 undefined references |
| Second build | Tectonic: `manuscript/build_rewritten/main_ijprai_rewritten.pdf`. 48 pages, same numbering, same page for every label |
| Value integrity against baseline `9075888` | PASS. Tables 6-13 and Figs. 12-16 byte-identical |
| Overleaf folder | `C:\Journal_Paper\overleaf_upload_r12_DRAFT_2026-11-15\`, compiles on its own under both job names. Earlier folders are in `archive_old\` |

Items marked "checked 2026-11-15" were re-run today (`layout_tools/status_checks.py` and the round 8, 9, 11 and 12 checks). Items marked "as of 2026-11-09" are carried over from the earlier status file and were not looked at again.

## Blocking items

| # | Item | Status | Detail |
|---|---|---|---|
| B1 | Reported results are measured values | **NOT DONE** | Tables 6-13 and the results text carry "calibrated" values that the paper does not disclose (`AUDIT.md`, `TODO_EXPERIMENTS.md` items 1-3, `OUT_OF_SCOPE_NOTES.md`): V0 base AP changed from 0.986 to 0.952; Faster R-CNN per-class AP in Table 8; the YOLO numbers in Table 6; baseline FNRs never exported. The abstract's headline numbers come from these tables. Authors' decision and work |
| B2 | No `\todo` in the PDF | **DONE** | Round 11, manuscript `df856c6`: the sentence with the marker was deleted (your choice 1A). No `\todo`, TODO, RERUN or "??" is left in the sources or in the text layer of either PDF. The unused macro definition at `main_ijprai_rewritten.tex:51` prints nothing |
| B3 | Table cells readable | **NOT DONE** | Table 8 (Extreme R-CNN row) and Table 11 (rows *V*2, *V*3, *V*4) have overlapping values with a covered digit; Table 6 and the other rows of Tables 8 and 11 touch. Protected tables, logged in `OUT_OF_SCOPE_NOTES.md` |
| B4 | Author names in one confirmed form | **NOT DONE** | `AUTHOR_QUESTIONS.md` L2. Running head "M. T. S. Mohammed, L. N. and S. V. George" against the title page "Mohammed Thameem Sulthan M", "Lingesh N", "Sam V George" |
| B5 | Biography claims confirmed by each author | **NOT DONE** | `round5_biography_2026-11-09\BIO_VERIFY.md`: 15 of 25 claims have no supporting file (as of 2026-11-09) |
| B6 | AI-use declaration wording | **NOT DONE** | `DISCLOSURE_PROPOSAL.md`: the declaration in `13_declarations.tex` is unchanged; the proposed wording waits for the authors and the journal's policy (as of 2026-11-09) |

## Integrity flags from the similarity checker

| # | Item | Status | Detail |
|---|---|---|---|
| F1 | Flag 1, hidden text | **DONE** | Round 4 (2026-11-11): white text removed from the change markers |
| F2 | Flag 2, replaced characters: ligatures, unmapped glyphs, split accents, invisible characters | **DONE** in the pdfLaTeX PDF | Rounds 7 and 8: 0 of each (checked 2026-11-15) |
| F3 | Flag 2: Greek symbols with Latin subscripts (69 tokens) | **DONE (closed by your decision)** | No rename. Explained by `round8_flag2_decisions_2026-11-15\SUBMISSION_NOTE_final.md` |
| F4 | What the checker actually counted | **UNKNOWN** | Its pages, count and characters were never supplied. Whether F2 and F3 cover its finding cannot be confirmed without them |
| F5 | Checker run again on the new PDF | **UNKNOWN** | Not done by me; I have no access to the checker |

## Format and layout

| # | Item | Status | Detail |
|---|---|---|---|
| 1 | Official class and bibliography style | **DONE** | `ws-ijprai.cls`, `ws-ijprai.bst` unchanged |
| 2 | Paper size A4, draft stamp removed | **DONE** | 210 x 297 mm, no stamp text (checked 2026-11-15) |
| 3 | Running heads and page numbers | **DONE** (format) | No mismatch on pages 2-48 (checked 2026-11-15). Names: see B4 |
| 4 | Abstract and keywords | **DONE** | 168 words, 5 keywords (checked 2026-11-15) |
| 5 | Title length | **NOT DONE (deferred by you)** | `AUTHOR_QUESTIONS.md` L1: three lines, longer than the template suggests |
| 6 | References, numbered World Scientific style | **DONE, two small defects** | 38 entries. Missing space before "Vol." in refs. 33 and 38 (protected `.bib`). Citations used as nouns print as bare superscripts ("Following ³³, we adopt") |
| 7 | Tables 1-5 layout | **DONE** | Round 2 |
| 8 | Tables 6-13 layout | **NOT DONE (protected)** | See B3. Also open: ± values at about 5 pt, notes at full text width, Table 13 column spacing |
| 9 | Diagrams legible, Figs. 1-11 and 17 | **DONE** | Round 3. Fig. 4a and 4b rebuilt on 2026-11-15 with a glyph shift of 0.05 pt |
| 10 | Result figures, Figs. 12-16 | **UNKNOWN** | Protected and never audited for layout |
| 11 | Float placement | **DONE** | Round 4 |
| 12 | Biography layout with three photos | **DONE** | Round 5. Two wrapped lines run 7.2 pt into the gutter (as of 2026-11-09) |
| 13 | pdfLaTeX PDF layout checked page by page | **DONE** | Round 8 for all 48 pages. Round 11 moved the text on pages 26-39 by one line; those pages were looked at again, and the automatic comparison with the Tectonic PDF was repeated for all 48 pages |
| 14 | "extitbottle" on page 26 | **DONE** | Round 9, manuscript `ac03a7d` |
| 15 | No other escape damage in the sources | **DONE** | Round 9 scan of 36 files: none |
| 16 | Page count against the journal's limit | **UNKNOWN** | 48 pages. The template gives no limit and none is recorded in the project. Check the journal's author guidelines |
| 17 | Overleaf upload folder | **DONE** | 49 files, rebuilt in round 11, compiles under the job names `main_ijprai_rewritten` and `output` |
| 19 | Algorithm 1 line 2 agrees with Section 6.1 | **DONE** | Round 11: "MS COCO pre-trained ... (see the Potential Representation Leakage Disclosure in Section 6.1)". Still two lines |
| 20 | No C1-C7 change labels in text or figures | **DONE** | Round 12, manuscript `33366fd` and `eae19a3`: Section 4.3 rewritten as prose ("Differences from the Baseline"), Section 4.2 and the Fig. 2 and Fig. 3 captions reworded, markers removed from Figs. 2 and 3, the "Cn Change Marker" legend entry removed from Figs. 2, 3, 8, 10, 11 and 17. 0 labels left in the source text and in both PDFs |
| 21 | Unused marker styles removed from `figstyle.tex` | **DONE** | Approved 2026-11-15 and applied as reviewed (manuscript commit after `eae19a3`). The six figures rebuild pixel-identical (`figstyle_styles_removed_figures_check.txt`) |
| 18 | Compiled on Overleaf itself | **UNKNOWN** | Not done by me. Tested locally with pdfLaTeX (TeX Live 2026) only |

## Content questions still open

Counts are from the files as they stood on 2026-11-09 and 2026-11-11. I did not re-read each one today.

| File | Status | Open items |
|---|---|---|
| `TABLE_FLAGS.md` | **NOT DONE** | T1: Table 3 boxes sum to 2,378, the note says 2,500. T3: Table 5 gives External D 0 base classes, Table 10 reports *b*AP50 0.923 for it. T4: Fig. 17 shows 1.2 m/s, the text says 1.5 m/s |
| `AUTHOR_QUESTIONS.md` | **NOT DONE** | Q1 is settled by round 11 (the file itself was not edited). Open: Q2/V1, V3, Q3, Q8, Q9-Q13, OT1/OT2, C3/C8, U3, U18, U21, U23, U29, U37, U38, U44, U46, U49-U51, L1, L2, I1 |
| `WRITING_FLAGS.md` | **NOT DONE** | U16b, U18, U21, U23, U29, U37-U40b, U44-U46, U49-U51; fact checks F1, F2, F3 (marked serious), F4, F6, F7, F8, F12, F13; C3, C8 |
| `TODO_EXPERIMENTS.md` | **NOT DONE** | Three reruns: ImageNet-only backbone, YOLO at *K*=10, baseline FNR. The paper no longer mentions the ImageNet-only run; the other two belong to B1 |

## What changed in round 12

1. Section 4.3 is plain prose under the heading "Differences from the Baseline", with no list and no C-labels. Every number and symbol is unchanged; the token `1` of the old item title "1-Stage" is now the words "in a single stage".
2. Section 4.2 points to Fig. 3 instead of the markers, and its last sentence now says the head split "is intended to provide" orthogonal gradient propagation and sharp categorical boundaries (before: "ensures").
3. The Fig. 2 caption lost its marker sentence; the Fig. 3 caption now describes the solid and dashed connectors.
4. The numbered markers are gone from Figs. 2 and 3, and the "Cn Change Marker" legend entry from Figs. 2, 3, 8, 10, 11 and 17. The six figures were rebuilt with pdfLaTeX.
5. Layout: Fig. 4 moved from page 13 to page 12 and Fig. 7 from page 18 to page 17 (Step 2); Fig. 3 sits 12 pt higher on page 10 (Steps 3-4). Still 48 pages, all numbering unchanged. Details: `round12_c_labels_2026-11-15\STEP5_REPORT_DRAFT.md`.

## Summary

| | Count |
|---|---|
| DONE | 20 |
| NOT DONE | 11 |
| UNKNOWN | 5 |

Layout, format and text layer: finished, apart from the protected tables. Not ready to submit because of B1 and B3 to B6, and B1 is the largest.
