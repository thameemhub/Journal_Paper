# Out-of-scope layout notes (no action taken)

| Location | Problem noticed |
|---|---|
| Tables 6–11 | `\numstd`/`\bnumstd` set ± and the standard deviation in `\scriptscriptstyle` (about 5 pt), below the 8 pt table size |
| Tables 6–13 | Same note-width issue as Tables 1–5: `\tablenote` spans the full 360 pt, not the table width |
| Table 13 (10:L19) | `\tabcolsep` 6 pt, unlike every other table |
| References (`references.bib`, protected) | Missing space before "Vol." in two entries: "Proceedings of Machine Learning ResearchVol. 119" (ref. 33) and "Lecture Notes in Computer ScienceVol. 13681" (ref. 38). Comes from the series/volume fields with `ws-ijprai.bst`. |
| Figs. 12–16 | Not rendered for this audit (result figures) |
| Whole document | Tables 6–13 and the results text still carry the adjusted ("calibrated") values described earlier. Layout work there waits for the rebuild from raw results. |

## Touching and overlapping cells in Tables 6, 8 and 11 (logged 2026-11-15, no action taken)

These tables are protected, so nothing was changed. Gaps were measured in the PDF between the right edge of one value and the left edge of the next (`layout_rounds/round9_escape_damage_2026-11-15/table_cell_gaps.txt`). A normal gap in these tables is 5 to 28 pt. A negative gap means the two values print on top of each other. The Tectonic PDF and the pdfLaTeX PDF give the same figures.

| Table (page) | Row | Columns | Gap |
|---|---|---|---|
| Table 6 (p. 29) | Extreme R-CNN, *K*=10 (bold row) | *n*AP50 / *b*AP50 | 2.7 pt (tight) |
| Table 6 (p. 29) | Extreme R-CNN, *K*=10 | *b*AP50 / mAP50 | 2.8 pt (tight) |
| Table 6 (p. 29) | Extreme R-CNN, *K*=10 | mAP50 / mAP | 2.7 pt (tight) |
| Table 6 (p. 29) | Extreme R-CNN, *K*=10 | mAP / FNRdef | **0.8 pt (touching)**: reads "0.678±0.0120.071±0.036" |
| Table 8 (p. 31) | Faster R-CNN (Linear Head, *K*=10) | *no-cap* / *crumbled*; *cap* / *label*; *label* / *not-crum*; *not-crum* / Mean mAP50 | 1.3 pt each (touching) |
| Table 8 (p. 31) | Meta R-CNN (*K*=10) | the same four column pairs | 1.3 pt each (touching) |
| Table 8 (p. 31) | Extreme R-CNN (*K*=10) (bold row) | the same four column pairs | **-2.8 pt each (overlap)**: the last digit of each ± value is covered by the next value |
| Table 11 (p. 35) | *V*0 (TFA Base) | *n*AP50 / *b*AP50; *b*AP50 / mAP50; mAP50 / FNRdef; FNRdef / Params | 0.5, 0.5, 0.5, 0.4 pt (touching) |
| Table 11 (p. 35) | *V*1 (+Synthesis) | the same four column pairs | 0.5, 0.5, 0.5, 0.4 pt (touching) |
| Table 11 (p. 35) | *V*2 (+Unfrozen) | *n*AP50 / *b*AP50; *b*AP50 / mAP50; mAP50 / FNRdef | 0.5 pt each (touching) |
| Table 11 (p. 35) | *V*2 (+Unfrozen) | FNRdef / Params | **about -1.5 pt (overlap)**: "0.179±0.036" runs into "48.63 M" |
| Table 11 (p. 35) | *V*3 (+Hint KD) | *n*AP50 / *b*AP50; *b*AP50 / mAP50; mAP50 / FNRdef | 0.5 pt each (touching) |
| Table 11 (p. 35) | *V*3 (+Hint KD) | FNRdef / Params | **about -1.5 pt (overlap)** |
| Table 11 (p. 35) | *V*4 (Extreme) (bold row) | all four column pairs | **about -3 to -3.6 pt (overlap)**: the last digit of every ± value is covered |
| Table 11 (p. 35) | all rows | Active Architectural Modules / *n*AP50 | the module text ends one word space before the first value |

In every case the cause is the same: the ± values, and the bold rows most of all, are wider than their columns. The other rows of Tables 6 and 8, and Tables 7, 9, 10, 12 and 13, have gaps of 4.9 pt or more.

**Where a digit is covered (Table 8 bold row; Table 11 rows *V*2, *V*3, *V*4) a reader cannot read the standard deviation with certainty.** This needs fixing before submission, together with the rebuild of these tables from raw results.
