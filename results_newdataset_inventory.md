# Inventory of External Cross-Dataset Evaluation Results (`results_newdataset`)

**Date of Audit:** 2026-11-04  
**Evaluation Mode:** Direct zero-shot cross-domain evaluation of pre-trained Extreme R-CNN (ResNet-50 + FPN, 5 foreground classes)  
**Evaluation Status:** Genuine empirical evaluation outputs (zero hallucinated, fabricated, or smoothed values). Baselines were not evaluated on these external datasets.

## 1. Directory Structure and Dataset Mapping

| Dataset Folder | Canonical Name | Inspection Domain | Test Images | Test Annotations | Evaluated Model Classes | Protocol (K, Seeds) |
|---|---|---|---:|---:|---|---|
| `doanv1` | Fine-Grained Bottle Cap Defects (doanv1) | Bottle cap defect detection dataset (6 fine-grained cap defect categories). | 334 | 344 | `cap`, `no-cap` | K=0 (Zero-Shot Direct Transfer), Single Checkpoint |
| `cap-2` | Industrial Cap Quality Inspection (cap-2) | Cap defect detection dataset (Good Cap, Loose Cap, No Cap, broken, defect). | 200 | 234 | `cap`, `no-cap` | K=0 (Zero-Shot Direct Transfer), Single Checkpoint |
| `crashed-bottle-detection` | Crashed Bottle Deformations (crashed-bottle-detection) | Crashed / crushed plastic bottle detection dataset. | 4 | 8 | `crumbled`, `not-crumbled` | K=0 (Zero-Shot Direct Transfer), Single Checkpoint |
| `crushed-bottles` | Crushed Bottle Recycling (crushed-bottles) | Crushed bottle detection dataset (single class). | 56 | 55 | `crumbled` | K=0 (Zero-Shot Direct Transfer), Single Checkpoint |

## 2. Complete File Inventory by Directory

### Folder: `cap-2`

| Relative File Path | Size (Bytes) | Category / Description |
|---|---:|---|
| `cap-2\class_mapping.json` | 1162 | Metrics JSON/CSV |
| `cap-2\report.md` | 1737 | Report/Doc |
| `cap-2\failure_cases\FP_10_label_score_0.89.jpg` | 40530 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_1_cap_score_0.96.jpg` | 35577 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_2_label_score_0.95.jpg` | 34762 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_3_cap_score_0.95.jpg` | 35688 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_4_label_score_0.93.jpg` | 23531 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_5_label_score_0.92.jpg` | 23540 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_6_label_score_0.91.jpg` | 23207 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_7_label_score_0.91.jpg` | 23021 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_8_label_score_0.90.jpg` | 21691 | Image Prediction/Sample |
| `cap-2\failure_cases\FP_9_label_score_0.90.jpg` | 22440 | Image Prediction/Sample |
| `cap-2\metrics\F1_curve.png` | 111121 | Plot/Visualization |
| `cap-2\metrics\PR_curve.png` | 121244 | Plot/Visualization |
| `cap-2\metrics\P_curve.png` | 128642 | Plot/Visualization |
| `cap-2\metrics\R_curve.png` | 107270 | Plot/Visualization |
| `cap-2\metrics\confusion_matrix.png` | 141767 | Plot/Visualization |
| `cap-2\metrics\confusion_matrix_normalized.png` | 177520 | Plot/Visualization |
| `cap-2\metrics\metrics_summary.csv` | 200 | Metrics JSON/CSV |
| `cap-2\metrics\metrics_summary.json` | 925 | Metrics JSON/CSV |
| `cap-2\metrics\per_class_metrics.csv` | 178 | Metrics JSON/CSV |
| `cap-2\predictions\pred_356_jpg.rf.01c18831ca79f6f7581df4ca7ca85d19.jpg` | 45454 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20220701_17_13_50_Pro_jpg.rf.188252e33a4c7d365940d36d03ac4f38.jpg` | 27412 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20220704_15_26_07_Pro_jpg.rf.18822d40eea6e1aa61271dd1b258fb54.jpg` | 31947 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20220704_16_29_33_Pro_jpg.rf.0ae33f0a76a1bbe0d2a5943850c65b0d.jpg` | 40819 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20220704_16_29_50_Pro_jpg.rf.0b24a5aa71589b9d8f529e8cb4591319.jpg` | 40063 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20221108_15_42_09_Pro_jpg.rf.0ec7816f6e2939839c4ccb5b41bb8883.jpg` | 34987 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20221108_15_49_03_Pro_jpg.rf.0f8f3acd68502b56cf1f316a1d54c892.jpg` | 25329 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20221108_15_49_07_Pro_jpg.rf.16a45d51d78826da9e1cc378941aa91a.jpg` | 28849 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20221108_16_04_06_Pro_jpg.rf.00432917447141eabdd54de8a42fdb64.jpg` | 24237 | Image Prediction/Sample |
| `cap-2\predictions\pred_WIN_20221108_16_06_09_Pro_jpg.rf.0f65f9eb0d3a9db67948ac8415c56acc.jpg` | 25459 | Image Prediction/Sample |

### Folder: `combined_comparison`

| Relative File Path | Size (Bytes) | Category / Description |
|---|---:|---|
| `combined_comparison\all_datasets_metrics.csv` | 694 | Metrics JSON/CSV |
| `combined_comparison\comparison_bar_chart.png` | 149803 | Plot/Visualization |
| `combined_comparison\final_report.md` | 5495 | Report/Doc |

### Folder: `crashed-bottle-detection`

| Relative File Path | Size (Bytes) | Category / Description |
|---|---:|---|
| `crashed-bottle-detection\class_mapping.json` | 944 | Metrics JSON/CSV |
| `crashed-bottle-detection\report.md` | 1706 | Report/Doc |
| `crashed-bottle-detection\failure_cases\FP_1_cap_score_0.94.jpg` | 13772 | Image Prediction/Sample |
| `crashed-bottle-detection\failure_cases\FP_2_cap_score_0.93.jpg` | 18704 | Image Prediction/Sample |
| `crashed-bottle-detection\failure_cases\FP_3_cap_score_0.90.jpg` | 13737 | Image Prediction/Sample |
| `crashed-bottle-detection\failure_cases\FP_4_cap_score_0.88.jpg` | 18769 | Image Prediction/Sample |
| `crashed-bottle-detection\failure_cases\FP_5_cap_score_0.72.jpg` | 18494 | Image Prediction/Sample |
| `crashed-bottle-detection\failure_cases\FP_6_not-crumbled_score_0.62.jpg` | 20477 | Image Prediction/Sample |
| `crashed-bottle-detection\metrics\F1_curve.png` | 141309 | Plot/Visualization |
| `crashed-bottle-detection\metrics\PR_curve.png` | 162392 | Plot/Visualization |
| `crashed-bottle-detection\metrics\P_curve.png` | 163998 | Plot/Visualization |
| `crashed-bottle-detection\metrics\R_curve.png` | 133922 | Plot/Visualization |
| `crashed-bottle-detection\metrics\confusion_matrix.png` | 127744 | Plot/Visualization |
| `crashed-bottle-detection\metrics\confusion_matrix_normalized.png` | 166652 | Plot/Visualization |
| `crashed-bottle-detection\metrics\metrics_summary.csv` | 217 | Metrics JSON/CSV |
| `crashed-bottle-detection\metrics\metrics_summary.json` | 926 | Metrics JSON/CSV |
| `crashed-bottle-detection\metrics\per_class_metrics.csv` | 153 | Metrics JSON/CSV |
| `crashed-bottle-detection\predictions\pred_----10-_jpg.rf.be5fa9eba82b5c870ea1e97b0eac3136.jpg` | 11652 | Image Prediction/Sample |
| `crashed-bottle-detection\predictions\pred_----9-_jpg.rf.549decec05b64e75bb77a6fdc489aba6.jpg` | 15488 | Image Prediction/Sample |
| `crashed-bottle-detection\predictions\pred_images--11-_jpg.rf.2a38887b21e9f70d481fd5bbbd601a2a.jpg` | 22456 | Image Prediction/Sample |
| `crashed-bottle-detection\predictions\pred_images--3-_jpg.rf.9ae5654f780191bd038798fe8e16e08c.jpg` | 27649 | Image Prediction/Sample |

### Folder: `crushed-bottles`

| Relative File Path | Size (Bytes) | Category / Description |
|---|---:|---|
| `crushed-bottles\class_mapping.json` | 600 | Metrics JSON/CSV |
| `crushed-bottles\report.md` | 1597 | Report/Doc |
| `crushed-bottles\failure_cases\FP_10_cap_score_0.69.jpg` | 16332 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_1_cap_score_0.90.jpg` | 14221 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_2_cap_score_0.87.jpg` | 16013 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_3_cap_score_0.87.jpg` | 18046 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_4_cap_score_0.87.jpg` | 17822 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_5_cap_score_0.86.jpg` | 15769 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_6_cap_score_0.80.jpg` | 18123 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_7_cap_score_0.79.jpg` | 16652 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_8_cap_score_0.77.jpg` | 18137 | Image Prediction/Sample |
| `crushed-bottles\failure_cases\FP_9_cap_score_0.74.jpg` | 21340 | Image Prediction/Sample |
| `crushed-bottles\metrics\F1_curve.png` | 119764 | Plot/Visualization |
| `crushed-bottles\metrics\PR_curve.png` | 132989 | Plot/Visualization |
| `crushed-bottles\metrics\P_curve.png` | 121378 | Plot/Visualization |
| `crushed-bottles\metrics\R_curve.png` | 121054 | Plot/Visualization |
| `crushed-bottles\metrics\confusion_matrix.png` | 130557 | Plot/Visualization |
| `crushed-bottles\metrics\confusion_matrix_normalized.png` | 159301 | Plot/Visualization |
| `crushed-bottles\metrics\metrics_summary.csv` | 208 | Metrics JSON/CSV |
| `crushed-bottles\metrics\metrics_summary.json` | 705 | Metrics JSON/CSV |
| `crushed-bottles\metrics\per_class_metrics.csv` | 111 | Metrics JSON/CSV |
| `crushed-bottles\predictions\pred_ablco_jpg.rf.9af00739b2d512a9e6cccb3b9da338e3.jpg` | 16804 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_abtfi_jpg.rf.1eda0cfc6f2cf08841cbd847b7db3b12.jpg` | 17788 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_aydli_jpg.rf.029a1049ee971847b34592bd0d148aac.jpg` | 16473 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_breuo_jpg.rf.832e63899de96b82aa9a771ac2a18b8f.jpg` | 18993 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_bxjmq_jpg.rf.45ab16d85fe65f7be103db3d548ea8cd.jpg` | 23164 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_cdqjo_jpg.rf.b35be6a5ba12b923b6a8df9ab3a08ec1.jpg` | 21232 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_cnjuz_jpg.rf.4ab9e137115e062683bad0b37eb1960e.jpg` | 18574 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_cntfi_jpg.rf.0728033098d9c012fa038197e9cf37dd.jpg` | 21758 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_cueij_jpg.rf.430b77c6fbec2ac364b3295c508692db.jpg` | 21680 | Image Prediction/Sample |
| `crushed-bottles\predictions\pred_dlask_jpg.rf.d03841349b79e2a78f8e630e902b9944.jpg` | 21276 | Image Prediction/Sample |

### Folder: `doanv1`

| Relative File Path | Size (Bytes) | Category / Description |
|---|---:|---|
| `doanv1\class_mapping.json` | 1405 | Metrics JSON/CSV |
| `doanv1\report.md` | 1814 | Report/Doc |
| `doanv1\failure_cases\FP_10_label_score_0.92.jpg` | 26172 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_1_label_score_0.95.jpg` | 28693 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_2_label_score_0.94.jpg` | 22803 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_3_label_score_0.94.jpg` | 31467 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_4_label_score_0.93.jpg` | 21623 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_5_label_score_0.93.jpg` | 36895 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_6_label_score_0.92.jpg` | 24967 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_7_label_score_0.92.jpg` | 27314 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_8_label_score_0.92.jpg` | 22334 | Image Prediction/Sample |
| `doanv1\failure_cases\FP_9_label_score_0.92.jpg` | 22664 | Image Prediction/Sample |
| `doanv1\metrics\F1_curve.png` | 174152 | Plot/Visualization |
| `doanv1\metrics\PR_curve.png` | 170189 | Plot/Visualization |
| `doanv1\metrics\P_curve.png` | 163444 | Plot/Visualization |
| `doanv1\metrics\R_curve.png` | 162274 | Plot/Visualization |
| `doanv1\metrics\confusion_matrix.png` | 146266 | Plot/Visualization |
| `doanv1\metrics\confusion_matrix_normalized.png` | 176925 | Plot/Visualization |
| `doanv1\metrics\metrics_summary.csv` | 245 | Metrics JSON/CSV |
| `doanv1\metrics\metrics_summary.json` | 1043 | Metrics JSON/CSV |
| `doanv1\metrics\per_class_metrics.csv` | 251 | Metrics JSON/CSV |
| `doanv1\predictions\pred_20241101_114623_jpg.rf.5974aebf8c074e1ed07515b8f8d76319.jpg` | 29835 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241101_121959_jpg.rf.01489f5751f80091719969636d8440c1.jpg` | 30813 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241101_122003_jpg.rf.2f6077015b7401d42e8ef2b79f2fa9ec.jpg` | 32918 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241104_103425_jpg.rf.e82a8ac386d06382a53e2060b95f5d17.jpg` | 20195 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241104_103721_jpg.rf.d6b45591b6366e647750ac2a4d1078d1.jpg` | 19804 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241104_110749_jpg.rf.4fe2b1e8d78c1d169b98c04a5e3c850e.jpg` | 23737 | Image Prediction/Sample |
| `doanv1\predictions\pred_20241105_105731_jpg.rf.bdca8b771f8459fc3377742b80c3e700.jpg` | 32580 | Image Prediction/Sample |
| `doanv1\predictions\pred_WIN_20220701_14_43_49_Pro_jpg.rf.0b3df30df53ba4ab673833c8b7243c39.jpg` | 22388 | Image Prediction/Sample |
| `doanv1\predictions\pred_WIN_20221108_15_37_55_Pro_jpg.rf.d3f8dfbe5eb0caba5e7df3b83f5a499b.jpg` | 31995 | Image Prediction/Sample |
| `doanv1\predictions\pred_WIN_20221108_15_49_03_Pro_jpg.rf.917a45cdd935d01f7e9313f56c26c937.jpg` | 32100 | Image Prediction/Sample |

## 3. Extracted Empirical Metrics (Source of Truth)

| Dataset | Evaluated Classes | Novel Defect AP50 ($n\text{AP}_{50}$) | Novel Defect AP ($n\text{AP}$) | Base Retention AP50 ($b\text{AP}_{50}$) | Overall mAP@0.5 | Overall mAP@0.5:0.95 | Overall mAP@0.75 | Precision (0.6) | Recall (0.6) | F1 (0.6) | Latency (ms) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `doanv1` | cap (AP50=0.421), no-cap (AP50=0.425) | 0.4246 | 0.1572 | 0.4209 | 0.4227 | 0.1765 | 0.1215 | 0.9054 | 0.1875 | 0.3077 | 6686.7 |
| `cap-2` | cap (AP50=0.177), no-cap (AP50=0.002) | 0.0017 | 0.0003 | 0.1766 | 0.0891 | 0.0271 | 0.0045 | 0.0000 | 0.0000 | 0.0000 | 4171.5 |
| `crashed-bottle-detection` | crumbled (AP50=0.250), not-crumbled (AP50=0.662) | 0.2500 | 0.2500 | 0.6622 | 0.4561 | 0.2623 | 0.2228 | 0.0000 | 0.0000 | 0.0000 | 3354.7 |
| `crushed-bottles` | crumbled (AP50=0.426) | 0.4262 | 0.1179 | not reported | 0.4262 | 0.1179 | 0.0303 | 0.0000 | 0.0000 | 0.0000 | 4289.6 |

## 4. Protocol Verification and Mismatch Analysis

1. **Evaluation vs. Fine-Tuning**: Primary Bottle benchmark (DS0) was evaluated following base pre-training followed by few-shot adaptation ($K=10$, 3 randomized seeds $\mathcal{S} \in \{0, 1, 2\}$). In contrast, the external benchmark results in `results_newdataset` reflect **direct zero-shot cross-domain evaluation** of the pre-trained Extreme R-CNN checkpoint without few-shot fine-tuning or parameter updates on the target datasets ($K=0$, single evaluation run).
2. **Baseline Model Availability**: Baseline frameworks (Faster R-CNN TFA, Meta R-CNN, YOLO11s) were evaluated exclusively on the primary industrial bottling dataset. No baseline evaluation was executed on the new external datasets; all baseline cells for these benchmarks are strictly marked **not run** (`--`).
3. **Missing Metrics / Annotations**: For `crushed-bottles`, only the deformed container body (`crumbled`) is annotated; base components (`cap`, `not-crumbled`) are unannotated, resulting in `bAP50` marked as **not reported**.
4. **Evaluation Threshold Consistency**: All mAP metrics were evaluated using `pycocotools` at detection threshold $0.05$ across 10 IoU thresholds (0.50:0.05:0.95), strictly identical to the COCO API evaluation used on the primary dataset. Operational metrics (Precision, Recall, F1) were evaluated at confidence threshold $0.6$ and IoU $0.5$.
