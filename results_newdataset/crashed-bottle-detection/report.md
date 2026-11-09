# Evaluation Report: crashed-bottle-detection

## 1. Overview
- **Dataset**: `crashed-bottle-detection`
- **Evaluated Split**: `test` (4 images, 8 raw annotations)
- **Model**: Extreme R-CNN (ResNet-50 + FPN, 5 foreground classes)
- **Confidence Threshold**: `0.6`
- **NMS IoU Threshold**: `0.5`
- **Inference Latency**: `3354.74 ms/image` (`0.30 FPS`)

## 2. Class Mapping & Coverage
- **Evaluated Model Classes**: `crumbled`, `not-crumbled`
- **Model Classes Unannotated in Ground Truth**: `cap`, `label`, `no-cap`
- **Class Mapping Rationale**:
'Crushed' maps to 'crumbled'. 'Plastic bottle' (intact) maps to 'not-crumbled'. Classes 'cap', 'label', and 'no-cap' are not annotated in this dataset.

## 3. Summary Performance Metrics

| Metric | Score |
|---|---|
| **mAP@0.5** | **0.4561** |
| **mAP@0.5:0.95** | **0.2623** |
| **mAP@0.75** | **0.2228** |
| **Macro Precision** | **0.0000** |
| **Macro Recall** | **0.0000** |
| **Macro F1-Score** | **0.0000** |

## 4. Per-Class Performance
| Class | AP@0.5 | AP@0.5:0.95 | Precision | Recall | F1 | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| `crumbled` | 0.2500 | 0.2500 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 6 |
| `not-crumbled` | 0.6622 | 0.2746 | 0.0000 | 0.0000 | 0.0000 | 0 | 1 | 1 |


## 5. Artifacts and Plots
- Confusion Matrix: `metrics/confusion_matrix.png`
- Normalized Confusion Matrix: `metrics/confusion_matrix_normalized.png`
- PR Curve: `metrics/PR_curve.png`
- F1-Confidence Curve: `metrics/F1_curve.png`
- Precision-Confidence Curve: `metrics/P_curve.png`
- Recall-Confidence Curve: `metrics/R_curve.png`
- Prediction Samples: `predictions/`
- Top Failure Cases: `failure_cases/`
