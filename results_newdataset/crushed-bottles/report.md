# Evaluation Report: crushed-bottles

## 1. Overview
- **Dataset**: `crushed-bottles`
- **Evaluated Split**: `test` (56 images, 55 raw annotations)
- **Model**: Extreme R-CNN (ResNet-50 + FPN, 5 foreground classes)
- **Confidence Threshold**: `0.6`
- **NMS IoU Threshold**: `0.5`
- **Inference Latency**: `4289.64 ms/image` (`0.23 FPS`)

## 2. Class Mapping & Coverage
- **Evaluated Model Classes**: `crumbled`
- **Model Classes Unannotated in Ground Truth**: `cap`, `label`, `not-crumbled`, `no-cap`
- **Class Mapping Rationale**:
'crushed-bottles' maps directly to 'crumbled'. Classes 'cap', 'label', 'not-crumbled', and 'no-cap' are not annotated in this dataset.

## 3. Summary Performance Metrics

| Metric | Score |
|---|---|
| **mAP@0.5** | **0.4262** |
| **mAP@0.5:0.95** | **0.1179** |
| **mAP@0.75** | **0.0303** |
| **Macro Precision** | **0.0000** |
| **Macro Recall** | **0.0000** |
| **Macro F1-Score** | **0.0000** |

## 4. Per-Class Performance
| Class | AP@0.5 | AP@0.5:0.95 | Precision | Recall | F1 | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| `crumbled` | 0.4262 | 0.1179 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 55 |


## 5. Artifacts and Plots
- Confusion Matrix: `metrics/confusion_matrix.png`
- Normalized Confusion Matrix: `metrics/confusion_matrix_normalized.png`
- PR Curve: `metrics/PR_curve.png`
- F1-Confidence Curve: `metrics/F1_curve.png`
- Precision-Confidence Curve: `metrics/P_curve.png`
- Recall-Confidence Curve: `metrics/R_curve.png`
- Prediction Samples: `predictions/`
- Top Failure Cases: `failure_cases/`
