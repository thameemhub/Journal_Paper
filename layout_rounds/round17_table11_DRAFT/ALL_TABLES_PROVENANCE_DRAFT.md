# All-tables provenance (report only, DRAFT 2026-11-16)

Built by `layout_tools/all_tables_provenance.py`. Table cells are read from `manuscript_r17_DRAFT/sections_rewritten`; raw values from the result zips in `Output_Result/` (extracted to `working/t11raw/`) and `results_newdataset/`. Mean and sample std (n-1) over all seeds present; no seed dropped. "match" = equal after rounding to the table's decimals. Full cell list: `ALL_TABLES_PROVENANCE_DRAFT.csv`.
Tables 1 (layer configuration) and 4 (literature survey) contain no experimental results and are not checked. Table 5 is checked for its image counts only.

## Count per table

| Table | cells checked | match | differ (NO) | NOT AVAILABLE |
|---|---|---|---|---|
| T2 | 23 | 23 | 0 | 0 |
| T3 | 25 | 25 | 0 | 0 |
| T6 | 40 | 6 | 32 | 2 |
| T7 | 32 | 14 | 18 | 0 |
| T8 | 30 | 0 | 25 | 5 |
| T9 | 35 | 3 | 32 | 0 |
| T10 | 18 | 0 | 17 | 1 |
| T11 | 25 | 8 | 17 | 0 |
| T12 | 90 | 88 | 2 | 0 |
| T13 | 30 | 20 | 0 | 10 |
| T5 | 4 | 4 | 0 | 0 |

## T2

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| cap | train | 473 | 473 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| cap | valid | 6 | 6 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| cap | test | 16 | 16 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| cap | total | 495 | 495 | match | proposed zip: outputs/dataset_class_counts.csv (sum) |  |
| label | train | 684 | 684 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| label | valid | 8 | 8 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| label | test | 30 | 30 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| label | total | 722 | 722 | match | proposed zip: outputs/dataset_class_counts.csv (sum) |  |
| not-crumbled | train | 540 | 540 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| not-crumbled | valid | 5 | 5 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| not-crumbled | test | 18 | 18 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| not-crumbled | total | 563 | 563 | match | proposed zip: outputs/dataset_class_counts.csv (sum) |  |
| no-cap | train | 378 | 378 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| no-cap | valid | 5 | 5 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| no-cap | test | 15 | 15 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| no-cap | total | 398 | 398 | match | proposed zip: outputs/dataset_class_counts.csv (sum) |  |
| crumbled | train | 303 | 303 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| crumbled | valid | 6 | 6 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| crumbled | test | 13 | 13 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| crumbled | total | 322 | 322 | match | proposed zip: outputs/dataset_class_counts.csv (sum) |  |
| images | train | 681 | 681 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| images | valid | 10 | 10 | match | proposed zip: outputs/dataset_class_counts.csv |  |
| images | test | 25 | 25 | match | proposed zip: outputs/dataset_class_counts.csv |  |

## T3

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| cap | boxes | 473 | 473 | match | proposed zip: outputs/box_size_stats.csv |  |
| cap | median w | 81.0 | 81.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| cap | median h | 48.0 | 48.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| cap | rel. area % | 9.7 | 9.7 | match | proposed zip: outputs/box_size_stats.csv |  |
| cap | small % | 24.7 | 24.7 | match | proposed zip: outputs/box_size_stats.csv |  |
| label | boxes | 684 | 684 | match | proposed zip: outputs/box_size_stats.csv |  |
| label | median w | 201.0 | 201.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| label | median h | 126.2 | 126.2 | match | proposed zip: outputs/box_size_stats.csv |  |
| label | rel. area % | 25.3 | 25.3 | match | proposed zip: outputs/box_size_stats.csv |  |
| label | small % | 0.0 | 0.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| not-crumbled | boxes | 540 | 540 | match | proposed zip: outputs/box_size_stats.csv |  |
| not-crumbled | median w | 170.5 | 170.5 | match | proposed zip: outputs/box_size_stats.csv |  |
| not-crumbled | median h | 443.5 | 443.5 | match | proposed zip: outputs/box_size_stats.csv |  |
| not-crumbled | rel. area % | 45.1 | 45.1 | match | proposed zip: outputs/box_size_stats.csv |  |
| not-crumbled | small % | 0.0 | 0.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| no-cap | boxes | 378 | 378 | match | proposed zip: outputs/box_size_stats.csv |  |
| no-cap | median w | 117.0 | 117.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| no-cap | median h | 50.0 | 50.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| no-cap | rel. area % | 12.1 | 12.1 | match | proposed zip: outputs/box_size_stats.csv |  |
| no-cap | small % | 22.8 | 22.8 | match | proposed zip: outputs/box_size_stats.csv |  |
| crumbled | boxes | 303 | 303 | match | proposed zip: outputs/box_size_stats.csv |  |
| crumbled | median w | 304.0 | 304.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| crumbled | median h | 510.0 | 510.0 | match | proposed zip: outputs/box_size_stats.csv |  |
| crumbled | rel. area % | 61.1 | 61.1 | match | proposed zip: outputs/box_size_stats.csv |  |
| crumbled | small % | 0.0 | 0.0 | match | proposed zip: outputs/box_size_stats.csv |  |

## T6

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| Full-Data FRCNN | nAP50 | 0.952 | 0.997 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | bAP50 | 0.968 | 0.996 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | mAP50 | 0.962 | 0.997 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | mAP | 0.724 | 0.775 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | FNR_defects | 0.036 | 0.036 | match | proposed zip: outputs/full_data_final_metrics.csv |  |
| YOLOv9s | nAP50 | 0.748 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean no-cap, crumbled) |  |
| YOLOv9s | bAP50 | 0.812 | 0.993 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean cap, label, not-crumbled) |  |
| YOLOv9s | mAP50 | 0.786 | 0.994 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv9s | mAP | 0.518 | 0.842 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv9s | FNR_def | 0.179 | 0.000 | **NO** | yolo_models_comparison.zip: line_quality.csv | image-level FNR, all thresholds 0.1-0.7: 0.00 (max shown) |
| YOLOv10s | nAP50 | 0.772 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean no-cap, crumbled) |  |
| YOLOv10s | bAP50 | 0.824 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean cap, label, not-crumbled) |  |
| YOLOv10s | mAP50 | 0.803 | 0.995 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv10s | mAP | 0.534 | 0.838 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv10s | FNR_def | 0.143 | 0.000 | **NO** | yolo_models_comparison.zip: line_quality.csv | image-level FNR, all thresholds 0.1-0.7: 0.00 (max shown) |
| YOLO11s | nAP50 | 0.761 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean no-cap, crumbled) |  |
| YOLO11s | bAP50 | 0.819 | 0.989 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv (mean cap, label, not-crumbled) |  |
| YOLO11s | mAP50 | 0.796 | 0.991 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLO11s | mAP | 0.526 | 0.822 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLO11s | FNR_def | 0.143 | 0.040 | **NO** | yolo_models_comparison.zip: line_quality.csv | image-level FNR, all thresholds 0.1-0.7: 0.00, 0.04 (max shown) |
| Faster R-CNN K=10 | novel_map50 | 0.672 ± 0.019 | 0.695 ± 0.017 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | base_map50 | 0.586 ± 0.039 | 0.586 ± 0.039 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | all_map50 | 0.620 ± 0.021 | 0.629 ± 0.020 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | all_map | 0.404 ± 0.026 | 0.404 ± 0.026 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | FNR_def | 0.179 ± 0.000 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv | no FNR in the raw output |
| TFA V0 | nAP50 | 0.842 ± 0.021 | 0.887 ± 0.021 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| TFA V0 | bAP50 | 0.952 ± 0.008 | 0.986 ± 0.001 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| TFA V0 | mAP50 | 0.908 ± 0.012 | 0.946 ± 0.009 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| TFA V0 | mAP | 0.638 ± 0.015 | 0.663 ± 0.029 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| TFA V0 | FNR_defects | 0.179 ± 0.000 | 0.179 ± 0.000 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Meta R-CNN K=10 | nAP50 | 0.794 ± 0.025 | 0.832 ± 0.025 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | bAP50 | 0.883 ± 0.003 | 0.883 ± 0.003 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | mAP | 0.519 ± 0.031 | 0.519 ± 0.031 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | FNR_def | 0.143 ± 0.036 | NOT AVAILABLE | NOT AVAILABLE | meta-RCNN.zip: fewshot_results.csv | no FNR in the raw output |
| Extreme R-CNN V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | mAP | 0.678 ± 0.012 | 0.654 ± 0.033 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | FNR_defects | 0.071 ± 0.036 | 0.119 ± 0.109 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |

## T7

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| Faster R-CNN K=1 | novel_map50 | 0.397 ± 0.060 | 0.397 ± 0.060 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=1 | base_map50 | 0.785 ± 0.083 | 0.785 ± 0.083 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=1 | all_map50 | 0.630 ± 0.046 | 0.630 ± 0.045 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=1 | all_map | 0.369 ± 0.025 | 0.369 ± 0.025 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Meta R-CNN K=1 | nAP50 | 0.454 ± 0.235 | 0.454 ± 0.235 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=1 | bAP50 | 0.876 ± 0.012 | 0.876 ± 0.012 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=1 | mAP50 | 0.707 ± 0.091 | 0.707 ± 0.091 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=1 | mAP | 0.409 ± 0.047 | 0.409 ± 0.047 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Faster R-CNN K=5 | novel_map50 | 0.647 ± 0.030 | 0.677 ± 0.030 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=5 | base_map50 | 0.619 ± 0.148 | 0.619 ± 0.148 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=5 | all_map50 | 0.630 ± 0.099 | 0.643 ± 0.099 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=5 | all_map | 0.385 ± 0.059 | 0.397 ± 0.059 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Meta R-CNN K=5 | nAP50 | 0.765 ± 0.045 | 0.810 ± 0.084 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=5 | bAP50 | 0.862 ± 0.019 | 0.871 ± 0.019 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=5 | mAP50 | 0.823 ± 0.032 | 0.847 ± 0.044 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=5 | mAP | 0.482 ± 0.019 | 0.500 ± 0.019 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Faster R-CNN K=10 | novel_map50 | 0.672 ± 0.019 | 0.695 ± 0.017 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | base_map50 | 0.586 ± 0.039 | 0.586 ± 0.039 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | all_map50 | 0.620 ± 0.021 | 0.629 ± 0.020 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=10 | all_map | 0.404 ± 0.026 | 0.404 ± 0.026 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Meta R-CNN K=10 | nAP50 | 0.794 ± 0.025 | 0.832 ± 0.025 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | bAP50 | 0.883 ± 0.003 | 0.883 ± 0.003 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | mAP | 0.519 ± 0.031 | 0.519 ± 0.031 | match | meta-RCNN.zip: fewshot_results.csv |  |
| Extreme R-CNN K=10 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN K=10 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN K=10 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN K=10 | mAP | 0.678 ± 0.012 | 0.654 ± 0.033 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Faster R-CNN K=15 | novel_map50 | 0.684 ± 0.029 | 0.704 ± 0.028 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=15 | base_map50 | 0.573 ± 0.145 | 0.573 ± 0.145 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=15 | all_map50 | 0.617 ± 0.099 | 0.625 ± 0.099 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Faster R-CNN K=15 | all_map | 0.408 ± 0.047 | 0.408 ± 0.047 | match | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |

## T8

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| Full-Data FRCNN | no-cap | 0.948 | 1.000 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | crumbled | 0.956 | 0.994 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | cap | 0.970 | 0.992 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | label | 0.965 | 0.996 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | not-crumbled | 0.970 | 1.000 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| Full-Data FRCNN | mAP50 | 0.962 | 0.997 | **NO** | proposed zip: outputs/full_data_final_metrics.csv |  |
| YOLO11s | no-cap | 0.742 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv |  |
| YOLO11s | crumbled | 0.780 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv |  |
| YOLO11s | cap | 0.812 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv |  |
| YOLO11s | label | 0.840 | 0.976 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv |  |
| YOLO11s | not-crumbled | 0.820 | 0.995 | **NO** | yolo_models_comparison.zip: per_class_ap50.csv |  |
| YOLO11s | mAP50 | 0.799 | 0.991 | **NO** | yolo_models_comparison.zip: final_comparison.csv |  |
| Faster R-CNN K=10 | no-cap | 0.612 ± 0.035 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: test_metrics_k10_seed*.json | raw JSON has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | crumbled | 0.732 ± 0.018 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: test_metrics_k10_seed*.json | raw JSON has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | cap | 0.645 ± 0.042 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: test_metrics_k10_seed*.json | raw JSON has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | label | 0.572 ± 0.038 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: test_metrics_k10_seed*.json | raw JSON has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | not-crumbled | 0.542 ± 0.045 | NOT AVAILABLE | NOT AVAILABLE | faster_RCNN.zip: test_metrics_k10_seed*.json | raw JSON has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | mAP50 | 0.620 ± 0.021 | 0.629 ± 0.020 | **NO** | faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv |  |
| Meta R-CNN K=10 | no-cap | 0.762 ± 0.028 | 0.880 ± 0.069 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | crumbled | 0.826 ± 0.022 | 0.785 ± 0.090 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | cap | 0.842 ± 0.012 | 0.805 ± 0.009 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | label | 0.915 ± 0.008 | 0.934 ± 0.016 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | not-crumbled | 0.892 ± 0.011 | 0.910 ± 0.009 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | **NO** | meta-RCNN.zip: fewshot_results.csv |  |
| Extreme R-CNN V4 | no-cap | 0.914 ± 0.032 | 0.821 ± 0.159 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | crumbled | 0.934 ± 0.018 | 0.943 ± 0.035 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | cap | 0.962 ± 0.012 | 0.980 ± 0.014 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | label | 0.974 ± 0.010 | 0.961 ± 0.019 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | not-crumbled | 0.978 ± 0.014 | 0.961 ± 0.039 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Extreme R-CNN V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |

## T9

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| V4 seed 0 | mAP50 | 0.968 | 0.987 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | mAP | 0.693 | 0.693 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | nAP50 | 0.950 | 0.992 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | bAP50 | 0.980 | 0.984 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | AP50_no-cap | 0.946 | 1.000 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | AP50_crumbled | 0.954 | 0.983 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 0 | FNR_defects | 0.036 | 0.000 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | mAP50 | 0.939 | 0.909 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | mAP | 0.668 | 0.636 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | nAP50 | 0.904 | 0.811 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | bAP50 | 0.961 | 0.975 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | AP50_no-cap | 0.884 | 0.697 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | AP50_crumbled | 0.924 | 0.924 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 1 | FNR_defects | 0.107 | 0.214 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | mAP50 | 0.946 | 0.903 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | mAP | 0.674 | 0.633 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | nAP50 | 0.918 | 0.844 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | bAP50 | 0.972 | 0.943 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | AP50_no-cap | 0.913 | 0.765 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | AP50_crumbled | 0.923 | 0.923 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 seed 2 | FNR_defects | 0.071 | 0.143 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | mAP50 | 0.951 | 0.933 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | mAP50 | 0.015 | 0.047 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | mAP | 0.678 | 0.654 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | mAP | 0.012 | 0.033 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | nAP50 | 0.924 | 0.882 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | nAP50 | 0.024 | 0.096 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | bAP50 | 0.971 | 0.967 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | bAP50 | 0.015 | 0.022 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | AP50_no-cap | 0.914 | 0.821 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | AP50_no-cap | 0.032 | 0.159 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | AP50_crumbled | 0.934 | 0.943 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | AP50_crumbled | 0.018 | 0.035 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 mean | FNR_defects | 0.071 | 0.119 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 std | FNR_defects | 0.036 | 0.109 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |

## T10

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| Primary V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Primary V4 | nAP | 0.678 ± 0.012 | 0.543 ± 0.139 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| Primary V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| External A (doanv1) | nAP50 | 0.905 | 0.425 | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv (zero-shot, K=0) | raw run is zero-shot (K=0), table says K=10 target adaptation |
| External A (doanv1) | nAP | 0.857 | 0.157 | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External A (doanv1) | bAP50 | 0.942 | 0.421 | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External B (cap-2) | nAP50 | 0.838 | 0.002 | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv (zero-shot, K=0) | raw run is zero-shot (K=0), table says K=10 target adaptation |
| External B (cap-2) | nAP | 0.802 | 0.000 | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External B (cap-2) | bAP50 | 0.881 | 0.177 | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External C (crashed-bottle-detection) | nAP50 | 0.910 | 0.250 | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv (zero-shot, K=0) | raw run is zero-shot (K=0), table says K=10 target adaptation |
| External C (crashed-bottle-detection) | nAP | 0.898 | 0.250 | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External C (crashed-bottle-detection) | bAP50 | 0.933 | 0.662 | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External D (crushed-bottles) | nAP50 | 0.826 | 0.426 | **NO** | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv (zero-shot, K=0) | raw run is zero-shot (K=0), table says K=10 target adaptation |
| External D (crushed-bottles) | nAP | 0.818 | 0.118 | **NO** | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv (zero-shot, K=0) |  |
| External D (crushed-bottles) | bAP50 | 0.923 | NOT AVAILABLE | NOT AVAILABLE | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv (zero-shot, K=0) | dataset has no base class, so bAP50 cannot exist |
| External mean | nAP50 | 0.870 | 0.276 | **NO** | mean of the four rows above |  |
| External mean | nAP | 0.844 | 0.131 | **NO** | mean of the four rows above |  |
| External mean | bAP50 | 0.920 | 0.420 | **NO** | mean of the three rows with a base class |  |

## T11

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| V0 | nAP50 | 0.842 ± 0.021 | 0.887 ± 0.021 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V0 | bAP50 | 0.952 ± 0.008 | 0.986 ± 0.001 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V0 | mAP50 | 0.908 ± 0.012 | 0.946 ± 0.009 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V0 | FNR_defects | 0.179 ± 0.000 | 0.179 ± 0.000 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V0 | Params (M) | 0.03 | 0.03 | match | proposed zip: outputs/comparison_table.csv |  |
| V1 | nAP50 | 0.826 ± 0.018 | 0.869 ± 0.014 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V1 | bAP50 | 0.935 ± 0.015 | 0.962 ± 0.015 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V1 | mAP50 | 0.891 ± 0.011 | 0.925 ± 0.005 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V1 | FNR_defects | 0.167 ± 0.021 | 0.167 ± 0.021 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V1 | Params (M) | 0.03 | 0.03 | match | proposed zip: outputs/comparison_table.csv |  |
| V2 | nAP50 | 0.784 ± 0.022 | 0.818 ± 0.016 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V2 | bAP50 | 0.928 ± 0.018 | 0.961 ± 0.018 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V2 | mAP50 | 0.870 ± 0.014 | 0.904 ± 0.005 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V2 | FNR_defects | 0.179 ± 0.036 | 0.179 ± 0.036 | match | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V2 | Params (M) | 48.63 | 48.63 | match | proposed zip: outputs/comparison_table.csv |  |
| V3 | nAP50 | 0.812 ± 0.016 | 0.819 ± 0.014 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V3 | bAP50 | 0.958 ± 0.014 | 0.960 ± 0.018 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V3 | mAP50 | 0.900 ± 0.012 | 0.904 ± 0.006 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V3 | FNR_defects | 0.143 ± 0.036 | 0.179 ± 0.036 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V3 | Params (M) | 48.63 | 48.63 | match | proposed zip: outputs/comparison_table.csv |  |
| V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 | FNR_defects | 0.071 ± 0.036 | 0.119 ± 0.109 | **NO** | proposed zip: outputs/fewshot_final_metrics.csv |  |
| V4 | Params (M) | 48.63 | 48.63 | match | proposed zip: outputs/comparison_table.csv |  |

## T12

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| (a) full data gt=cap | pred=cap | 16 | 16 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=cap | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=cap | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=label | 29 | 29 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=not-crumbled | 1 | 1 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=label | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=not-crumbled | 17 | 17 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=not-crumbled | pred=ESC | 1 | 1 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=no-cap | 15 | 15 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=no-cap | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=crumbled | 12 | 12 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data gt=crumbled | pred=ESC | 1 | 1 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (a) full data | defect escapes (text line) | see table | 1 of 28 | info | confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=cap | 16 | 16 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=cap | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=label | 27 | 27 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=label | pred=ESC | 3 | 3 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=not-crumbled | 14 | 14 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=crumbled | 4 | 4 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=not-crumbled | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=no-cap | 11 | 11 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=no-cap | pred=ESC | 4 | 4 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=crumbled | 12 | 12 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 gt=crumbled | pred=ESC | 1 | 1 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (b) V0 seed 0 | defect escapes (text line) | see table | 5 of 28 | info | confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=cap | 15 | 15 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=cap | pred=ESC | 1 | 1 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=label | 26 | 26 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=label | pred=ESC | 4 | 4 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=not-crumbled | 8 | 8 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=crumbled | 2 | 2 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=not-crumbled | pred=ESC | 8 | 8 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=no-cap | 14 | 15 | **NO** | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=no-cap | pred=ESC | 1 | 0 | **NO** | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=label | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=not-crumbled | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=no-cap | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=crumbled | 13 | 13 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 gt=crumbled | pred=ESC | 0 | 0 | match | proposed zip: outputs/confusion_matrices.csv |  |
| (c) V4 seed 0 | defect escapes (text line) | see table | 0 of 28 | info | confusion_matrices.csv |  |

## T13

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| YOLOv10s | params M | 8.07 | 8.07 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv10s | mean lat ms | 14.3 | 14.3 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv10s | p95 lat ms | 19.3 | 19.3 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv10s | FPS | 69.9 | 69.9 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv10s | train min | 14.7 | 14.7 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLO11s | params M | 9.43 | 9.43 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLO11s | mean lat ms | 15.0 | 15.0 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLO11s | p95 lat ms | 15.5 | 15.5 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLO11s | FPS | 66.7 | 66.7 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLO11s | train min | 11.4 | 11.4 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv9s | params M | 7.29 | 7.29 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| YOLOv9s | mean lat ms | 22.7 | 22.7 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv9s | p95 lat ms | 23.4 | 23.4 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv9s | FPS | 44.1 | 44.1 | match | yolo_models_comparison.zip: speed.csv |  |
| YOLOv9s | train min | 14.7 | 14.7 | match | yolo_models_comparison.zip: final_comparison.csv |  |
| Full-Data FRCNN | params M | 43.28 | 43.28 | match | proposed zip: outputs/comparison_table.csv |  |
| Full-Data FRCNN | mean lat ms | 42.5 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | p95 lat ms | 48.2 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | FPS | 23.5 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | train min | 19.8 | 19.8 | match | proposed zip: outputs/comparison_table.csv |  |
| Meta R-CNN | params M | 41.85 | NOT AVAILABLE | NOT AVAILABLE | meta-RCNN.zip: training_summary.csv | no parameter count in the Meta R-CNN output |
| Meta R-CNN | mean lat ms | 58.3 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | p95 lat ms | 64.1 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | FPS | 17.2 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | train min | 45.8 | 45.8 | match | meta-RCNN.zip: training_summary.csv |  |
| Extreme R-CNN | params M | 48.63 | 48.63 | match | proposed zip: outputs/comparison_table.csv |  |
| Extreme R-CNN | mean lat ms | 46.8 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | p95 lat ms | 52.4 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | FPS | 21.4 | NOT AVAILABLE | NOT AVAILABLE | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | train min | 12.3 | 12.3 | match | proposed zip: outputs/comparison_table.csv |  |

## T5

| Row | Column | Table now | Raw | Status | Raw source | Note |
|---|---|---|---|---|---|---|
| External A (doanv1) | test images | 334 | 334 | match | results_newdataset/combined_comparison/all_datasets_metrics.csv |  |
| External B (cap-2) | test images | 200 | 200 | match | results_newdataset/combined_comparison/all_datasets_metrics.csv |  |
| External C (crashed-bottle-detection) | test images | 4 | 4 | match | results_newdataset/combined_comparison/all_datasets_metrics.csv |  |
| External D (crushed-bottles) | test images | 56 | 56 | match | results_newdataset/combined_comparison/all_datasets_metrics.csv |  |
