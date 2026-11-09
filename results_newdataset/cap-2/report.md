# Evaluation Report: cap-2

## 1. Overview
- **Dataset**: `cap-2`
- **Evaluated Split**: `test` (200 images, 234 raw annotations)
- **Model**: Extreme R-CNN (ResNet-50 + FPN, 5 foreground classes)
- **Confidence Threshold**: `0.6`
- **NMS IoU Threshold**: `0.5`
- **Inference Latency**: `4171.53 ms/image` (`0.24 FPS`)

## 2. Class Mapping & Coverage
- **Evaluated Model Classes**: `cap`, `no-cap`
- **Model Classes Unannotated in Ground Truth**: `label`, `not-crumbled`, `crumbled`
- **Class Mapping Rationale**:
'Good Cap', 'Loose Cap', 'broken', and 'defect' all denote the cap region on the bottle and map to 'cap'. 'No Cap' directly maps to 'no-cap'. Classes 'label', 'not-crumbled', and 'crumbled' are not annotated in this dataset.

## 3. Summary Performance Metrics

| Metric | Score |
|---|---|
| **mAP@0.5** | **0.0891** |
| **mAP@0.5:0.95** | **0.0271** |
| **mAP@0.75** | **0.0045** |
| **Macro Precision** | **0.0000** |
| **Macro Recall** | **0.0000** |
| **Macro F1-Score** | **0.0000** |

## 4. Per-Class Performance
| Class | AP@0.5 | AP@0.5:0.95 | Precision | Recall | F1 | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| `cap` | 0.1766 | 0.0538 | 0.0000 | 0.0000 | 0.0000 | 0 | 2 | 157 |
| `no-cap` | 0.0017 | 0.0003 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 14 |


## 5. Artifacts and Plots
- Confusion Matrix: `metrics/confusion_matrix.png`
- Normalized Confusion Matrix: `metrics/confusion_matrix_normalized.png`
- PR Curve: `metrics/PR_curve.png`
- F1-Confidence Curve: `metrics/F1_curve.png`
- Precision-Confidence Curve: `metrics/P_curve.png`
- Recall-Confidence Curve: `metrics/R_curve.png`
- Prediction Samples: `predictions/`
- Top Failure Cases: `failure_cases/`
