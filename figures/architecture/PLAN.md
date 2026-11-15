# PLAN (fig:plan, draft of 2026-11-15) -- primary figure: Extreme R-CNN architecture

Source of content: Fig. 2 (`manuscript/figures/src/fig2_proposed_extreme_rcnn.tex`, label `fig:proposed_architecture`), its caption,
and Section 4.2 (`04_proposed_methodology.tex` l. 36). Nothing outside these is drawn (no new block, arrow, number or label).

Components (exact wording): Input Image (photo thumbnail with defect box); Sample Synthesis; Teacher Stream {Teacher Backbone,
Teacher FPN} (frozen); Student Stream {Student Backbone, Student FPN, RPN Module, RoI} (trainable); Hint Loss; Decoupled Heads
{FC Head, Conv Head, Triplet Loss}; outputs p_i(c), b_i.

Data flow (solid): Input -> Sample Synthesis -> split -> Teacher Backbone -> Teacher FPN; split -> Student Backbone -> Student FPN
-> RPN Module -> RoI; Student FPN -> RoI (bypass); RoI -> split -> FC Head -> p_i(c); split -> Conv Head -> b_i.
Losses (dashed): Teacher FPN -> Hint Loss <- Student FPN; FC Head -> Triplet Loss.
Not in this figure (they are in Figs. 5, 8, 9): cosine classifier details, total-loss weights, two-stage schedule.

Layout grid: 127.0 x 61.9 mm (same size as the current Fig. 2, so no float moves); 0.5 mm grid; three rows
(teacher y=48, losses y=34, student y=18.5 mm); columns aligned (backbone 44.5, FPN/Hint 61.5, heads 105 mm);
>= 3 mm between connected boxes; containers padded 2 mm, bold titles above top-left; legend centred at the bottom.

Palette (figjournal.tex, grayscale-checked): frozen = blue fill + double outline; trainable = orange, single outline;
loss = red, square corners; data = green; text #1F2329 on all fills (>= 10:1). Lines 0.5/0.6/0.8 pt; 8 pt text, 7.1 pt scripts,
Latin Modern Roman + Computer Modern math.

Legend: Frozen, Trainable, Data Flow, Loss / Distill, Defect Box (all drawn).

Figure list: (1) arch_overview -- primary, replaces Fig. 2 if the audit passes and content is identical.
(2) optional, only if budget remains: training protocol (Fig. 9), decoupled head (Fig. 5).

Exports: arch_overview.tex (source), .pdf (vector, live text), .svg (text as <text>), .png (400 dpi).
Status tags: data = none needed (schematic); style = journal (IJPRAI); integrity = content traced to paper (QC_REPORT.md).
Skills: fig:plan, tikz-academic, academic-diagram, fig:audit used; auto-figures not used for drawing (its HTML/Arial,
question-gate workflow conflicts with the TikZ + Latin Modern rule and the no-questions instruction).
