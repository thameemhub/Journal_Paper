# Critique, architecture_v4 (DRAFT, 2026-11-15)

Input: the 16 figure sources of manuscript_r15_DRAFT (HEAD d2ab51f), against architecture_v3/STYLE_SPEC.md and the author feedback.

## Author feedback
The feedback block was left blank ("[AUTHOR: ...]"). By the task's own rule: no style changes; fix only the known issues.

## Known issues
| Issue | State in r15 | Action |
|---|---|---|
| Fig. 7a: "Dap" label too close to its arrow | Fixed in r15 (label 1.4 mm off the arrow; source `above=1.4mm`), checked in the render | none |
| Fig. 10: dashed Fail line through "Adaptation" | Fixed in r15 (label anchored to end left of the path; both kept), checked in the render | none |
| Fig. 9: one line crossing | Accepted (task rule 6) | none |

## Style review against STYLE_SPEC.md (all 16 files)
All 16 sources use the role vocabulary (trapezoid backbones, slab FPNs, pink RPN, pentagon RoI, blue heads, dashed square losses, peach synthesis, square output tags, dashed grey containers, solid data and dashed red loss arrows). Last QC (architecture_v3/QC_REPORT.md): text >= 7.07 bp (7.1 pt), lines >= 0.5 pt, text layer clean, word lists identical to round 14, grayscale separable by shape and outline. No clipart, shadows, gradients or paragraph text; the only raster is the paper's own thumbnail.

## Result
No figure needs a change. No r16 copy, figure redraw or Overleaf rebuild was made, because it would be byte-identical to r15. The current draft stays:
`manuscript_r15_DRAFT\main_ijprai_rewritten_pdflatex_r15_DRAFT_2026-11-15.pdf` (Overleaf: `overleaf_upload_r15_DRAFT\`).
