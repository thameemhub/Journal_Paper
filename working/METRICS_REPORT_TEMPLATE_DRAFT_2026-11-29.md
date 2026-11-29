# Results Report: Metrics to Fill In

**Paper:** Extreme R-CNN, few-shot container defect detection
**Template date:** 2026-11-29
**Filled by:** ____________  **Date filled:** ____________

How to fill this in:
- Give every number with **3 decimals** (for example 0.882). Times go in ms or min as each column says.
- Leave a cell **blank** if the run did not record that value. Do not estimate. Write `NA` if the metric does not apply to that method.
- Give **one row per seed**. I compute the mean and std (n−1) from those rows, so you don't need to.
- Attach the raw output files listed in Part F. I check every number against them.

---

## Part 0: Run information (fill once for each notebook or run)

| Field | Our runs (V0–V4) | Other methods | External E2 |
|---|---|---|---|
| Notebook file name / Kaggle version | | | |
| Kaggle run date | | | |
| GPU (e.g. T4, P100) | | | |
| Seeds used (list) | | | |
| Support shots K | | | |
| Optimizer (SGD / AdamW) | | | |
| Learning rate (Stage 1 / Stage 2) | | | |
| Iterations or epochs (Stage 1 / Stage 2) | | | |
| Batch size | | | |
| Init weights (ImageNet / COCO) | | | |
| Confidence threshold chosen on validation set (value) | | | |
| How the threshold was chosen (e.g. macro-F1 grid 0.10–0.95 on val) | | | |
| Train / val / test images | 681 / 10 / 25 | | |
| Test ground-truth boxes (total / defect) | 92 / 28 | | |
| AP definition (COCO 101-pt / VOC 11-pt / all-point) | | | |
| Anything that crashed or was re-run | | | |

---

## Part A: Our method on the primary dataset (K = 10)

### A1. Per-seed results, all variants (Tables 6, 8, 9)

V0 = TFA cosine head, V1 = +synthesis, V2 = unfrozen, V3 = +hint distillation, V4 = full Extreme R-CNN.

| Variant | Seed | nAP50 | bAP50 | mAP50 | mAP50:95 | AP50 no-cap | AP50 crumbled | AP50 cap | AP50 label | AP50 not-crumbled | Missed defects (/28) | FNR_def | Precision @thr | Recall @thr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V0 | 0 | | | | | | | | | | | | | |
| V0 | 1 | | | | | | | | | | | | | |
| V0 | 2 | | | | | | | | | | | | | |
| V1 | 0 | | | | | | | | | | | | | |
| V1 | 1 | | | | | | | | | | | | | |
| V1 | 2 | | | | | | | | | | | | | |
| V2 | 0 | | | | | | | | | | | | | |
| V2 | 1 | | | | | | | | | | | | | |
| V2 | 2 | | | | | | | | | | | | | |
| V3 | 0 | | | | | | | | | | | | | |
| V3 | 1 | | | | | | | | | | | | | |
| V3 | 2 | | | | | | | | | | | | | |
| V4 | 0 | | | | | | | | | | | | | |
| V4 | 1 | | | | | | | | | | | | | |
| V4 | 2 | | | | | | | | | | | | | |

*(If you ran more seeds, as in the 10-seed rebuild protocol, add rows 3–9 for each variant.)*

### A2. Model size and speed (Table 13)

| Variant | Trainable params (M) | Total params (M) | Train time Stage 1 (min) | Train time Stage 2 (min) | Mean latency (ms/img) | p95 latency (ms) | FPS | Batch size for timing | Peak GPU memory (GB) |
|---|---|---|---|---|---|---|---|---|---|
| V0 | | | | | | | | | |
| V4 | | | | | | | | | |

### A3. Confusion matrix, V4 and V0, Seed 0 (Table 12)

Rows are ground truth and columns are predictions. ESC is a missed object (no detection above the threshold).

**V4, Seed 0**

| GT \ Pred | cap | label | not-crumbled | no-cap | crumbled | ESC | Total |
|---|---|---|---|---|---|---|---|
| cap | | | | | | | 16 |
| label | | | | | | | 30 |
| not-crumbled | | | | | | | 18 |
| no-cap | | | | | | | 15 |
| crumbled | | | | | | | 13 |

**V0, Seed 0**

| GT \ Pred | cap | label | not-crumbled | no-cap | crumbled | ESC | Total |
|---|---|---|---|---|---|---|---|
| cap | | | | | | | 16 |
| label | | | | | | | 30 |
| not-crumbled | | | | | | | 18 |
| no-cap | | | | | | | 15 |
| crumbled | | | | | | | 13 |

False positives on background (count): V4 ______  V0 ______

---

## Part B: Other methods (comparison baselines, primary dataset)

### B1. Full-data Faster R-CNN (upper bound, one run)

| nAP50 | bAP50 | mAP50 | mAP50:95 | AP50 no-cap | AP50 crumbled | AP50 cap | AP50 label | AP50 not-crumbled | Missed defects (/28) | FNR_def | Params (M) | Train time (min) | Mean latency (ms) | FPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | |

Confusion matrix for this run (same layout as A3):

| GT \ Pred | cap | label | not-crumbled | no-cap | crumbled | ESC | Total |
|---|---|---|---|---|---|---|---|
| cap | | | | | | | 16 |
| label | | | | | | | 30 |
| not-crumbled | | | | | | | 18 |
| no-cap | | | | | | | 15 |
| crumbled | | | | | | | 13 |

### B2. Few-shot baselines across K (Tables 6, 7, 8)

| Method | K | Seed | nAP50 | bAP50 | mAP50 | mAP50:95 | AP50 no-cap | AP50 crumbled | AP50 cap | AP50 label | AP50 not-crumbled | Missed defects (/28) | FNR_def |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Faster R-CNN (linear head) | 1 | 0 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 1 | 1 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 1 | 2 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 5 | 0 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 5 | 1 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 5 | 2 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 10 | 0 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 10 | 1 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 10 | 2 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 15 | 0 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 15 | 1 | | | | | | | | | | | |
| Faster R-CNN (linear head) | 15 | 2 | | | | | | | | | | | |
| Meta R-CNN | 1 | 0 | | | | | | | | | | | |
| Meta R-CNN | 1 | 1 | | | | | | | | | | | |
| Meta R-CNN | 1 | 2 | | | | | | | | | | | |
| Meta R-CNN | 5 | 0 | | | | | | | | | | | |
| Meta R-CNN | 5 | 1 | | | | | | | | | | | |
| Meta R-CNN | 5 | 2 | | | | | | | | | | | |
| Meta R-CNN | 10 | 0 | | | | | | | | | | | |
| Meta R-CNN | 10 | 1 | | | | | | | | | | | |
| Meta R-CNN | 10 | 2 | | | | | | | | | | | |
| Extreme R-CNN (V4), optional | 1 / 5 / 15 | 0–2 | | | | | | | | | | | |
| TFA V0, optional | 1 / 5 / 15 | 0–2 | | | | | | | | | | | |

*(The paper has no Extreme R-CNN or TFA results at K = 1, 5 or 15. Fill those rows only if you ran them, because they would fill a gap that reviewers will notice.)*

### B3. Speed and size of other methods (Table 13)

| Method | Training data | Params (M) | Mean latency (ms) | p95 latency (ms) | FPS | Train time (min) | GPU | mAP50 | mAP50:95 |
|---|---|---|---|---|---|---|---|---|---|
| YOLOv9s | full training split | | | | | | | | |
| YOLOv10s | full training split | | | | | | | | |
| YOLO11s | full training split | | | | | | | | |
| Full-data Faster R-CNN | full | | | | | | | | |
| Meta R-CNN (K=10) | few-shot | | | | | | | | |
| Faster R-CNN linear (K=10) | few-shot | | | | | | | | |

*Latency method (please state it):* warm-up iterations ____, timed images ____, batch size ____, image size ____, FP16/FP32 ____, does the time include NMS/pre-processing? ____

---

## Part C: External dataset E2 (bottle-defect-detection-0xnye v1, K = 10, Table 10)

Novel classes: **Defective_cap** (5 test boxes) and **Dirt** (13 test boxes). Test split: 53 images.

### C1. Dataset facts (check that these are correct)

| Field | Value |
|---|---|
| Train / val / test images | |
| Base class names | |
| Test boxes per class (all classes) | |
| Label renumbering used (base classes first, yes/no) | |
| Licence of the dataset | |

### C2. Per-seed results, V0 and V4

| Variant | Seed | nAP50 | AP50 Defective_cap | AP50 Dirt | bAP50 | mAP50 | mAP50:95 | Missed Defective_cap (/5) | Missed Dirt (/13) | FNR novel | Conf. threshold used |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V0 | 0 | | | | | | | | | | |
| V0 | 1 | | | | | | | | | | |
| V0 | 2 | | | | | | | | | | |
| V0 | 3 | | | | | | | | | | |
| V0 | 4 | | | | | | | | | | |
| V4 | 0 | | | | | | | | | | |
| V4 | 1 | | | | | | | | | | |
| V4 | 2 | | | | | | | | | | |
| V4 | 3 | | | | | | | | | | |
| V4 | 4 | | | | | | | | | | |

### C3. Per-class AP50 for the base classes (one row per seed if available)

| Variant | Seed | Base class 1: ____ | Base class 2: ____ | Base class 3: ____ | Base class 4: ____ |
|---|---|---|---|---|---|
| V0 | | | | | |
| V4 | | | | | |

### C4. Confidence intervals (only if the merge notebook produced them)

| Metric | V0 CI low | V0 CI high | V4 CI low | V4 CI high | V4 − V0 diff | Diff CI low | Diff CI high |
|---|---|---|---|---|---|---|---|
| nAP50 | | | | | | | |
| bAP50 | | | | | | | |
| mAP50 | | | | | | | |
| mAP50:95 | | | | | | | |
| FNR novel | | | | | | | |

CI method (bootstrap over images / over seeds, number of resamples): ____________

### C5. Other methods on E2 (optional)

| Method | Seed | nAP50 | bAP50 | mAP50 | mAP50:95 | FNR novel |
|---|---|---|---|---|---|---|
| Meta R-CNN | | | | | | |
| Faster R-CNN linear | | | | | | |
| Full-data Faster R-CNN | | | | | | |

---

## Part D: Metric definitions (please confirm or correct)

| Metric | Definition used in the paper | Same in your code? (yes / no, and what differs) |
|---|---|---|
| nAP50 | mean AP at IoU 0.5 over the novel classes (no-cap, crumbled) | |
| bAP50 | mean AP at IoU 0.5 over the base classes (cap, label, not-crumbled) | |
| mAP50 | mean AP at IoU 0.5 over all 5 classes | |
| mAP50:95 | COCO mAP averaged over IoU 0.50–0.95 in steps of 0.05 | |
| FNR_def | missed defect boxes ÷ all defect boxes, at the confidence threshold chosen on validation | |
| Missed | a GT box with no same-class detection at IoU ≥ 0.5 above the threshold | |
| Std | sample std (n − 1) across seeds | |
| Wilson CI | 95 % Wilson interval on pooled missed / total | |

---

## Part E: Notes from the person who ran the code

- Anything that differs from the paper's method text (optimizer, frozen layers, triplet mining type, threshold grid):
- Seeds that failed or were dropped, and why:
- Settings changed after looking at test results (should be none):
- Other remarks:

---

## Part F: Files to attach

- [ ] Raw metric file for every run (JSON or CSV, one per method × seed × K)
- [ ] Kaggle log or notebook output for each run
- [ ] Exact notebook (.ipynb) that produced the numbers
- [ ] Confusion matrix raw counts (CSV)
- [ ] Latency log (if timed)
- [ ] E2 merge notebook output (CIs)
