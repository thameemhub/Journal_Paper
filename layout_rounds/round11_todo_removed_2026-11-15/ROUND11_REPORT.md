# Round 11 report (draft of 2026-11-15): `\todo` sentence removed, Algorithm 1 line 2 aligned

Follows `round10_blockers_2026-11-15\TODO_WORDING_PROPOSAL.md`, variants 1A and 2A and item 3, as you approved.

**Draft PDF:** `C:\Journal_Paper\layout_rounds\round11_todo_removed_2026-11-15\main_ijprai_rewritten_pdflatex_DRAFT_2026-11-15.pdf`

## 1. What was changed

| # | File | Change | Bytes |
|---|---|---|---|
| 1 | `sections_rewritten/06_implementation_details.tex`, line 8 | The sentence " An ImageNet-only initialized adaptation benchmark is logged for future empirical comparison (`\todo{RERUN: ImageNet-only pre-training}`)." deleted. The paragraph now ends "...a potential source of categorical representation leakage." | 5,880 to 5,719 (161 removed) |
| 2 | Section 6.1 statement of what was used | not changed (2A) | 0 |
| 3 | `sections_rewritten/04_proposed_methodology.tex`, line 285 | "COCO-pretrained" to "MS COCO pre-trained"; "(see Section 6.1 for label leakage disclosure)" to "(see the Potential Representation Leakage Disclosure in Section 6.1)" | 43,605 to 43,631 (26 added) |

No other edit. Commits: before, project `baaf9b6` and manuscript `ac03a7d`; after, manuscript `df856c6` and the project commit that adds this report.

**Algorithm 1 line 2 still takes two lines**, in both PDFs:

```
2: Init M(θ) with MS COCO pre-trained ResNet-50-FPN v2 weights (see the
   Potential Representation Leakage Disclosure in Section 6.1).
```

The algorithm has the same height as before (line 25 is at the same position on page 21).

## 2. Rebuild: page counts and what moved

Both PDFs behave the same way. Raw output: `compare_after_edit.txt`, `floats_before_after.txt`, `lines_before_after.txt`.

| Check | Tectonic PDF | pdfLaTeX PDF |
|---|---|---|
| Pages before / after | 48 / 48 | 48 / 48 |
| Label numbers (98 labels) | unchanged | unchanged |
| Labels on a different page | 1: Table 11, page 35 to page 34 | the same |
| Pages 1-25 and 41-48 | unchanged (page 21 differs only in Algorithm 1 line 2) | the same |
| Pages 26-39 | each page starts and ends about one line later in the text | the same |
| Page 40 | starts one line later, ends at the same place | the same |

**The deleted sentence took two lines on page 27. The paragraph is now one line shorter in total, and that one line travels through pages 26 to 39.** By page 40 the text is back in step, so nothing after page 40 moves.

Floats that moved:

| Float | Before | After |
|---|---|---|
| **Table 11** | top of page 35 | **foot of page 34**, directly under "Table 11 gives the results of the five configurations..." |
| **Fig. 13** | page 35, below Table 11 | page 35, at the top |
| Table 9 | page 32 | page 32, 32 pt higher |
| Table 10 | page 33 | page 33, 26 pt higher |

All other floats are on the same page at the same position. Tables 9, 10 and 11 and Fig. 13 are protected: their source is byte-identical, and only their place on the page changed because the text before them is shorter.

Line breaks in the disclosure paragraph:

| Line | Before | After |
|---|---|---|
| 3 (p. 26) | bottle category (class index 39/44), so the early convolutional filters already en- | bottle category (class index 39/44), so the early convolutional filters already encode |
| 4 (p. 26) | code edge and shape features of container boundaries. Industrial conveyor line-scan | edge and shape features of container boundaries. Industrial conveyor line-scan im- |
| 5 (p. 27) | images differ from COCO photographs in lighting, perspective, and resolution, but | ages differ from COCO photographs in lighting, perspective, and resolution, but |
| 6 | under formal few-shot benchmark protocols this initialization is a potential source of | under formal few-shot benchmark protocols this initialization is a potential source |
| 7 | categorical representation leakage. An ImageNet-only initialized adaptation bench- | of categorical representation leakage. |
| 8 | mark is logged for future empirical comparison (\todo{RERUN: ImageNet-only | (deleted) |
| 9 | pre-training}). | (deleted) |

I looked at pages 25 to 42 of the new pdfLaTeX PDF (`png\pdflatex_sheet_p*.png`, and `png\p34-36_before_top_after_bottom.png` for the Table 11 move). I found no new gap, no float cut off from its text and no ink in the margins. One thing you may want to know: on page 38, two lines of a paragraph now stand alone between Fig. 14 and heading 9.2.2 ("measures bounding-box localization precision ... discrete instance recall rate."). Before, five lines stood there.

The automatic comparison of the pdfLaTeX PDF with the Tectonic PDF was repeated for all 48 pages (`pdflatex_layout_check.txt`): same first and last word on every page, same image positions.

## 3. Value integrity

**PASS** (`integrity_after_R11.txt`). Tables 6-13 and Figs. 12-16: all 13 byte-identical in the source. Sections 07 to 10 were not touched at all.

## 4. Scans

| Scan | Result |
|---|---|
| PDF text layer, pdfLaTeX (`scan_pdf_after.txt`) | **0** fragments (`extit`, `extbf`, `ewline`, ...), **0** tab or control characters, **0** `\todo`, TODO, RERUN, "??" |
| PDF text layer, Tectonic | 0 fragments, 0 tabs, 0 `\todo`. 8 control characters on pages 17 and 27: the unmapped tall brackets of Eq. (15) and (20), known from Flag 2, not present in the pdfLaTeX PDF |
| Sources, 36 files (`scan_sources.txt`, `scan_sources_pass2.txt`) | 0 control characters, 0 commands without a backslash, 0 non-ASCII bytes |
| `\todo` in the whole source | **None in the text.** One line remains: `main_ijprai_rewritten.tex:51`, the definition `\newcommand{\todo}...`, with its comment on line 50. It is never called and prints on no page |

The scan prints 13 matches of `abla` per PDF. All are the word "ablation".

## 5. Overleaf folder

| | |
|---|---|
| Folder | `C:\Journal_Paper\overleaf_upload_DRAFT_2026-11-15\` (49 files, 2.2 MB) |
| List | `OVERLEAF_UPLOAD_LIST_DRAFT_2026-11-15.md` |
| Test, job name `main_ijprai_rewritten` | 0 errors, 0 missing files, 48 pages |
| Test, job name `output` (Overleaf) | 0 errors, 0 missing files, 48 pages, every page identical to the draft PDF |
| `output/` photo folder | rebuilt, three photos |

The folder of round 9, `C:\Journal_Paper\overleaf_upload_2026-11-15\`, still exists and is now out of date. I did not delete it. Please delete it yourself, or tell me to.

## 6. File names

New files of this round carry `_DRAFT_2026-11-15` and avoid the words you excluded:

- `main_ijprai_rewritten_pdflatex_DRAFT_2026-11-15.pdf`
- `STATUS_DRAFT_2026-11-15.md` (the update of `SUBMISSION_STATUS.md`)
- `BLOCKERS_FOR_AUTHORS_DRAFT_2026-11-15.md` (the update of `BLOCKERS_FOR_AUTHORS.md`)
- `OVERLEAF_UPLOAD_LIST_DRAFT_2026-11-15.md`
- `NOTE_ON_NOTATION_DRAFT_2026-11-15.md` (a copy of the round 8 note, whose file name contained "final")

Earlier files were not renamed or overwritten, following your earlier rule. Some of them have "SUBMISSION" or "final" in their names (rounds 6, 7, 8, 9). Tell me if you want those renamed too.

## 7. Not touched

Tables 6-13, the results text, the touching cells, the author names, the biography text and the AI-use declaration. They stay listed as not done in `STATUS_DRAFT_2026-11-15.md` and `BLOCKERS_FOR_AUTHORS_DRAFT_2026-11-15.md`.
