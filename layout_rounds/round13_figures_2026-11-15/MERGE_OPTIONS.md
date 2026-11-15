# Merge options (round 13, draft of 2026-11-15; none applied)

You decided not to merge figures in this round. These are the options, for a later decision. Every merge changes figure numbers, captions and cross-references (`\ref{fig:...}`), and every later figure number shifts.

| # | Merge | What it would look like | Gain | Cost |
|---|---|---|---|---|
| M1 | Fig. 1 + Fig. 2 | one figure, (a) baseline Faster R-CNN, (b) proposed Extreme R-CNN, the same blocks in the same columns | the reader compares the two directly; one caption | about 100 mm tall; Fig. 3 already makes the comparison |
| M2 | Fig. 2 + Fig. 3 | Fig. 3's change table as panel (b) of Fig. 2 | the architecture and its differences in one place | a dense figure; Section 4.3 refers to Fig. 3 by number |
| M3 | Figs. 5, 6, 7 | one "module details" figure with six panels (decoupled heads, hint distillation, triplet space) | one figure for Section 4.5-4.7 instead of three; less float placement work | the three panels are cited in different subsections, so the figure would sit far from some of its references |
| M4 | Fig. 8 + Fig. 9 | training: (a) loss aggregation, (b) two-stage schedule | both describe training | two wide diagrams stacked, about 120 mm tall |
| M5 | Fig. 10 + Fig. 17 | (a) lifecycle, (b) inline deployment | both are deployment views | Fig. 17 is in Section 10, Fig. 10 in Section 4.10, 20 pages apart |

My recommendation, if you want any merge: **M1** (or none). It is the one where the panels are read together. The others put figures far from where the text cites them.
