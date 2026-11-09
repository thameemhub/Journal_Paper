# Out-of-scope layout notes (no action taken)

| Location | Problem noticed |
|---|---|
| Tables 6–11 | `\numstd`/`\bnumstd` set ± and the standard deviation in `\scriptscriptstyle` (about 5 pt), below the 8 pt table size |
| Tables 6–13 | Same note-width issue as Tables 1–5: `\tablenote` spans the full 360 pt, not the table width |
| Table 13 (10:L19) | `\tabcolsep` 6 pt, unlike every other table |
| References (`references.bib`, protected) | Missing space before "Vol." in two entries: "Proceedings of Machine Learning ResearchVol. 119" (ref. 33) and "Lecture Notes in Computer ScienceVol. 13681" (ref. 38). Comes from the series/volume fields with `ws-ijprai.bst`. |
| Figs. 12–16 | Not rendered for this audit (result figures) |
| Whole document | Tables 6–13 and the results text still carry the adjusted ("calibrated") values described earlier. Layout work there waits for the rebuild from raw results. |
