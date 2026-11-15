# Figure style sheet (Step 2, draft of 2026-11-15)

Applies to the architecture and pipeline figures, Figs. 1-11 and 17. Implemented in one shared file, `manuscript\figures\src\figjournal.tex`. Each figure source is a TikZ `standalone` document that loads it and is built with pdfLaTeX.

## 1. Journal constraints and how they are met

| Constraint | Rule in the style | Result (all 16 figure files) |
|---|---|---|
| Fits the 5 in text width | Drawn at final size: full width 127.0 mm, panels 60.96 mm (0.48 of the text width, as placed by the paper). No scaling, no `\resizebox`, no `transform shape` | widths 127.00 mm and 60.96 mm exactly; placed at scale 1.0 |
| Text at least 7 pt | Body text 8 pt; sub- and superscripts 7.1 pt (`\DeclareMathSizes{8}{8}{7.1}{7.1}`, with `fix-cm` so Computer Modern math scales to 7.1 pt) | smallest regular text 7.97 pt, smallest script 7.07 pt (PDF points) |
| Lines at least 0.5 pt | Three weights only: 0.5 pt (containers, legend frame, output squares, thumbnail frame, icons), 0.6 pt (box outlines, arrow-tip outlines), 0.8 pt (arrows and connectors) | thinnest stroke 0.5 pt |
| Vector output | TikZ to PDF; the only raster element is the existing photo thumbnail (Figs. 1, 2, 4a, 6a), as before | |
| Font as in the paper | Latin Modern Roman text (T1), Computer Modern math, embedded; `cmap`, `glyphtounicode` and the paper's `cmex-tounicode.tex` for a correct text layer | fonts in the PDFs: LMRoman8 Regular, Bold, Italic; CMR, CMMI, CMSY, CMEX, CMBX |
| Real text | All labels are TikZ text nodes. No outlines, no white or hidden text | text-layer scan: 0 white, invisible, transparent, off-page or sub-3-pt characters |

## 2. Type-size options (tested on Fig. 2)

| Option | Text | Scripts | Fig. 2 at 127 mm | Decision |
|---|---|---|---|---|
| A | 10 pt | 7.1 pt (the standard 70% ratio) | Teacher Backbone and Teacher FPN touch, so their arrow has no length. "Input Image" runs off the left edge and *p_i(c)* off the right. "Student Stream" overlaps Hint Loss. The legend fills the full width. Fig. 3 would not fit at all: seven 10 pt columns need about 140 mm | rejected |
| **B** | **8 pt** | **7.1 pt** | fits with 3 mm gaps between all connected boxes and no clipping; layout close to the previous one | **chosen** |

Renders: `working\r13\build\fig2_proposed_extreme_rcnn_optionA_10pt.png` (option A) and the final Fig. 2. Option B reaches 7 pt for scripts in every figure, so no figure falls short.

## 3. Colour roles (grayscale-safe)

Every role differs by shape, line style or text as well as by colour. Grey values are as printed on a grayscale printer (0 = black, 1 = white).

| Role | Fill / line | Grey of fill | Non-colour cue |
|---|---|---|---|
| Frozen module | `#E4EDF8` / `#2C5A92` | 0.92 | **double outline** |
| Trainable module | `#F7D6B0` / `#A9530F` | 0.86 | single outline, rounded |
| Loss or objective | `#F0C9C9` / `#A82A2A` | 0.83 | **square corners** |
| Data: inputs, sets, outputs | `#DCEFE2` / `#2A7347` | 0.91 | name in the box |
| Control: gates, weights, calibration | `#FBEFB8` / `#7D6400` | 0.93 | name in the box |
| Process step or device | white / `#5A606B` | 1.00 | name in the box |
| Container | `#F5F6F8` / `#7A7F89` | 0.96 | dashed outline, bold title above the top-left corner |

All text is `#1F2329` (contrast 15.8:1 on white and at least 10:1 on every fill). Container titles and notes are `#454A53` (at least 5.7:1). Red arrow labels are `#B03030` (6.3:1 on white). They are only used on white or on container grey (5.9:1).

## 4. Box vocabulary

- **Shapes:** rounded rectangle (1.2 mm radius) for modules, data, control and steps; square-cornered rectangle for losses; trapezium for backbones (Figs. 1 and 6a, as before); pentagon for RoI and embedding points; hexagon for vectors (**v**_i, **r**_i); circle for operators (Σ, ⊖, ⊗); small square for outputs (*p_i(c)*, *b_i*).
- **Size:** minimum 8 mm high and 12 mm wide; padding 1.2 mm horizontal and 0.8 mm vertical. Box text is regular weight, 8 pt. Only container titles are bold.
- **Grid:** coordinates on a 0.5 mm grid. Gap between two boxes joined by an arrow at least 3 mm. Container padding 2 mm.

## 5. Arrow vocabulary

| Meaning | Style | Legend text |
|---|---|---|
| Data flow | dark solid, 0.8 pt, filled Latex tip | Data Flow |
| Loss or distillation link | red dashed (3 pt on, 1.8 pt off), 0.8 pt | Loss / Distill |
| Pairwise metric | blue dotted (not used in any redrawn figure) | Pairwise Metric |
| Neutral relation ("Fixed Seeds", Fig. 11) | grey solid, 0.6 pt, italic label | (labelled on the arrow) |
| Fig. 3 connectors | red solid (modified block) and red dashed (new module) | Architectural Delta, New Module |
| Two-way relations (Fig. 6a "Align", Fig. 7) | heads at both ends; dashed where the original was dashed | |

A line that runs into a junction dot ends at the dot without an arrowhead; the arrowheads are on the branches.

## 6. Legend rules

- **One design:** a framed row under the figure, centred, entries in this order: Frozen, Trainable, Data Flow, Loss / Distill, Pairwise Metric, Defect Box.
- **Symbols:** Frozen and Trainable use box swatches (double and single outline), because those are the cues the figures use. They are no longer icons, since no block carries an icon (Fig. 10's Teacher Anchor keeps its snowflake inside the box).
- **Entries:** a legend lists only what the figure draws. Fig. 3 keeps its own four entries.
- **Defect Box:** stays in Figs. 1 and 2, because their photo thumbnail shows the red defect box.

## 7. Layout rules

- Left-to-right flow, boxes aligned on rows and columns, orthogonal connectors, no overlap and no clipping.
- Legends inside the figure width, container titles above the top-left corner.
- Panel titles inside a graphic only where they add information beyond the subcaption (Figs. 4a, 4b and 6b keep theirs).

## 8. Pipeline

You chose TikZ with pdfLaTeX (Step 0 decision). The HTML route was not used, and no skill, package or font was installed. The only new LaTeX package call, `fix-cm`, is part of the LaTeX base distribution already in the portable TeX Live.

## 9. Merges

None applied. Options are listed in `MERGE_OPTIONS.md`.
