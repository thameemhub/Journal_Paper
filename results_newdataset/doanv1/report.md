# Evaluation Report: doanv1

## 1. Overview
- **Dataset**: `doanv1`
- **Evaluated Split**: `test` (334 images, 344 raw annotations)
- **Model**: Extreme R-CNN (ResNet-50 + FPN, 5 foreground classes)
- **Confidence Threshold**: `0.6`
- **NMS IoU Threshold**: `0.5`
- **Inference Latency**: `6686.74 ms/image` (`0.15 FPS`)

## 2. Class Mapping & Coverage
- **Evaluated Model Classes**: `cap`, `no-cap`
- **Model Classes Unannotated in Ground Truth**: `label`, `not-crumbled`, `crumbled`
- **Class Mapping Rationale**:
Fine-grained cap defects ('cap_cracked', 'cap_cross_thread', 'cap_damaged_ring', 'cap_incomplete_close') map to model class 'cap' as all represent bottles with a cap present. 'cap_missing' directly maps to 'no-cap'. Classes 'label', 'not-crumbled', and 'crumbled' are not annotated in this dataset.

## 3. Summary Performance Metrics

| Metric | Score |
|---|---|
| **mAP@0.5** | **0.4227** |
| **mAP@0.5:0.95** | **0.1765** |
| **mAP@0.75** | **0.1215** |
| **Macro Precision** | **0.9054** |
| **Macro Recall** | **0.1875** |
| **Macro F1-Score** | **0.3077** |

## 4. Per-Class Performance
| Class | AP@0.5 | AP@0.5:0.95 | Precision | Recall | F1 | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| `cap` | 0.4209 | 0.1957 | 0.8108 | 0.2158 | 0.3409 | 30 | 7 | 109 |
| `no-cap` | 0.4246 | 0.1572 | 1.0000 | 0.1591 | 0.2745 | 7 | 0 | 37 |


## 5. Artifacts and Plots
- Confusion Matrix: `metrics/confusion_matrix.png`
- Normalized Confusion Matrix: `metrics/confusion_matrix_normalized.png`
- PR Curve: `metrics/PR_curve.png`
- F1-Confidence Curve: `metrics/F1_curve.png`
- Precision-Confidence Curve: `metrics/P_curve.png`
- Recall-Confidence Curve: `metrics/R_curve.png`
- Prediction Samples: `predictions/`
- Top Failure Cases: `failure_cases/`
