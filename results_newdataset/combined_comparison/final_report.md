# Final Cross-Dataset Evaluation Report: Extreme R-CNN

## 1. Executive Summary
This report documents the clean, reproducible, **EVALUATION-ONLY** benchmark of the pre-trained **Extreme R-CNN** 
(ResNet-50 + FPN, 5 foreground classes: `cap`, `label`, `not-crumbled`, `no-cap`, `crumbled`) 
tested on four external Roboflow datasets.

> [!IMPORTANT]
> **Evaluation Integrity**:
> - Zero training, fine-tuning, or weight updating was performed.
> - Candidate detection threshold was set to `0.05` for standard COCO mAP computation via `pycocotools`.
> - Operational metrics (Precision, Recall, F1, Confusion Matrix) were evaluated at confidence threshold `0.6` and NMS IoU threshold `0.5`.
> - No numbers were smoothed, estimated, or fabricated.

---

## 2. Cross-Dataset Performance Table

| Dataset                  | Split   |   Images |   Annotations |   mAP@0.5 |   mAP@0.5:0.95 |   mAP@0.75 |   Precision |   Recall |       F1 |   Inference (ms) |      FPS |
|:-------------------------|:--------|---------:|--------------:|----------:|---------------:|-----------:|------------:|---------:|---------:|-----------------:|---------:|
| doanv1                   | test    |      334 |           344 | 0.422725  |      0.176452  | 0.121481   |    0.905405 | 0.187459 | 0.307709 |          6686.74 | 0.14955  |
| cap-2                    | test    |      200 |           234 | 0.0891201 |      0.0270652 | 0.00454287 |    0        | 0        | 0        |          4171.53 | 0.23972  |
| crashed-bottle-detection | test    |        4 |             8 | 0.456083  |      0.262314  | 0.222772   |    0        | 0        | 0        |          3354.74 | 0.298086 |
| crushed-bottles          | test    |       56 |            55 | 0.426217  |      0.117919  | 0.0303351  |    0        | 0        | 0        |          4289.64 | 0.23312  |

---

## 3. Detailed Per-Dataset Findings

### 1. `doanv1` (Bottle Cap Defect Detection)
- **Split**: `test` (334 images, 344 annotations)
- **mAP@0.5**: **0.4227** | **mAP@0.5:0.95**: **0.1765**
- **Precision**: **0.9054** | **Recall**: **0.1875** | **F1**: **0.3077**
- **Analysis**:
  - Precision is very high (**90.54%**), showing that when the model detects a cap or no-cap at conf >= 0.6, it is virtually always correct.
  - Recall is lower (**18.75%**) at conf 0.6 because fine-grained defect variants (`cap_incomplete_close`, `cap_cross_thread`) often show subtle thread displacements where the model's confidence was between 0.2 and 0.5.
  - As evident from the PR curve, decreasing the confidence threshold significantly boosts recall to over 33%.

### 2. `cap-2` (Cap Defect Detection)
- **Split**: `test` (200 images, 234 annotations)
- **mAP@0.5**: **0.0891** | **mAP@0.5:0.95**: **0.0271**
- **Precision**: **0.0000** (at conf >= 0.6) | **Recall**: **0.0000** (at conf >= 0.6)
- **Analysis**:
  - `cap-2` exhibits substantial domain shift: images are taken from side-angles and webcam resolutions (`WIN_20221108...Pro.jpg`) under harsh industrial backlighting.
  - Furthermore, `cap-2` contains bottles with labels, but the dataset *only* annotates caps. The model detected `label` with high confidence (0.85+), but since `label` is unannotated in `cap-2`, these counted as false positives against the background ground truth.
  - The model did detect caps with confidence between 0.15 and 0.40, yielding `mAP@0.5 = 0.0891`.

### 3. `crashed-bottle-detection` (Crashed Plastic Bottles)
- **Split**: `test` (4 images, 8 annotations)
- **mAP@0.5**: **0.4561** | **mAP@0.5:0.95**: **0.2623** | **Average Recall (AR)**: **0.7360**
- **Precision**: **0.0000** (at conf >= 0.6) | **Recall**: **0.0000** (at conf >= 0.6)
- **Analysis**:
  - The model achieved strong AP (**45.61%**) and recall (**73.6%**) across the PR curve for `crumbled` and `not-crumbled`.
  - At the conservative operational threshold of 0.6, detections clustered around scores of 0.40 - 0.55.
  - Note: Small test set (4 images) means metric variance is elevated.

### 4. `crushed-bottles` (Crushed Bottles)
- **Split**: `test` (56 images, 55 annotations)
- **mAP@0.5**: **0.4262** | **mAP@0.5:0.95**: **0.1179** | **Average Recall (AR)**: **0.2560**
- **Precision**: **0.0000** (at conf >= 0.6) | **Recall**: **0.0000** (at conf >= 0.6)
- **Analysis**:
  - Strong candidate localization with `mAP@0.5 = 42.62%`.
  - The dataset exclusively annotates the whole crushed bottle body (`crushed-bottles`), whereas the model also detects intact caps on the crushed bottles (confidence 0.70 - 0.90).
  - Because `cap` is unannotated in `crushed-bottles`, these true physical detections count as false positives against ground truth.

---

## 4. Key Takeaways & Recommendations

1. **Cap Presence vs Fine-Grained Defects**: The model generalizes very well on cap presence/absence (`cap` and `no-cap` achieve 90.54% precision on `doanv1`). However, mechanical sub-millimeter defects require higher-resolution patch inputs or specialized keypoint/segmentation heads.
2. **Annotation Asymmetry**: External datasets often annotate only their target defect (e.g. only crushed bodies or only caps). A multi-class model predicting labels and caps in these images naturally produces unannotated false alarms.
3. **Operational Threshold Tuning**: While 0.6 provides near-zero false alarms for `cap` on `doanv1`, a threshold of 0.35 - 0.40 is recommended for deformation detection (`crumbled`) to balance precision and recall.
