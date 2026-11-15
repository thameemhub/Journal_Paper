# Style spec, architecture_v3 (DRAFT, 2026-11-15)

Source of truth: `figref.tex` (loaded in the paper copy as `figref_v3.tex`). TikZ, pdfLaTeX, Latin Modern. No reference image was available (`figures\reference\style_ref.png` absent); the written conventions of the task (2.1) were used.

## Size, type, lines
- Full width 127.0 mm, panel 60.96 mm, drawn at final size (no scaling). Grid 0.5 mm; gap between connected boxes >= 3 mm; container padding 2 mm.
- Text 8 pt Latin Modern (serif), italic math; sub/superscripts 7.1 pt. Container titles bold (smaller weight is not used); notes italic.
- Outlines 0.5 pt, arrows 0.6 pt, small Stealth tips. Nothing below 0.5 pt.

## Role-to-style mapping (table 2.2)
| Role in this paper | Style key | Shape | Fill | Line |
|---|---|---|---|---|
| Input image, thumbnail | `thumb` | image tile (paper's own thumbnail) | none | thin dark |
| Backbone (ResNet-50), teacher or student | `bkb` (+`frz`) | trapezoid, narrow on the output side | pastel green D7EBD3 | solid; frozen = double outline |
| FPN, feature pyramid | `fpn` (+`frz`) | stacked slabs (two outlined rectangles, no shadow) | lighter green E8F4E5 | solid |
| RPN, proposal module | `rpnb` | rounded box | pastel pink F5DCE6 | solid |
| RoI Align, pooling | `roi` | pentagon | pastel green D7EBD3 | solid |
| Heads (FC / Conv, classifier, regressor) | `head` | rounded box | pastel blue DAE6F5 | solid |
| Losses (hint, triplet, total, detection) | `lossb` / `loss` | square-cornered box | pastel red-pink F6D9D9 | dashed red outline |
| Sample synthesis, augmentation | `synth` | rounded box | pastel peach FBE3CF | solid |
| Outputs (class scores, box offsets) | `outtag` | small square tag | orange F8D3A6 (scores) / green CBE6C6 (boxes) | thin dark |
| Stage or stream container | `group` | dashed rounded rectangle, title top-left | very light grey F7F8F9 | dashed grey |
| Data flow | `aData` | solid arrow | - | black, 0.6 pt |
| Loss or supervision link | `aLoss` | dashed arrow | - | red, 0.6 pt |
| Data, sets, corpora (pipeline figures) | `data` | rounded box | neutral grey-blue EEF1F4 | solid |
| Control: gates, weights, calibration | `control` | rounded box | pale yellow FBF0C4 | solid |
| Process step, device | `procstep` | rounded box | white | solid |
| Absent component (Fig. 3 baseline) | `absent` | rounded box | white | dashed grey |
| Fusion / gating operator | `opcircle` | small circle with the paper's operator | white | solid |

Frozen vs trainable: double outline vs single outline (shape cue, independent of colour). Losses: square corners and dashed outline. Every distinction survives grayscale.

## Not used (2.3)
No photos other than the paper's own thumbnail, no clipart, icons, 3-D, gradients, glows, shadows, emoji, decorative backgrounds or paragraph text. The legacy snowflake glyph exists only where the paper's figure already has it (Fig. 10).
