# Wording and symbol changes inside the figures (round 13, draft of 2026-11-15)

Every change to the text of a figure, with the exact old text. Everything not listed here is word for word as before. The word-by-word comparison is in `content_check_DRAFT.txt`.

## 1. Legend entries removed (item not drawn in the figure; decisions F3, F9)

| Figure | Removed entries (exact text) | Entries kept |
|---|---|---|
| Fig. 1 | "Loss Link" | Trainable, Data Flow, Defect Box |
| Fig. 8 | "Frozen", "Pairwise Metric", "Defect Box" | Trainable, Data Flow, Loss / Distill |
| Fig. 10 | "Trainable", "Pairwise Metric", "Defect Box" | Frozen, Data Flow, Loss / Distill |
| Fig. 11 | "Frozen", "Trainable", "Loss / Distill", "Pairwise Metric", "Defect Box" | Data Flow |
| Fig. 17 | "Frozen", "Trainable", "Pairwise Metric", "Defect Box" | Data Flow, Loss / Distill |

## 2. Legend entries reworded (one legend design for shared elements)

| Figure | Before | After |
|---|---|---|
| Fig. 2 | "Loss Link" | "Loss / Distill" |
| Fig. 9 | "Frozen Parameter" | "Frozen" |
| Fig. 9 | "Trainable Parameter" | "Trainable" |
| Fig. 9 | "Weight / Data Flow" | "Data Flow" |
| Fig. 9 | "Supervisory Distillation" | "Loss / Distill" |

## 3. Legend symbols changed (text unchanged)

| Figures | Before | After |
|---|---|---|
| 1, 2, 8, 9, 10 | "Frozen" with a snowflake icon, "Trainable" with a flame icon | "Frozen" with a double-outlined blue box, "Trainable" with an orange box: the cues the figures actually use |

## 4. Panel titles removed (they repeat the subcaption; decision F2)

| Figure | Removed text | Subcaption |
|---|---|---|
| Fig. 5a | "TwoMLP Classification Branch" | (a) TwoMLP Classification Branch |
| Fig. 5b | "Conv-4 BN Regression Branch" | (b) Conv-4 BN Regression Branch |
| Fig. 6a | "Multi-Scale Feature Matching" | (a) Multi-Scale Feature Matching |
| Fig. 7a | "Before Triplet Loss:" (the condition $D_{an} \le D_{ap} + m$ stays as a label) | (a) Before Triplet Loss |
| Fig. 7b | "After Triplet Loss:" (the condition $D_{an} > D_{ap} + m$ stays as a label) | (b) After Triplet Loss |

**Kept, because they differ from their subcaptions:**
- Fig. 4a: "Cropping & Photometric Engine" (subcaption "Instance Cropping and Perturbations").
- Fig. 4b: "Canvas Blending & Placement" (subcaption "Neutral Canvas Placement").
- Fig. 6b: "Base-Gated Loss Formulation" (subcaption "Base-Gated Supervision Flow").

My Step 1 flag F2 said all panels in Figs. 4-7 repeat their subcaption; that was not exact for these three.

## 5. Line breaks only (same words)

| Figure | Before | After |
|---|---|---|
| Fig. 2 | "Triplet Loss", "Conv Head" on one line | two lines each |
| Fig. 3 | row labels "Baseline / Faster / R-CNN" and "Proposed / Extreme / R-CNN" on three lines at the left | one line each: "Baseline Faster R-CNN" above the top row, "Proposed Extreme R-CNN" below the bottom row |
| Fig. 7a | note on one line (it did not fit at 8 pt) | "Overlapping defect representation / in metric space" |
| Fig. 10 | "Teacher Anchor / θ_base ❄" | "Teacher / Anchor / θ_base ❄" |
| Fig. 11 | "Fixed Seeds" | "Fixed / Seeds" |

## 6. Style changes that touch meaning (no words changed)

- **Fig. 11 "Fixed Seeds"** is now a grey neutral arrow, no longer the red dashed loss style (decision F7). Source and target are the same.
- **Fill roles** were made consistent, so that orange means a trainable module and red a loss everywhere:
  - Fig. 2: Sample Synthesis orange to green (data).
  - Fig. 4: "3. Perturb" and "5. Spatial Placement" orange to white (process step).
  - Fig. 10: Phases 1, 2, 4 and 6 orange to white (process step).
  - Fig. 11: Base Pre-Training and Few-Shot Support orange to green (data). Novel Defects keeps red but with rounded corners; it is a class group, not a loss.
  - Fig. 17: Extreme R-CNN, Industrial PLC, Fail-Safe State and Pneumatic Arm to white (device). The Fail-Safe State was green and the Pneumatic Arm was in the loss style.
- **Frozen modules** have a double outline (Teacher Backbone and Teacher FPN in Figs. 2 and 6a; Teacher Anchor and Teacher Stream in Figs. 9 and 10).
- **Colours of titles and labels:** box text is now regular weight instead of bold. The Fig. 7 conditions are black instead of red or green, and arrow labels are black or dark red instead of coloured bold.
- **Arrowheads at junction dots removed** (the connection is unchanged, and the heads are on the branches): Fig. 1 Box Head to split; Fig. 2 Sample Synthesis to split and RoI to split; Fig. 8 Gradient to split; Fig. 9 Head Surgery to split.
- **Arrows given length** (they had zero length before; direction kept):
  - Fig. 2: Conv Head to *b_i*.
  - Fig. 5a: FC1 to FC2.
  - Fig. 5b: Conv-4 to Flatten & Linear FC.

## 7. Text layer

Fig. 7b: the hat in ‖**v̂**‖₂ now extracts as `^` (U+005E) instead of `ˆ` (U+02C6). This is the same accent; the `cmap` package maps it differently from the previous Tectonic build. The visible glyph is unchanged.
