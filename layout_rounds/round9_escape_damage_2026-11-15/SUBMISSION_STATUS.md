# Submission status, 2026-11-15 (report only; none of the open items was started)

This file updates `round6_status_2026-11-09\SUBMISSION_STATUS.md`, which is kept unchanged.

**The paper is not ready to submit.** The layout and the text layer are finished. What blocks submission is content that only the authors can settle: the reported results, one visible marker, three unreadable table rows, and unconfirmed names and biography claims.

## Current build

| | |
|---|---|
| Source | `manuscript/main_ijprai_rewritten.tex`, manuscript commit `ac03a7d` |
| PDF to submit | pdfLaTeX: `main_ijprai_rewritten_pdflatex_2026-11-15_round9.pdf` in this folder. 48 pages, A4, 0 errors, 0 undefined references |
| Second build | Tectonic: `manuscript/build_rewritten/main_ijprai_rewritten.pdf`. 48 pages, same numbering, same page for every label |
| Value integrity against baseline `9075888` | PASS. Tables 6-13 and Figs. 12-16 byte-identical |
| Overleaf folder | `C:\Journal_Paper\overleaf_upload_2026-11-15\`, compiles on its own |

Items marked "checked 2026-11-15" were re-run today (`layout_tools/status_checks.py` and the round 8 and 9 checks). Items marked "as of 2026-11-09" are carried over from the earlier status file and were not looked at again.

## Blocking items

| # | Item | Status | Detail |
|---|---|---|---|
| B1 | Reported results are measured values | **NOT DONE** | Tables 6-13 and the results text carry "calibrated" values that the paper does not disclose (`AUDIT.md`, `TODO_EXPERIMENTS.md` items 1-3, `OUT_OF_SCOPE_NOTES.md`): V0 base AP changed from 0.986 to 0.952; Faster R-CNN per-class AP in Table 8; the YOLO numbers in Table 6; baseline FNRs never exported. The abstract's headline numbers come from these tables. Authors' decision and work |
| B2 | No `\todo` in the final PDF | **NOT DONE: 1 remains** | Page 27, Section 6.1: the literal text `\todo{RERUN: ImageNet-only pre-training}`. Waiting for your decision (`ROUND9_REPORT.md` section 3). No other marker exists |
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
| 13 | pdfLaTeX PDF layout checked page by page | **DONE** | Round 8: matches the Tectonic layout on all 48 pages |
| 14 | "extitbottle" on page 26 | **DONE** | Round 9, manuscript `ac03a7d` |
| 15 | No other escape damage in the sources | **DONE** | Round 9 scan of 36 files: none |
| 16 | Page count against the journal's limit | **UNKNOWN** | 48 pages. The template gives no limit and none is recorded in the project. Check the journal's author guidelines |
| 17 | Overleaf upload folder | **DONE** | 49 files, compiles under the job names `main_ijprai_rewritten` and `output` |
| 18 | Compiled on Overleaf itself | **UNKNOWN** | Not done by me. Tested locally with pdfLaTeX (TeX Live 2026) only |

## Content questions still open

Counts are from the files as they stood on 2026-11-09 and 2026-11-11. I did not re-read each one today.

| File | Status | Open items |
|---|---|---|
| `TABLE_FLAGS.md` | **NOT DONE** | T1: Table 3 boxes sum to 2,378, the note says 2,500. T3: Table 5 gives External D 0 base classes, Table 10 reports *b*AP50 0.923 for it. T4: Fig. 17 shows 1.2 m/s, the text says 1.5 m/s |
| `AUTHOR_QUESTIONS.md` | **NOT DONE** | Q1 (the `\todo`), Q2/V1, V3, Q3, Q8, Q9-Q13, OT1/OT2, C3/C8, U3, U18, U21, U23, U29, U37, U38, U44, U46, U49-U51, L1, L2, I1 |
| `WRITING_FLAGS.md` | **NOT DONE** | U16b, U18, U21, U23, U29, U37-U40b, U44-U46, U49-U51; fact checks F1, F2, F3 (marked serious), F4, F6, F7, F8, F12, F13; C3, C8 |
| `TODO_EXPERIMENTS.md` | **NOT DONE** | Three reruns: ImageNet-only backbone, YOLO at *K*=10, baseline FNR |

## New in this round, for your decision

1. **The `\todo` sentence (B2).** The project contains no ImageNet-only run, and the notebook loads the COCO weights of the whole detector. See `ROUND9_REPORT.md` section 3.
2. **Photos on Overleaf.** The class reads them from a folder named after the compile job. The upload folder has them in both `main_ijprai_rewritten/` and `output/`.
3. **`rewrite_tools/sec06.py` and `sec07.py`** must not be run again as they are (`ROUND9_REPORT.md` section 2).

## Summary

| | Count |
|---|---|
| DONE | 16 |
| NOT DONE | 12 |
| UNKNOWN | 5 |

Layout, format and text layer: finished, apart from the protected tables. Not ready for submission because of B1 to B6, and B1 is the largest.
