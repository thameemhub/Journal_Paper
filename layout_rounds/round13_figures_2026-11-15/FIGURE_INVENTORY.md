# Step 1: figure inventory, Figs. 1-11 and 17 (report only, draft of 2026-11-15)

Nothing in the manuscript or its figures was changed. State measured: manuscript commit `8adbd46`, current pdfLaTeX draft.

**Renders at 200 dpi:** `inventory\png\figNN[_panel]_current_200dpi.png`, 16 files (Figs. 4-7 have two panels each). Contact sheets: `inventory\sheet_A.png` to `sheet_F.png`.

**Measurements:** `layout_tools/figure_inventory.py`; raw data in `inventory\inventory.json`. Sizes are at final print size, the figure scaled to its width in the paper. Panel widths are 0.48 of the text width.

## 1. Summary table

| Fig. | Page | Source (`figures\src\`) | Drawn as | Size in print (mm) | Smallest regular text | Sub/superscripts | Stroke widths in print (pt) | Legend |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | `fig1_faster_rcnn_baseline.tex` | TikZ, standalone PDF, one PNG thumbnail | 127.0 × 58.8 | 7.04 | 4.74 (*i*) | 0.32, 0.5, 0.6, 0.7, 0.9, 2.19 | own, 4 entries |
| 2 | 10 | `fig2_proposed_extreme_rcnn.tex` | same | 127.0 × 61.9 | 7.04 | 4.74 | 0.32, 0.5, 0.6, 0.7, 0.9, 2.19 | own, 5 entries |
| 3 | 10 | `fig3_change_map.tex` | TikZ (own box style) | 127.0 × 58.8 | 7.04 | none | 0.5, 0.6, 0.7 | own, 4 entries |
| 4a | 12 | `fig_supp4a_synth_perturb.tex` | TikZ, one PNG thumbnail | 61.0 × 43.1 | 7.04 | 4.74 | 0.5, 0.7, 0.9, 1.89 | none |
| 4b | 12 | `fig_supp4b_synth_canvas.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 (syn) | 0.5, 0.7, 0.9 | none |
| 5a | 14 | `fig_supp1a_head_cls.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 | 0.5, 0.7, 0.9 | none |
| 5b | 14 | `fig_supp1b_head_reg.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 | 0.5, 0.7, 0.9 | none |
| 6a | 16 | `fig_supp2a_hint_extract.tex` | TikZ, one PNG thumbnail | 61.0 × 43.1 | 7.04 | none | 0.5, 0.7, 0.9, 1.89 | none |
| 6b | 16 | `fig_supp2b_hint_loss.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 (*S*, *T*, 2, *F*, *d*, base) | 0.5, 0.7, 0.9 | none |
| 7a | 17 | `fig_supp3a_triplet_before.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 (*ap*, *an*) | **0.36**, 0.5, 0.58, 0.9 | none |
| 7b | 17 | `fig_supp3b_triplet_after.tex` | TikZ | 61.0 × 43.1 | 7.04 | 4.74 | 0.5, 0.68, 0.7, 0.81, 0.9 | none |
| 8 | 19 | `fig3_loss_flow.tex` | TikZ | 127.0 × 58.8 | 7.04 | 4.74 (FasterRCNN, hint, tri, θ, total) | 0.32, 0.5, 0.6, 0.7, 0.8, 0.9 | shared, 6 entries |
| 9 | 20 | `fig_supp5_training_schedule.tex` | TikZ | 127.0 × 58.8 | 7.04 | none | **0.05**, 0.32, 0.5, 0.7, 0.9 | own, 4 entries |
| 10 | 22 | `fig1_pipeline_overview.tex` | TikZ | 127.0 × 58.8 | 7.04 | 4.74 (base) | 0.32, 0.5, 0.6, 0.7, 0.9 | shared, 6 entries |
| 11 | 23 | `fig5_dataset_splits.tex` | TikZ | 127.0 × 58.8 | 7.04 | 4.74 (base, novel) | 0.32, 0.5, 0.6, 0.7, 0.9 | shared, 6 entries |
| 17 | 42 | `fig6_deployment_pipeline.tex` | TikZ | 127.0 × 58.8 | 7.04 | 4.74 (∗, conf, delay) | 0.32, 0.5, 0.6, 0.7, 0.9 | shared, 6 entries |

All figures are TikZ `standalone` documents. They are drawn on a 160 mm (full width) or 76.8 mm (panel) frame, scaled by 0.794 with `transform shape`, built with pdfLaTeX and placed with `\includegraphics[width=\textwidth]`. No `\resizebox`. The text is real text in all of them.

- **Fonts:** Latin Modern Roman 9 for words, regular and bold, italic in places. Computer Modern for math (CMMI, CMR, CMSY, CMEX), which is the design Latin Modern is based on.
- **The 0.5 entries are 0.496 pt.** Their 0.5 pt source lines are scaled by 0.794 and then by 1.25 (the figure is placed 1.25 times its natural size), so they come out just under 0.5 pt.
- **Below 0.5 pt:**
  - 0.32 pt: the snowflake and flame icons, in the legends of Figs. 1, 2, 8, 9, 10, 11 and 17.
  - 0.36 pt: one element in Fig. 7a.
  - 0.05 pt: one filled shape in Fig. 9.

## 2. Shared elements (one style will cover these)

| Element | Where | Defined in |
|---|---|---|
| Shared legend `\drawUnifiedLegend` (Frozen, Trainable, Data Flow, Loss / Distill, Pairwise Metric, Defect Box) | Figs. 8, 10, 11, 17 | `figstyle.tex` |
| Own legends with a different set or wording | Fig. 1 (Trainable, Data Flow, Loss Link, Defect Box), Fig. 2 (Frozen, Trainable, Data Flow, Loss Link, Defect Box), Fig. 3 (Baseline Block, Proposed Block, Architectural Delta, New Module), Fig. 9 (Frozen Parameter, Trainable Parameter, Weight / Data Flow, Supervisory Distillation) | in each figure file |
| No legend | Figs. 4-7 | |
| Box families | `module`, `encoder` (trapezoid), `neck`, `loss_box`, `token_in` (pentagon), `token_out` (hexagon), `output_sq`, `op_circle`, `thumb`, `group_dashed`; each with an `_h` variant for half-width panels | `figstyle.tex` |
| Box style not from the shared file | Fig. 3 (`cmap_box`, `cmap_absent`) | `fig3_change_map.tex` |
| Colour roles | frozen (blue), trainable (orange), loss (red), data (green), decision (yellow), container (grey), red connector (Fig. 3) | `figstyle.tex` |
| Arrow styles | `aData` (dark solid), `aGrad` (red dashed), `aOptional` (blue dotted), `aBi` (dashed, two heads); Fig. 3 and Figs. 6a and 7b set arrow tips by hand | `figstyle.tex`, plus local |
| Container titles | bold grey in Figs. 1, 4, 5, 6, 8, 10, 11, 17; regular grey in Figs. 2 and 9; coloured bold in Fig. 7 | each file |
| Panel titles inside the graphic | Figs. 4-7: each panel repeats its subcaption as a title | each file |

## 3. Figure by figure: components, arrows, defects

"Components" lists every block and label as it appears; Appendix A has the full text of each figure for the later content check. "Arrows" follows the data flow as drawn. "Defects" are what I saw on the 200 dpi renders, plus the automatic checks.

### Fig. 1, Faster R-CNN baseline (`fig1_faster_rcnn_baseline.tex`)
**Caption:** "Standard Faster R-CNN baseline under the Two-Stage Fine-Tuning Approach (TFA). A ResNet-50 backbone with Feature Pyramid Network (FPN) feeds the RPN, and a single box head shares parameters between classification and bounding-box regression. Snowflake icons mark modules frozen during Stage 2 adaptation; flame icons mark trainable predictors."
**Components:** Input Image (photo thumbnail); dashed container "Faster R-CNN (Detectron2)" holding ResNet-50 Backbone (trapezoid), FPN Neck, RPN Module; RoI (pentagon); Box Head; two output squares with *p_i(c)* and *b_i*. Legend: Trainable, Data Flow, Loss Link, Defect Box.
**Arrows:** Input → Backbone → FPN Neck → RPN → RoI → Box Head → fork to *p_i(c)* and *b_i*; FPN Neck → down, right and up into RoI. All solid dark.
**Defects:**
1. A large empty band (about 20 mm) between the diagram and the legend; the diagram sits high in its frame.
2. The legend lists "Loss Link" and "Defect Box"; no loss link and no defect box appear in the figure.
3. The caption speaks of snowflake icons for frozen modules, but the figure has no snowflake and its legend has no "Frozen" entry. See FIGURE_FLAGS F4.
4. Only the backbone is a trapezoid; FPN is taller than the other blocks; block heights vary.
5. The container title is bold, unlike Fig. 2.

### Fig. 2, proposed Extreme R-CNN (`fig2_proposed_extreme_rcnn.tex`)
**Caption:** "Proposed Extreme R-CNN architecture tailored for high-speed container defect inspection. Synthesized training samples enter dual-stream Teacher and Student networks. Intermediate FPN feature divergence is penalized by masked hint loss (λ_d = 10.0). Pooled RoI features branch into decoupled heads: a TwoMLP classification head regularized by Siamese cosine triplet loss (λ_t = 0.5, m = 0.3), and a Conv-4 regression head for tight boundary localization."
**Components:** Input Image (thumbnail), Sample Synthesis; container "Teacher Stream" with Teacher Backbone and Teacher FPN; Hint Loss; container "Student Stream" with Student Backbone, Student FPN, RPN Module, RoI; container "Decoupled Heads" with Triplet Loss, FC Head, Conv Head; output squares *p_i(c)* and *b_i*. Legend: Frozen, Trainable, Data Flow, Loss Link, Defect Box.
**Arrows:** Input → Sample Synthesis → fork to Teacher Backbone and Student Backbone; Teacher Backbone → Teacher FPN; Student Backbone → Student FPN → RPN → RoI; Student FPN → RoI (bypass below); RoI → fork to FC Head and Conv Head; FC Head → *p_i(c)*; Conv Head → *b_i*. Red dashed: Teacher FPN → Hint Loss ← Student FPN; FC Head → Triplet Loss.
**Defects:**
1. **The *b_i* square overlaps the Conv Head box.** The arrow between them has no length, so only a reversed-looking arrow head shows ("◀"). In the source the arrow runs Conv Head → *b_i*.
2. The "(" of *p_i(c)* crosses the right edge of the "Decoupled Heads" container.
3. The "Student Stream" title sits on the container edge, close to Hint Loss.
4. The Student Stream container nearly touches the Decoupled Heads container (one gap under 2 pt).
5. Teacher FPN has a darker blue fill than Teacher Backbone; Student FPN is larger than the other blocks.
6. The legend has "Defect Box", but no defect box appears; there are no snowflake or flame icons on any block.
7. The container titles are regular weight, while Figs. 1, 8, 10, 11 and 17 use bold.

### Fig. 3, baseline against proposed modules (`fig3_change_map.tex`)
**Caption:** "Baseline Faster R-CNN modules (top row) aligned with the corresponding Extreme R-CNN modules (bottom row). Solid connectors mark modified blocks, and dashed connectors mark new modules."
**Components:** row labels "Baseline Faster R-CNN" and "Proposed Extreme R-CNN"; top row: Single Backbone, Standard Classes, Coupled Head, No Metric Branch (dashed grey), No Feature Distill (dashed grey), Standard Fine-Tune, Standard Transforms (dashed grey); bottom row: Dual-Branch Backbone, Container Defects, Decoupled FC / Conv, Semi-Hard Triplet, Base-Gated Distill, Two-Stage Schedule, Sample Synthesis. Legend: Baseline Block, Proposed Block, Architectural Delta, New Module.
**Arrows:** seven vertical red connectors, top to bottom: solid in columns 1, 2, 3 and 6, dashed in columns 4, 5 and 7.
**Defects:**
1. "Proposed Block" runs 2.8 pt past the right edge of the legend frame.
2. The row label "Proposed" touches the "Dual-Branch Backbone" box.
3. "Dual-Branch Backbone" fills its box to the edges.
4. The box style (`cmap_box`, regular text) differs from all other figures (bold text, `figstyle.tex`).
5. The connectors are long (about 25 mm) and the rows are far apart, while the boxes are cramped.
6. Bottom row colours: orange, red and green for "proposed", but the legend shows only orange "Proposed Block".

### Fig. 4, instance-level sample synthesis (`fig_supp4a_synth_perturb.tex`, `fig_supp4b_synth_canvas.tex`)
**Caption:** "Instance-level sample synthesis pipeline. (a) Random photometric perturbations and spatial transformations applied to annotated defect instances. (b) Placement on a zero-padded neutral canvas, giving context-free training instances. Synthesis increases exemplar variety but may introduce a domain gap for small closures, whose body context is absent."
**Components (a):** title "Cropping & Photometric Engine"; 1. Support (thumbnail); 2. Instance Crop *C_i*; 3. Perturb Gain / Noise; 4. Transformed Crop *C̃_i*. **(b):** title "Canvas Blending & Placement"; 5. Spatial Placement; 6. Synthesized Canvas *X̃*; three grey bullet lines: "Zero-padded canvas *X̃* = **0**", "Rejection sampling (IoU = 0)", "Injection rate *p*_syn = 0.5".
**Arrows:** (a) Support → Instance Crop → (down) Perturb → Transformed Crop. (b) Spatial Placement → Synthesized Canvas. No arrow links (a) to (b).
**Defects:**
1. In (b) the bullet text is light grey; it is the lowest-contrast text in the set.
2. (b) leaves the lower third empty; the two panels are unbalanced.
3. The panel titles repeat the subcaptions (FIGURE_FLAGS F2).
4. The wide tilde touches the box edge in both panels (automatic check, 0.6-0.9 pt).

### Fig. 5, decoupled head micro-architecture (`fig_supp1a_head_cls.tex`, `fig_supp1b_head_reg.tex`)
**Caption:** "Decoupled detection head micro-architecture. (a) Two-layer MLP classification branch generating 1024-dimensional normalized embeddings for cosine classification and triplet metric clustering. (b) Four-layer convolutional regression branch with Batch Normalization preserving spatial feature hierarchies for precise bounding-box parameter estimation."
**Components (a):** title "TwoMLP Classification Branch"; RoI (pentagon) with "Align" below; TwoMLP FC1 + ReLU; TwoMLP FC2 + ReLU; **v**_i (hexagon); Triplet Loss (*m* = 0.3); Cosine Linear Classifier (*s* = 20); output square *p_i(c)*. **(b):** title "Conv-4 BN Regression Branch"; RoI Align; Conv-4 4× Conv+BN; Flatten & Linear FC; **r**_i (hexagon); Bounding Box Regressor; output square *b_i*.
**Arrows:** (a) RoI → FC1 → FC2 → **v**_i; **v**_i → Triplet Loss (red dashed, up); **v**_i → down and left → Cosine Linear Classifier → *p_i(c)*. (b) RoI → Conv-4 → Flatten & Linear FC → **r**_i; **r**_i → down and left → Bounding Box Regressor → *b_i*.
**Defects:**
1. **FC1 and FC2 touch** (no gap), so the FC1 → FC2 arrow has no length and shows only a left-pointing head. The same applies to Conv-4 → Flatten & Linear FC in (b). The direction in the source is left to right.
2. The text fills its boxes: "ReLU" and "FC" touch the box edges (automatic check, 5.5-10.7 pt of the text lies on the border region).
3. The panel titles sit at different heights in (a) and (b), and repeat the subcaptions.
4. "Align" sits under the RoI pentagon as a separate label; the RoI label itself is green bold.

### Fig. 6, feature-level hint distillation (`fig_supp2a_hint_extract.tex`, `fig_supp2b_hint_loss.tex`)
**Caption:** "Feature-level hint distillation. (a) Multi-scale FPN feature matching between the student and the frozen teacher across levels P_2-P_6. (b) Base-gated supervision: the feature divergence is gated by 1_base, so distillation acts on base packaging features and is meant not to inhibit novel defect adaptation."
**Components (a):** title "Multi-Scale Feature Matching"; Input (thumbnail); Teacher Backbone (trapezoid); Teacher FPN; Student Backbone (trapezoid); Student FPN; red label "Align". **(b):** title "Base-Gated Loss Formulation"; **F**^S − **F**^T; ⊖ circle; Feature Loss ‖·‖²_F; Hint Loss λ_d = 10.0; Base Gate **1**_base(*X*); ⊗ circle; grey italic note "Base: λ_d = 10.0, Novel: 0".
**Arrows:** (a) Input → fork to Teacher Backbone and Student Backbone; each → its FPN; Teacher FPN ↔ Student FPN (red dashed, both ends, "Align"). (b) ⊖ → Feature Loss (red dashed) → Hint Loss (red, down); Base Gate → ⊗ → Hint Loss (up).
**Defects:**
1. (b) has no arrow from **F**^S − **F**^T into ⊖; the expression sits beside the circle. This may be intended, so it is listed in FIGURE_FLAGS F6, not here as a fix.
2. The arrow from ⊗ points up into Hint Loss; Feature Loss also points down into Hint Loss. The order of operations reads ambiguously; also FIGURE_FLAGS F6.
3. The grey italic note is low contrast.
4. The panel titles repeat the subcaptions.
5. "Align" uses a hand-set arrow tip (`>`), unlike the other arrows.

### Fig. 7, triplet embedding space (`fig_supp3a_triplet_before.tex`, `fig_supp3b_triplet_after.tex`)
**Caption:** "Geometric reorganization of the RoI embedding space via Siamese cosine triplet metric learning. (a) Before metric optimization: unconstrained embeddings with ambiguous defect-base boundaries (D_an ≤ D_ap + m). (b) After triplet optimization: compact intra-class clustering with an enforced cosine margin m = 0.3, preventing subtle packaging anomalies from being absorbed into base categories."
**Components (a):** title "Before Triplet Loss: D_an ≤ D_ap + m" (red); pentagons *a*, *p*, *n*; labels D_ap, D_an; grey italic note "Overlapping defect representation in metric space". **(b):** title "After Triplet Loss: D_an > D_ap + m" (green); dashed circle; pentagons *a*, *p*, *n*; labels "pull", "push"; grey italic note "Unit Hypersphere ‖v̂‖₂ = 1, Margin m = 0.3".
**Arrows:** (a) *a* ↔ *p* and *a* ↔ *n*, dashed, two heads. (b) *a* → *p* solid dark ("pull"), *a* → *n* red dashed ("push"), both with hook-shaped heads.
**Defects:**
1. "push" floats far from its arrow; "pull" sits on the circle line.
2. The arrow heads in (b) are hook-shaped, unlike every other figure.
3. The title colour (red, green) carries the before/after meaning; the words also say it, so this is a style point, not a loss of meaning.
4. The grey italic notes are low contrast.
5. One stroke is 0.36 pt.
6. In (b), the hat of **v̂** and the **v** overlap by 3.7 pt in the text layer (normal for an accent, not visible as a defect).

### Fig. 8, loss aggregation and backpropagation (`fig3_loss_flow.tex`)
**Caption:** "Multi-task loss aggregation and differential gradient backpropagation flow. Total loss L_total combines standard detection objectives with masked hint distillation (λ_d = 10.0) and Siamese triplet loss (λ_t = 0.5). Gradients update the decoupled heads at full learning rate (1.0×), the student backbone at fractional rate (0.1×), and leave the teacher completely frozen (0×)."
**Components:** container "Loss Objectives & Weights" with Detection Loss L_FasterRCNN, Hint Distill L_hint, Siamese Triplet L_tri and three Weight boxes (1.0, λ_d = 10.0, λ_t = 0.5); Σ circle; container "Joint Optimization & Updates" with Total Loss L_total, red label "Backprop", Gradient ∇_θ L_total, RoI Heads 1.0× LR, Backbone 0.1× LR. Legend (shared): Frozen, Trainable, Data Flow, Loss / Distill, Pairwise Metric, Defect Box.
**Arrows:** each loss → its weight → Σ; Σ → Total Loss; Total Loss → Gradient (red dashed, "Backprop"); Gradient → fork to RoI Heads and Backbone (red dashed).
**Defects:**
1. The legend has four entries that do not appear in the figure: Frozen, Trainable, Pairwise Metric and Defect Box.
2. The caption mentions the teacher frozen (0×); the figure shows no teacher (FIGURE_FLAGS F5).
3. The fork from Gradient to RoI Heads and Backbone is a short vertical dashed line with arrow heads crowded at the box edges.
4. The two container titles are aligned differently (left, right).
5. Σ is set at 9.49 pt, larger than all other text.
6. Two pairs of boxes are closer than 2 pt.

### Fig. 9, two-stage training schedule (`fig_supp5_training_schedule.tex`)
**Caption:** "Two-stage training lifecycle and optimization schedules. Stage 1 optimizes base packaging representations on 681 images. After head surgery to |C|+1=6 classes, Stage 2 adapts on balanced K=10 support exemplars with frozen-teacher regularization and early stopping, intended to limit catastrophic forgetting."
**Components:** container "Stage 1: Base Pre-Training" with Base Corpus, Base Backbone, Teacher Anchor, RoI Heads; Head Surgery; container "Stage 2: Few-Shot Adaptation" with Support Set, Teacher Stream, Hint Loss, Student Stream, Decoupled Heads, Adapted Model. Legend (own): Frozen Parameter, Trainable Parameter, Weight / Data Flow, Supervisory Distillation.
**Arrows:** Base Corpus → Base Backbone → RoI Heads (down) and → Teacher Anchor → Head Surgery → fork to Teacher Stream and Student Stream; Support Set → Teacher Stream (down); Support Set → right, down, left → Student Stream; Student Stream → Decoupled Heads → Adapted Model. Red dashed: Teacher Stream → Hint Loss; Decoupled Heads side → up → Hint Loss; Hint Loss → Adapted Model.
**Defects:**
1. **The legend frame is cut off at the bottom of the figure** (its lower edge is outside the bounding box).
2. The Support Set → Student Stream line runs down between Teacher Stream and Hint Loss, then doubles back left; it is the hardest path to follow in the set.
3. The red dashed path from the Decoupled Heads branch up to Hint Loss starts from a point on the Student Stream → Decoupled Heads line, which reads as if the data line turned into a loss line.
4. The legend wording differs from the shared legend ("Frozen Parameter", "Weight / Data Flow", "Supervisory Distillation"), and no block carries a frozen or trainable icon.
5. "Base Backbone" has a white fill with an orange outline; all other blocks are filled.
6. The container titles are regular weight.
7. One shape has a 0.05 pt stroke.

### Fig. 10, inspection and adaptation lifecycle (`fig1_pipeline_overview.tex`)
**Caption:** "Industrial inspection and few-shot adaptation lifecycle. Panel (a): offline base pre-training and qualification audit. Panel (b): support acquisition (K = 10), Extreme R-CNN adaptation, confidence threshold calibration (γ*_conf = 0.60), and the proposed inline conveyor deployment with pneumatic fail-safe actuation."
**Components:** panel title "(a) Base Pre-Training & Baseline Screening"; Phase 0: Ingestion; Phase 1: Base Train; Teacher Anchor θ_base (snowflake); Phase 2: TFA Baseline; Decision Gate FNR ≤ 10%?; "Pass"; Deploy TFA. Fail line: "Fail: FNR > 10% ⟹ Extreme R-CNN Few-Shot Adaptation". Panel title "(b) Few-Shot Adaptation & Industrial Deployment"; Phase 3: Support Set; Phase 4: Extreme R-CNN; Phase 5: Calibration; Phase 6: Line Deploy; Production Audit. Legend (shared, 6 entries).
**Arrows:** (a) Phase 0 → Phase 1 → Teacher Anchor → Phase 2 → Decision Gate → (Pass) Deploy TFA. Decision Gate → down → left → down to Phase 3 (red dashed, "Fail"). (b) Phase 3 → Phase 4 → Phase 5 → Phase 6 → Production Audit.
**Defects:**
1. **Both panel containers extend past the left and right edges of the figure** (the bounding box starts at −0.15 and the containers at about −1 pt), so their side edges are clipped.
2. The panel (b) title is right-aligned and sits across the top edge of panel (b), while the panel (a) title is left-aligned above its panel.
3. The red dashed "Fail" line runs through the line of red text.
4. The legend has unused entries (Trainable icon only on Teacher Anchor as a snowflake; no Pairwise Metric, no Defect Box; Loss / Distill used only for the Fail line).
5. There is a large empty band between panel (b) and the legend.
6. Five pairs of boxes are closer than 2 pt; the arrows between them are very short.
7. The caption mentions "pneumatic fail-safe actuation" and "γ*_conf = 0.60", which the figure does not show (FIGURE_FLAGS F5).

### Fig. 11, dataset partitioning (`fig5_dataset_splits.tex`)
**Caption:** "Dataset partitioning and evaluation protocol. The corpus (716 images, 5 classes) is split into base pre-training (681 images), validation (10 images), and held-out test (25 images, 92 ground-truth annotations) sets. Novel defect annotations are removed for base training, following the few-shot evaluation protocol."
**Components:** container "Acquisition Corpus": Universal Corpus 716 Frames, Base Packaging C_base (3 classes), Novel Defects C_novel (2 classes); container "Disjoint Partitions": Base Pre-Training 681 Images, Validation Set 10 Images, Test Benchmark 25 Images; container "Protocol & Evaluation": Few-Shot Support K = 10 Exemplars, Evaluation Suite COCO nAP, FNR; red italic "Fixed Seeds". Legend (shared).
**Arrows:** Universal Corpus → Base Packaging → Novel Defects (down); Universal Corpus → fork to Base Pre-Training, Validation Set, Test Benchmark; Base Pre-Training → Few-Shot Support; Few-Shot Support → Evaluation Suite (red dashed, "Fixed Seeds"); Test Benchmark → Evaluation Suite.
**Defects:**
1. The legend has unused entries (Frozen, Trainable, Pairwise Metric, Defect Box).
2. The legend is left-aligned, while the legends of Figs. 10 and 17 are centred.
3. "Fixed Seeds" is shown as a loss / distill arrow (red dashed), which the legend defines as "Loss / Distill" (FIGURE_FLAGS F7).
4. The caption gives "92 ground-truth annotations"; the figure does not show them (not a defect).

### Fig. 17, inline inspection and reject actuation (`fig6_deployment_pipeline.tex`)
**Caption:** "Industrial inline inspection and pneumatic reject actuation architecture across three functional stations: physical sensing with photoelectric triggering (100 ms cycle at 600 BPM), edge GPU inference with operational thresholding (γ*_conf = 0.60), and PLC-driven pneumatic rejection with fail-safe watchdog diversion."
**Components:** container "Physical Sensing Station": Conveyor Line 600 BPM (1.2 m/s), Line-Scan Optics Diffuse Dome, Optical Trigger Encoder Pulse; container "Edge AI Processing": Extreme R-CNN 46.8 ms Latency, Operating Gate γ*_conf = 0.60, Consensus Logic 2-of-3 Voting; container "Actuation & Rejection": Fail-Safe State Watchdog Stall, Industrial PLC t_delay = d/v, Pneumatic Arm Piston Reject; red labels "Timeout", "Defect Confirmed". Legend (shared).
**Arrows:** Conveyor → Optics → Trigger (down); Trigger → right, up → Extreme R-CNN; Extreme R-CNN → Operating Gate → Consensus Logic (down); Extreme R-CNN → Fail-Safe State (red dashed, "Timeout"); Consensus Logic → right, up → Industrial PLC ("Defect Confirmed"); Industrial PLC → Pneumatic Arm (down).
**Defects:**
1. The legend has unused entries (Frozen, Trainable, Pairwise Metric, Defect Box).
2. "Defect Confirmed" sits in the gap between two containers, partly over the container edges.
3. "(1.2 m/s)" reaches the edge of its box (automatic check, 2.3 pt).
4. **1.2 m/s in the figure, 1.5 m/s in the text** (known item T4; FIGURE_FLAGS F1).
5. Three pairs of boxes are closer than 2 pt.

## 4. Defects common to many figures

| Defect | Figures |
|---|---|
| Sub- and superscripts at 4.74 pt, below the 7 pt minimum | 1, 2, 4, 5, 6b, 7, 8, 10, 11, 17 (every figure with math) |
| Stroke widths below 0.5 pt (legend icons 0.32 pt; 0.36 and 0.05 pt shapes) | 1, 2, 7a, 8, 9, 10, 11, 17 |
| Five different stroke widths in one figure (0.5, 0.6, 0.7, 0.8, 0.9) with no fixed meaning | all full-width figures |
| Legend entries that do not occur in the figure | 1, 2, 8, 10, 11, 17 |
| Four different legends for the same symbols (wording and order differ) | 1, 2, 3, 9 against the shared one |
| Container titles in three styles (bold grey, regular grey, coloured) and two alignments | all |
| Panel titles inside the graphics that repeat the subcaptions | 4, 5, 6, 7 |
| Low-contrast light grey notes | 4b, 6b, 7a, 7b |
| Uneven vertical balance (large empty bands) | 1, 4b, 10 |
| Box heights and widths vary without meaning (FPN, Student FPN, Teacher FPN) | 1, 2 |
| Meaning carried by colour alone: frozen/trainable/loss/data roles are colour fills; the legend shows icons, but the icons appear on only one block (Fig. 10) | all |

## 5. Automatic checks that found nothing

- Text outside the figure page: none.
- Text overlapping other text: none that is visible. The two hits are accent marks over their letters (Fig. 7b) and the "⟹" sign built from two glyphs (Fig. 10).
- Hidden, white or tiny body text: none (the only text under 7 pt is sub- and superscripts).

## 6. What this means for Step 2

- One style file already exists (`figstyle.tex`) and most figures use it. The work is mainly to make it strict (one stroke width per meaning, one legend, one title style, a spacing grid) and to fix layout. Few figures need a new structure.
- **Two rules collide with the current content and need your decision in Step 2:**
  1. **Sub- and superscripts at 7 pt** would need base text at about 10 pt (LaTeX sets scripts at 70%) or a larger script size. Either changes how the figures look, though not what they say.
  2. **Legends and panel titles** carry text that is wrong (unused entries) or duplicated (titles = subcaptions). Removing them changes wording inside the figures, which your rule 1 forbids without approval (FIGURE_FLAGS F2, F3).
## Appendix A. Every text line in each figure (the content checklist)

Extracted from the PDF text layer of the current figure, top to bottom. Math is shown as the text layer stores it (subscripts follow their base). This list is what the redraw will be checked against.

### Fig. 1, `fig1_faster_rcnn_baseline.tex`

`Faster R-CNN (Detectron2)` | `Input Image` | `ResNet-50` | `Backbone` | `FPN` | `Neck` | `RPN` | `Module` | `RoI` | `Box Head` | `p i ( c )` | `b i` | `Trainable` | `Data Flow` | `Loss Link` | `Defect Box`

### Fig. 2, `fig2_proposed_extreme_rcnn.tex`

`Teacher Stream` | `Student Stream` | `Decoupled Heads` | `Input Image` | `Sample` | `Synthesis` | `Teacher` | `Backbone` | `Student` | `Backbone` | `Teacher` | `FPN` | `Student` | `FPN` | `Hint Loss` | `RPN` | `Module` | `RoI` | `FC Head` | `Conv Head` | `Triplet Loss` | `p i ( c )` | `b i` | `Frozen` | `Trainable` | `Data Flow` | `Loss Link` | `Defect Box`

### Fig. 3, `fig3_change_map.tex`

`Baseline` | `Faster` | `R-CNN` | `Proposed` | `Extreme` | `R-CNN` | `Single` | `Backbone` | `Standard` | `Classes` | `Coupled` | `Head` | `No Metric` | `Branch` | `No Feature` | `Distill` | `Standard` | `Fine-Tune` | `Standard` | `Transforms` | `Dual-Branch` | `Backbone` | `Container` | `Defects` | `Decoupled` | `FC / Conv` | `Semi-Hard` | `Triplet` | `Base-Gated` | `Distill` | `Two-Stage` | `Schedule` | `Sample` | `Synthesis` | `Baseline Block` | `Proposed Block` | `Architectural Delta` | `New Module`

### Fig. 4 (Instance Cropping and Perturbations), `fig_supp4a_synth_perturb.tex`

`1. Support` | `2. Instance` | `Crop C i` | `3. Perturb` | `Gain / Noise` | `4. Transformed` | `Crop ˜ C i` | `Cropping & Photometric Engine`

### Fig. 4 (Neutral Canvas Placement), `fig_supp4b_synth_canvas.tex`

`5. Spatial` | `Placement` | `6. Synthesized` | `Canvas ˜` | `X` | `• Zero-padded canvas ˜` | `X = 0` | `• Rejection sampling ( IoU = 0 )` | `• Injection rate p syn = 0 . 5` | `Canvas Blending & Placement`

### Fig. 5 (TwoMLP Classification Branch), `fig_supp1a_head_cls.tex`

`TwoMLP Classification Branch` | `Triplet Loss` | `( m =0 . 3 )` | `RoI` | `Align` | `TwoMLP` | `FC1 +` | `ReLU` | `TwoMLP` | `FC2 +` | `ReLU` | `v i` | `Cosine Linear` | `Classifier ( s =20 )` | `p i ( c )`

### Fig. 5 (Conv-4 BN Regression Branch), `fig_supp1b_head_reg.tex`

`Conv-4 BN Regression Branch` | `RoI` | `Align` | `Conv-4` | `4 ×` | `Conv+BN` | `Flatten &` | `Linear` | `FC` | `r i` | `Bounding Box` | `Regressor` | `b i`

### Fig. 6 (Multi-Scale Feature Matching), `fig_supp2a_hint_extract.tex`

`Input` | `Teacher` | `Backbone` | `Teacher` | `FPN` | `Student` | `Backbone` | `Student` | `FPN` | `Align` | `Multi-Scale Feature Matching`

### Fig. 6 (Base-Gated Supervision Flow), `fig_supp2b_hint_loss.tex`

`⊖` | `F S − F T` | `Feature Loss` | `∥· ∥ 2` | `F` | `Base Gate` | `1 base ( X )` | `⊗` | `Hint Loss` | `λ d = 10 . 0` | `Base: λ d = 10 . 0 , Novel: 0` | `Base-Gated Loss Formulation`

### Fig. 7 (Before Triplet Loss), `fig_supp3a_triplet_before.tex`

`a` | `p` | `n` | `D ap` | `D an` | `Before Triplet Loss: D an ≤ D ap + m` | `Overlapping defect representation in metric space`

### Fig. 7 (After Triplet Loss), `fig_supp3b_triplet_after.tex`

`a` | `p` | `n` | `pull` | `push` | `After Triplet Loss: D an > D ap + m` | `Unit Hypersphere ∥ ˆ v ∥ 2 = 1 , Margin m = 0 . 3`

### Fig. 8, `fig3_loss_flow.tex`

`Loss Objectives & Weights` | `Joint Optimization & Updates` | `Detection Loss` | `L FasterRCNN` | `Hint Distill` | `L hint` | `Siamese Triplet` | `L tri` | `Weight` | `1 . 0` | `Weight` | `λ d = 10 . 0` | `Weight` | `λ t = 0 . 5` | `∑` | `Total Loss` | `L total` | `Gradient` | `∇ θ L total` | `Backprop` | `RoI Heads` | `1 . 0 × LR` | `Backbone` | `0 . 1 × LR` | `Frozen` | `Trainable` | `Data Flow` | `Loss / Distill` | `Pairwise Metric` | `Defect Box`

### Fig. 9, `fig_supp5_training_schedule.tex`

`Stage 1: Base Pre-Training` | `Stage 2: Few-Shot Adaptation` | `Base Corpus` | `Base` | `Backbone` | `RoI Heads` | `Teacher` | `Anchor` | `Head` | `Surgery` | `Support Set` | `Teacher` | `Stream` | `Student` | `Stream` | `Hint Loss` | `Decoupled` | `Heads` | `Adapted` | `Model` | `Frozen Parameter` | `Trainable Parameter` | `Weight / Data Flow` | `Supervisory Distillation`

### Fig. 10, `fig1_pipeline_overview.tex`

`(a) Base Pre-Training & Baseline Screening` | `(b) Few-Shot Adaptation & Industrial Deployment` | `Phase 0:` | `Ingestion` | `Phase 1:` | `Base Train` | `Teacher Anchor` | `θ base` | `Phase 2:` | `TFA Baseline` | `Decision Gate` | `FNR ≤ 10% ?` | `Deploy` | `TFA` | `Pass` | `Phase 3:` | `Support Set` | `Phase 4:` | `Extreme R-CNN` | `Phase 5:` | `Calibration` | `Phase 6:` | `Line Deploy` | `Production` | `Audit` | `Fail: FNR > 10% = ⇒ Extreme R-CNN Few-Shot Adaptation` | `Frozen` | `Trainable` | `Data Flow` | `Loss / Distill` | `Pairwise Metric` | `Defect Box`

### Fig. 11, `fig5_dataset_splits.tex`

`Acquisition Corpus` | `Disjoint Partitions` | `Protocol & Evaluation` | `Universal Corpus` | `716 Frames` | `Base Packaging` | `C base (3 classes)` | `Novel Defects` | `C novel (2 classes)` | `Base Pre-Training` | `681 Images` | `Validation Set` | `10 Images` | `Test Benchmark` | `25 Images` | `Few-Shot Support` | `K = 10 Exemplars` | `Evaluation Suite` | `COCO n AP , FNR` | `Fixed Seeds` | `Frozen` | `Trainable` | `Data Flow` | `Loss / Distill` | `Pairwise Metric` | `Defect Box`

### Fig. 17, `fig6_deployment_pipeline.tex`

`Physical Sensing Station` | `Edge AI Processing` | `Actuation & Rejection` | `Conveyor Line` | `600 BPM ( 1 . 2 m / s )` | `Line-Scan Optics` | `Diffuse Dome` | `Optical Trigger` | `Encoder Pulse` | `Extreme R-CNN` | `46 . 8 ms Latency` | `Operating Gate` | `γ ∗` | `conf = 0 . 60` | `Consensus Logic` | `2-of-3 Voting` | `Fail-Safe State` | `Watchdog Stall` | `Industrial PLC` | `t delay = d/v` | `Pneumatic Arm` | `Piston Reject` | `Timeout` | `Defect` | `Confirmed` | `Frozen` | `Trainable` | `Data Flow` | `Loss / Distill` | `Pairwise Metric` | `Defect Box`
## Stopped here. Nothing was changed. Waiting for your approval before Step 2.
