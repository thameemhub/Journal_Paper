# TABLE_PROVENANCE (report only, DRAFT 2026-11-16)

Every result number in the tables, with the raw file and raw cells it comes from, the per-seed values and the value now in the paper. Built by `layout_tools/table_provenance_cells.py`; machine-readable copy: `TABLE_PROVENANCE_DRAFT.csv`.

- Paper values: `manuscript_r19_DRAFT/sections_rewritten` (Tables 6-13 are byte-identical to the earlier drafts; nothing was edited).
- Raw values: result zips in `Output_Result/` (extracted read-only to `working/t11raw/`) and `results_newdataset/`.
- Statistics: mean and sample std (n-1) over **all** seeds present (3 seeds, 0-2, for every few-shot run); no seed dropped. FNR_defects also gets a Wilson 95% interval from the pooled missed/total defect boxes of the three seeds.
- "match" = equal after rounding to the table's decimals (mean and std). "NO" = differs. "NOT AVAILABLE" = no raw output exists.
- Tables 1 (layer configuration) and 4 (literature survey) contain no experimental results and are not listed.

## Count per table

| Table | Content | Cells | match | differ (NO) | NOT AVAILABLE |
|---|---|---|---|---|---|
| T2 | dataset counts | 23 | 23 | 0 | 0 |
| T3 | box statistics | 25 | 25 | 0 | 0 |
| T5 | external dataset image counts | 4 | 4 | 0 | 0 |
| T6 | main comparison | 40 | 6 | 32 | 2 |
| T7 | K-shot progression | 32 | 14 | 18 | 0 |
| T8 | per-class AP50 | 30 | 0 | 25 | 5 |
| T9 | per-seed V4 | 35 | 3 | 32 | 0 |
| T10 | cross-dataset transfer | 18 | 0 | 17 | 1 |
| T11 | ablation | 25 | 8 | 17 | 0 |
| T12 | confusion matrices | 90 | 88 | 2 | 0 |
| T13 | speed and cost | 30 | 20 | 0 | 10 |
| **All** | | **352** | **191** | **143** | **18** |

## T2: dataset counts

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| cap | train | 473 | 473 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `cap`, column `train` |  |
| cap | valid | 6 | 6 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `cap`, column `valid` |  |
| cap | test | 16 | 16 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `cap`, column `test` |  |
| cap | total | 495 | 495 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `cap`, sum of columns train+valid+test |  |
| label | train | 684 | 684 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `label`, column `train` |  |
| label | valid | 8 | 8 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `label`, column `valid` |  |
| label | test | 30 | 30 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `label`, column `test` |  |
| label | total | 722 | 722 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `label`, sum of columns train+valid+test |  |
| not-crumbled | train | 540 | 540 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `not-crumbled`, column `train` |  |
| not-crumbled | valid | 5 | 5 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `not-crumbled`, column `valid` |  |
| not-crumbled | test | 18 | 18 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `not-crumbled`, column `test` |  |
| not-crumbled | total | 563 | 563 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `not-crumbled`, sum of columns train+valid+test |  |
| no-cap | train | 378 | 378 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `no-cap`, column `train` |  |
| no-cap | valid | 5 | 5 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `no-cap`, column `valid` |  |
| no-cap | test | 15 | 15 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `no-cap`, column `test` |  |
| no-cap | total | 398 | 398 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `no-cap`, sum of columns train+valid+test |  |
| crumbled | train | 303 | 303 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `crumbled`, column `train` |  |
| crumbled | valid | 6 | 6 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `crumbled`, column `valid` |  |
| crumbled | test | 13 | 13 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `crumbled`, column `test` |  |
| crumbled | total | 322 | 322 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `crumbled`, sum of columns train+valid+test |  |
| images | train | 681 | 681 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `IMAGES`, column `train` |  |
| images | valid | 10 | 10 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `IMAGES`, column `valid` |  |
| images | test | 25 | 25 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv | row `IMAGES`, column `test` |  |

## T3: box statistics

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| cap | boxes | 473 | 473 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`cap`, column `n_boxes` |  |
| cap | median w | 81.0 | 81.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`cap`, column `median_w_px` |  |
| cap | median h | 48.0 | 48.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`cap`, column `median_h_px` |  |
| cap | rel. area % | 9.7 | 9.7 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`cap`, column `median_rel_size` x 100 |  |
| cap | small % | 24.7 | 24.7 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`cap`, column `pct_small_lt32px` |  |
| label | boxes | 684 | 684 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`label`, column `n_boxes` |  |
| label | median w | 201.0 | 201.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`label`, column `median_w_px` |  |
| label | median h | 126.2 | 126.2 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`label`, column `median_h_px` |  |
| label | rel. area % | 25.3 | 25.3 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`label`, column `median_rel_size` x 100 |  |
| label | small % | 0.0 | 0.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`label`, column `pct_small_lt32px` |  |
| not-crumbled | boxes | 540 | 540 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`not-crumbled`, column `n_boxes` |  |
| not-crumbled | median w | 170.5 | 170.5 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`not-crumbled`, column `median_w_px` |  |
| not-crumbled | median h | 443.5 | 443.5 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`not-crumbled`, column `median_h_px` |  |
| not-crumbled | rel. area % | 45.1 | 45.1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`not-crumbled`, column `median_rel_size` x 100 |  |
| not-crumbled | small % | 0.0 | 0.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`not-crumbled`, column `pct_small_lt32px` |  |
| no-cap | boxes | 378 | 378 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`no-cap`, column `n_boxes` |  |
| no-cap | median w | 117.0 | 117.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`no-cap`, column `median_w_px` |  |
| no-cap | median h | 50.0 | 50.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`no-cap`, column `median_h_px` |  |
| no-cap | rel. area % | 12.1 | 12.1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`no-cap`, column `median_rel_size` x 100 |  |
| no-cap | small % | 22.8 | 22.8 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`no-cap`, column `pct_small_lt32px` |  |
| crumbled | boxes | 303 | 303 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`crumbled`, column `n_boxes` |  |
| crumbled | median w | 304.0 | 304.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`crumbled`, column `median_w_px` |  |
| crumbled | median h | 510.0 | 510.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`crumbled`, column `median_h_px` |  |
| crumbled | rel. area % | 61.1 | 61.1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`crumbled`, column `median_rel_size` x 100 |  |
| crumbled | small % | 0.0 | 0.0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv | row cls=`crumbled`, column `pct_small_lt32px` |  |

## T5: external dataset image counts

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| External A (doanv1) | test images | 334 | 334 |  |  | match | results_newdataset/combined_comparison/all_datasets_metrics.csv | row Dataset=`doanv1`, column `Images` |  |
| External B (cap-2) | test images | 200 | 200 |  |  | match | results_newdataset/combined_comparison/all_datasets_metrics.csv | row Dataset=`cap-2`, column `Images` |  |
| External C (crashed-bottle-detection) | test images | 4 | 4 |  |  | match | results_newdataset/combined_comparison/all_datasets_metrics.csv | row Dataset=`crashed-bottle-detection`, column `Images` |  |
| External D (crushed-bottles) | test images | 56 | 56 |  |  | match | results_newdataset/combined_comparison/all_datasets_metrics.csv | row Dataset=`crushed-bottles`, column `Images` |  |

## T6: main comparison

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| Full-Data FRCNN | nAP50 | 0.952 | 0.997 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `nAP50` | one run (seed 0), no std |
| Full-Data FRCNN | bAP50 | 0.968 | 0.996 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `bAP50` | one run (seed 0), no std |
| Full-Data FRCNN | mAP50 | 0.962 | 0.997 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `mAP50` | one run (seed 0), no std |
| Full-Data FRCNN | mAP | 0.724 | 0.775 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `mAP` | one run (seed 0), no std |
| Full-Data FRCNN | FNR_defects | 0.036 | 0.036 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `FNR_defects` | per seed missed/defects: s0 1/28; pooled 1/28 = 0.036, Wilson 95% [0.006, 0.177]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| YOLOv9s | nAP50 | 0.748 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=no-cap, crumbled; column `YOLOv9s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv9s | bAP50 | 0.812 | 0.993 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=cap, label, not-crumbled; column `YOLOv9s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv9s | mAP50 | 0.786 | 0.994 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv9s`, column `mAP50` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv9s | mAP | 0.518 | 0.842 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv9s`, column `mAP50-95` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv9s | FNR_def | 0.179 | 0.000 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > line_quality.csv | rows model=`YOLOv9s`; column `FNR (missed defects)`; max over thresholds | image-level FNR at thresholds 0.1-0.7: 0.00; raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv10s | nAP50 | 0.772 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=no-cap, crumbled; column `YOLOv10s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv10s | bAP50 | 0.824 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=cap, label, not-crumbled; column `YOLOv10s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv10s | mAP50 | 0.803 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv10s`, column `mAP50` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv10s | mAP | 0.534 | 0.838 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv10s`, column `mAP50-95` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLOv10s | FNR_def | 0.143 | 0.000 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > line_quality.csv | rows model=`YOLOv10s`; column `FNR (missed defects)`; max over thresholds | image-level FNR at thresholds 0.1-0.7: 0.00; raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | nAP50 | 0.761 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=no-cap, crumbled; column `YOLO11s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | bAP50 | 0.819 | 0.989 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | rows class=cap, label, not-crumbled; column `YOLO11s`; mean | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | mAP50 | 0.796 | 0.991 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLO11s`, column `mAP50` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | mAP | 0.526 | 0.822 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLO11s`, column `mAP50-95` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | FNR_def | 0.143 | 0.040 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > line_quality.csv | rows model=`YOLO11s`; column `FNR (missed defects)`; max over thresholds | image-level FNR at thresholds 0.1-0.7: 0.00, 0.04; raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| Faster R-CNN K=10 | novel_map50 | 0.672 ± 0.019 | 0.695 ± 0.017 | 3 | s0 0.676, s1 0.704, s2 0.706 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `novel_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | base_map50 | 0.586 ± 0.039 | 0.586 ± 0.039 | 3 | s0 0.608, s1 0.608, s2 0.540 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `base_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | all_map50 | 0.620 ± 0.021 | 0.629 ± 0.020 | 3 | s0 0.635, s1 0.647, s2 0.607 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | all_map | 0.404 ± 0.026 | 0.404 ± 0.026 | 3 | s0 0.411, s1 0.427, s2 0.375 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `all_map`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | FNR_def | 0.179 ± 0.000 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | - | no FNR in the raw output |
| TFA V0 | nAP50 | 0.842 ± 0.021 | 0.887 ± 0.021 | 3 | s0 0.911, s1 0.876, s2 0.874 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| TFA V0 | bAP50 | 0.952 ± 0.008 | 0.986 ± 0.001 | 3 | s0 0.987, s1 0.985, s2 0.986 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| TFA V0 | mAP50 | 0.908 ± 0.012 | 0.946 ± 0.009 | 3 | s0 0.956, s1 0.941, s2 0.941 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| TFA V0 | mAP | 0.638 ± 0.015 | 0.663 ± 0.029 | 3 | s0 0.634, s1 0.691, s2 0.663 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `mAP`; 3 rows (seeds 0,1,2) |  |
| TFA V0 | FNR_defects | 0.179 ± 0.000 | 0.179 ± 0.000 | 3 | s0 0.179, s1 0.179, s2 0.179 | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 5/28, s1 5/28, s2 5/28; pooled 15/84 = 0.179, Wilson 95% [0.111, 0.274]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| Meta R-CNN K=10 | nAP50 | 0.794 ± 0.025 | 0.832 ± 0.025 | 3 | s0 0.821, s1 0.814, s2 0.861 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | bAP50 | 0.883 ± 0.003 | 0.883 ± 0.003 | 3 | s0 0.881, s1 0.887, s2 0.882 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | 3 | s0 0.857, s1 0.858, s2 0.873 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | mAP | 0.519 ± 0.031 | 0.519 ± 0.031 | 3 | s0 0.522, s1 0.486, s2 0.548 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | FNR_def | 0.143 ± 0.036 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/meta-RCNN.zip > fewshot_results.csv | - | no FNR in the raw output |
| Extreme R-CNN V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | mAP | 0.678 ± 0.012 | 0.654 ± 0.033 | 3 | s0 0.693, s1 0.636, s2 0.633 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | FNR_defects | 0.071 ± 0.036 | 0.119 ± 0.109 | 3 | s0 0.000, s1 0.214, s2 0.143 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 0/28, s1 6/28, s2 4/28; pooled 10/84 = 0.119, Wilson 95% [0.066, 0.205]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |

## T7: K-shot progression

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| Faster R-CNN K=1 | novel_map50 | 0.397 ± 0.060 | 0.397 ± 0.060 | 3 | s0 0.451, s1 0.332, s2 0.407 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=1; column `novel_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=1 | base_map50 | 0.785 ± 0.083 | 0.785 ± 0.083 | 3 | s0 0.701, s1 0.789, s2 0.866 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=1; column `base_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=1 | all_map50 | 0.630 ± 0.046 | 0.630 ± 0.045 | 3 | s0 0.601, s1 0.606, s2 0.682 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=1; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=1 | all_map | 0.369 ± 0.025 | 0.369 ± 0.025 | 3 | s0 0.355, s1 0.354, s2 0.398 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=1; column `all_map`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=1 | nAP50 | 0.454 ± 0.235 | 0.454 ± 0.235 | 3 | s0 0.691, s1 0.222, s2 0.449 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=1; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=1 | bAP50 | 0.876 ± 0.012 | 0.876 ± 0.012 | 3 | s0 0.877, s1 0.888, s2 0.863 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=1; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=1 | mAP50 | 0.707 ± 0.091 | 0.707 ± 0.091 | 3 | s0 0.803, s1 0.621, s2 0.697 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=1; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=1 | mAP | 0.409 ± 0.047 | 0.409 ± 0.047 | 3 | s0 0.456, s1 0.363, s2 0.409 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=1; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=5 | novel_map50 | 0.647 ± 0.030 | 0.677 ± 0.030 | 3 | s0 0.643, s1 0.700, s2 0.689 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=5; column `novel_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=5 | base_map50 | 0.619 ± 0.148 | 0.619 ± 0.148 | 3 | s0 0.462, s1 0.641, s2 0.755 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=5; column `base_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=5 | all_map50 | 0.630 ± 0.099 | 0.643 ± 0.099 | 3 | s0 0.535, s1 0.664, s2 0.729 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=5; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=5 | all_map | 0.385 ± 0.059 | 0.397 ± 0.059 | 3 | s0 0.344, s1 0.387, s2 0.461 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=5; column `all_map`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=5 | nAP50 | 0.765 ± 0.045 | 0.810 ± 0.084 | 3 | s0 0.844, s1 0.714, s2 0.872 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=5; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=5 | bAP50 | 0.862 ± 0.019 | 0.871 ± 0.019 | 3 | s0 0.888, s1 0.851, s2 0.874 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=5; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=5 | mAP50 | 0.823 ± 0.032 | 0.847 ± 0.044 | 3 | s0 0.870, s1 0.796, s2 0.873 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=5; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=5 | mAP | 0.482 ± 0.019 | 0.500 ± 0.019 | 3 | s0 0.514, s1 0.479, s2 0.506 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=5; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | novel_map50 | 0.672 ± 0.019 | 0.695 ± 0.017 | 3 | s0 0.676, s1 0.704, s2 0.706 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `novel_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | base_map50 | 0.586 ± 0.039 | 0.586 ± 0.039 | 3 | s0 0.608, s1 0.608, s2 0.540 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `base_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | all_map50 | 0.620 ± 0.021 | 0.629 ± 0.020 | 3 | s0 0.635, s1 0.647, s2 0.607 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=10 | all_map | 0.404 ± 0.026 | 0.404 ± 0.026 | 3 | s0 0.411, s1 0.427, s2 0.375 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `all_map`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | nAP50 | 0.794 ± 0.025 | 0.832 ± 0.025 | 3 | s0 0.821, s1 0.814, s2 0.861 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | bAP50 | 0.883 ± 0.003 | 0.883 ± 0.003 | 3 | s0 0.881, s1 0.887, s2 0.882 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | 3 | s0 0.857, s1 0.858, s2 0.873 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | mAP | 0.519 ± 0.031 | 0.519 ± 0.031 | 3 | s0 0.522, s1 0.486, s2 0.548 | match | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN K=10 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN K=10 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN K=10 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN K=10 | mAP | 0.678 ± 0.012 | 0.654 ± 0.033 | 3 | s0 0.693, s1 0.636, s2 0.633 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=15 | novel_map50 | 0.684 ± 0.029 | 0.704 ± 0.028 | 3 | s0 0.686, s1 0.737, s2 0.690 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=15; column `novel_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=15 | base_map50 | 0.573 ± 0.145 | 0.573 ± 0.145 | 3 | s0 0.485, s1 0.741, s2 0.493 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=15; column `base_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=15 | all_map50 | 0.617 ± 0.099 | 0.625 ± 0.099 | 3 | s0 0.565, s1 0.739, s2 0.572 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=15; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Faster R-CNN K=15 | all_map | 0.408 ± 0.047 | 0.408 ± 0.047 | 3 | s0 0.383, s1 0.461, s2 0.378 | match | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=15; column `all_map`; 3 rows (seeds 0,1,2) |  |

## T8: per-class AP50

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| Full-Data FRCNN | no-cap | 0.948 | 1.000 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `AP50_no-cap` |  |
| Full-Data FRCNN | crumbled | 0.956 | 0.994 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `AP50_crumbled` |  |
| Full-Data FRCNN | cap | 0.970 | 0.992 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `AP50_cap` |  |
| Full-Data FRCNN | label | 0.965 | 0.996 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `AP50_label` |  |
| Full-Data FRCNN | not-crumbled | 0.970 | 1.000 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `AP50_not-crumbled` |  |
| Full-Data FRCNN | mAP50 | 0.962 | 0.997 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv | single row; column `mAP50` |  |
| YOLO11s | no-cap | 0.742 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | row class=`no-cap`, column `YOLO11s` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | crumbled | 0.780 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | row class=`crumbled`, column `YOLO11s` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | cap | 0.812 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | row class=`cap`, column `YOLO11s` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | label | 0.840 | 0.976 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | row class=`label`, column `YOLO11s` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | not-crumbled | 0.820 | 0.995 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > per_class_ap50.csv | row class=`not-crumbled`, column `YOLO11s` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| YOLO11s | mAP50 | 0.799 | 0.991 |  |  | **NO** | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLO11s`, column `mAP50` | raw YOLO run was trained on the full training split (fraction 1.0), not limited data |
| Faster R-CNN K=10 | no-cap | 0.612 ± 0.035 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json | - | raw output has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | crumbled | 0.732 ± 0.018 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json | - | raw output has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | cap | 0.645 ± 0.042 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json | - | raw output has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | label | 0.572 ± 0.038 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json | - | raw output has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | not-crumbled | 0.542 ± 0.045 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json | - | raw output has only all/base/novel, no per-class AP |
| Faster R-CNN K=10 | mAP50 | 0.620 ± 0.021 | 0.629 ± 0.020 | 3 | s0 0.635, s1 0.647, s2 0.607 | **NO** | Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv | rows k_shot=10; column `all_map50`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | no-cap | 0.762 ± 0.028 | 0.880 ± 0.069 | 3 | s0 0.956, s1 0.822, s2 0.861 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `AP50_no-cap`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | crumbled | 0.826 ± 0.022 | 0.785 ± 0.090 | 3 | s0 0.686, s1 0.807, s2 0.862 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `AP50_crumbled`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | cap | 0.842 ± 0.012 | 0.805 ± 0.009 | 3 | s0 0.804, s1 0.796, s2 0.814 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `AP50_cap`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | label | 0.915 ± 0.008 | 0.934 ± 0.016 | 3 | s0 0.938, s1 0.948, s2 0.916 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `AP50_label`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | not-crumbled | 0.892 ± 0.011 | 0.910 ± 0.009 | 3 | s0 0.900, s1 0.916, s2 0.915 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `AP50_not-crumbled`; 3 rows (seeds 0,1,2) |  |
| Meta R-CNN K=10 | mAP50 | 0.847 ± 0.009 | 0.863 ± 0.009 | 3 | s0 0.857, s1 0.858, s2 0.873 | **NO** | Output_Result/meta-RCNN.zip > fewshot_results.csv | rows k_shot=10; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | no-cap | 0.914 ± 0.032 | 0.821 ± 0.159 | 3 | s0 1.000, s1 0.697, s2 0.765 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_no-cap`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | crumbled | 0.934 ± 0.018 | 0.943 ± 0.035 | 3 | s0 0.983, s1 0.924, s2 0.923 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_crumbled`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | cap | 0.962 ± 0.012 | 0.980 ± 0.014 | 3 | s0 0.996, s1 0.970, s2 0.973 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_cap`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | label | 0.974 ± 0.010 | 0.961 ± 0.019 | 3 | s0 0.977, s1 0.966, s2 0.940 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_label`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | not-crumbled | 0.978 ± 0.014 | 0.961 ± 0.039 | 3 | s0 0.979, s1 0.988, s2 0.916 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_not-crumbled`; 3 rows (seeds 0,1,2) |  |
| Extreme R-CNN V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |

## T9: per-seed V4

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| V4 seed 0 | mAP50 | 0.968 | 0.987 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `mAP50` |  |
| V4 seed 0 | mAP | 0.693 | 0.693 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `mAP` |  |
| V4 seed 0 | nAP50 | 0.950 | 0.992 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `nAP50` |  |
| V4 seed 0 | bAP50 | 0.980 | 0.984 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `bAP50` |  |
| V4 seed 0 | AP50_no-cap | 0.946 | 1.000 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `AP50_no-cap` |  |
| V4 seed 0 | AP50_crumbled | 0.954 | 0.983 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `AP50_crumbled` |  |
| V4 seed 0 | FNR_defects | 0.036 | 0.000 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0; column `FNR_defects` |  |
| V4 seed 1 | mAP50 | 0.939 | 0.909 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `mAP50` |  |
| V4 seed 1 | mAP | 0.668 | 0.636 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `mAP` |  |
| V4 seed 1 | nAP50 | 0.904 | 0.811 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `nAP50` |  |
| V4 seed 1 | bAP50 | 0.961 | 0.975 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `bAP50` |  |
| V4 seed 1 | AP50_no-cap | 0.884 | 0.697 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `AP50_no-cap` |  |
| V4 seed 1 | AP50_crumbled | 0.924 | 0.924 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `AP50_crumbled` |  |
| V4 seed 1 | FNR_defects | 0.107 | 0.214 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=1; column `FNR_defects` |  |
| V4 seed 2 | mAP50 | 0.946 | 0.903 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `mAP50` |  |
| V4 seed 2 | mAP | 0.674 | 0.633 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `mAP` |  |
| V4 seed 2 | nAP50 | 0.918 | 0.844 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `nAP50` |  |
| V4 seed 2 | bAP50 | 0.972 | 0.943 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `bAP50` |  |
| V4 seed 2 | AP50_no-cap | 0.913 | 0.765 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `AP50_no-cap` |  |
| V4 seed 2 | AP50_crumbled | 0.923 | 0.923 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `AP50_crumbled` |  |
| V4 seed 2 | FNR_defects | 0.071 | 0.143 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=2; column `FNR_defects` |  |
| V4 mean | mAP50 | 0.951 | 0.933 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | mAP50 | 0.015 | 0.047 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | mAP | 0.678 | 0.654 | 3 | s0 0.693, s1 0.636, s2 0.633 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | mAP | 0.012 | 0.033 | 3 | s0 0.693, s1 0.636, s2 0.633 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | nAP50 | 0.924 | 0.882 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | nAP50 | 0.024 | 0.096 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | bAP50 | 0.971 | 0.967 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | bAP50 | 0.015 | 0.022 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | AP50_no-cap | 0.914 | 0.821 | 3 | s0 1.000, s1 0.697, s2 0.765 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_no-cap`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | AP50_no-cap | 0.032 | 0.159 | 3 | s0 1.000, s1 0.697, s2 0.765 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_no-cap`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | AP50_crumbled | 0.934 | 0.943 | 3 | s0 0.983, s1 0.924, s2 0.923 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_crumbled`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | AP50_crumbled | 0.018 | 0.035 | 3 | s0 0.983, s1 0.924, s2 0.923 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `AP50_crumbled`; 3 rows (seeds 0,1,2); sample std (n-1) |  |
| V4 mean | FNR_defects | 0.071 | 0.119 | 3 | s0 0.000, s1 0.214, s2 0.143 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2); mean |  |
| V4 std | FNR_defects | 0.036 | 0.109 | 3 | s0 0.000, s1 0.214, s2 0.143 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2); sample std (n-1) |  |

## T10: cross-dataset transfer

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| Primary V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| Primary V4 | nAP | 0.678 ± 0.012 | 0.543 ± 0.139 | 3 | s0 0.702, s1 0.441, s2 0.485 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP`; 3 rows (seeds 0,1,2) |  |
| Primary V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| External A (doanv1) | nAP50 | 0.905 | 0.425 |  |  | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv | row class=no-cap, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External A (doanv1) | nAP | 0.857 | 0.157 |  |  | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv | row class=no-cap, column `AP` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External A (doanv1) | bAP50 | 0.942 | 0.421 |  |  | **NO** | results_newdataset/doanv1/metrics/per_class_metrics.csv | row class=cap, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External B (cap-2) | nAP50 | 0.838 | 0.002 |  |  | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv | row class=no-cap, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External B (cap-2) | nAP | 0.802 | 0.000 |  |  | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv | row class=no-cap, column `AP` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External B (cap-2) | bAP50 | 0.881 | 0.177 |  |  | **NO** | results_newdataset/cap-2/metrics/per_class_metrics.csv | row class=cap, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External C (crashed-bottle-detection) | nAP50 | 0.910 | 0.250 |  |  | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv | row class=crumbled, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External C (crashed-bottle-detection) | nAP | 0.898 | 0.250 |  |  | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv | row class=crumbled, column `AP` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External C (crashed-bottle-detection) | bAP50 | 0.933 | 0.662 |  |  | **NO** | results_newdataset/crashed-bottle-detection/metrics/per_class_metrics.csv | row class=not-crumbled, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External D (crushed-bottles) | nAP50 | 0.826 | 0.426 |  |  | **NO** | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv | row class=crumbled, column `AP50` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External D (crushed-bottles) | nAP | 0.818 | 0.118 |  |  | **NO** | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv | row class=crumbled, column `AP` | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External D (crushed-bottles) | bAP50 | 0.923 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | results_newdataset/crushed-bottles/metrics/per_class_metrics.csv | - | dataset has no base class, so bAP50 cannot exist |
| External mean | nAP50 | 0.870 | 0.276 |  |  | **NO** | computed | mean of the four External rows | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External mean | nAP | 0.844 | 0.131 |  |  | **NO** | computed | mean of the four External rows | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |
| External mean | bAP50 | 0.920 | 0.420 |  |  | **NO** | computed | mean of the three rows with a base class | raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation |

## T11: ablation

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| V0 | nAP50 | 0.842 ± 0.021 | 0.887 ± 0.021 | 3 | s0 0.911, s1 0.876, s2 0.874 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| V0 | bAP50 | 0.952 ± 0.008 | 0.986 ± 0.001 | 3 | s0 0.987, s1 0.985, s2 0.986 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| V0 | mAP50 | 0.908 ± 0.012 | 0.946 ± 0.009 | 3 | s0 0.956, s1 0.941, s2 0.941 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| V0 | FNR_defects | 0.179 ± 0.000 | 0.179 ± 0.000 | 3 | s0 0.179, s1 0.179, s2 0.179 | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V0_TFA_cos_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 5/28, s1 5/28, s2 5/28; pooled 15/84 = 0.179, Wilson 95% [0.111, 0.274]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| V0 | Params (M) | 0.03 | 0.03 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V0_TFA_cos_K10`, column `trainable_params_M` |  |
| V1 | nAP50 | 0.826 ± 0.018 | 0.869 ± 0.014 | 3 | s0 0.884, s1 0.856, s2 0.867 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V1_SS_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| V1 | bAP50 | 0.935 ± 0.015 | 0.962 ± 0.015 | 3 | s0 0.953, s1 0.979, s2 0.954 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V1_SS_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| V1 | mAP50 | 0.891 ± 0.011 | 0.925 ± 0.005 | 3 | s0 0.925, s1 0.929, s2 0.919 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V1_SS_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| V1 | FNR_defects | 0.167 ± 0.021 | 0.167 ± 0.021 | 3 | s0 0.143, s1 0.179, s2 0.179 | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V1_SS_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 4/28, s1 5/28, s2 5/28; pooled 14/84 = 0.167, Wilson 95% [0.102, 0.261]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| V1 | Params (M) | 0.03 | 0.03 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V1_SS_K10`, column `trainable_params_M` |  |
| V2 | nAP50 | 0.784 ± 0.022 | 0.818 ± 0.016 | 3 | s0 0.809, s1 0.809, s2 0.837 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V2_SS_unfrozen_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| V2 | bAP50 | 0.928 ± 0.018 | 0.961 ± 0.018 | 3 | s0 0.965, s1 0.976, s2 0.941 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V2_SS_unfrozen_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| V2 | mAP50 | 0.870 ± 0.014 | 0.904 ± 0.005 | 3 | s0 0.903, s1 0.909, s2 0.899 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V2_SS_unfrozen_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| V2 | FNR_defects | 0.179 ± 0.036 | 0.179 ± 0.036 | 3 | s0 0.179, s1 0.214, s2 0.143 | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V2_SS_unfrozen_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 5/28, s1 6/28, s2 4/28; pooled 15/84 = 0.179, Wilson 95% [0.111, 0.274]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| V2 | Params (M) | 48.63 | 48.63 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V2_SS_unfrozen_K10`, column `trainable_params_M` |  |
| V3 | nAP50 | 0.812 ± 0.016 | 0.819 ± 0.014 | 3 | s0 0.813, s1 0.810, s2 0.835 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V3_SS_KD_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| V3 | bAP50 | 0.958 ± 0.014 | 0.960 ± 0.018 | 3 | s0 0.962, s1 0.978, s2 0.942 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V3_SS_KD_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| V3 | mAP50 | 0.900 ± 0.012 | 0.904 ± 0.006 | 3 | s0 0.902, s1 0.911, s2 0.899 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V3_SS_KD_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| V3 | FNR_defects | 0.143 ± 0.036 | 0.179 ± 0.036 | 3 | s0 0.179, s1 0.214, s2 0.143 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V3_SS_KD_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 5/28, s1 6/28, s2 4/28; pooled 15/84 = 0.179, Wilson 95% [0.111, 0.274]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| V3 | Params (M) | 48.63 | 48.63 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V3_SS_KD_K10`, column `trainable_params_M` |  |
| V4 | nAP50 | 0.924 ± 0.024 | 0.882 ± 0.096 | 3 | s0 0.992, s1 0.811, s2 0.844 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `nAP50`; 3 rows (seeds 0,1,2) |  |
| V4 | bAP50 | 0.971 ± 0.015 | 0.967 ± 0.022 | 3 | s0 0.984, s1 0.975, s2 0.943 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `bAP50`; 3 rows (seeds 0,1,2) |  |
| V4 | mAP50 | 0.951 ± 0.015 | 0.933 ± 0.047 | 3 | s0 0.987, s1 0.909, s2 0.903 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `mAP50`; 3 rows (seeds 0,1,2) |  |
| V4 | FNR_defects | 0.071 ± 0.036 | 0.119 ± 0.109 | 3 | s0 0.000, s1 0.214, s2 0.143 | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv | rows run=`B_V4_Extreme_RCNN_K10`; column `FNR_defects`; 3 rows (seeds 0,1,2) | per seed missed/defects: s0 0/28, s1 6/28, s2 4/28; pooled 10/84 = 0.119, Wilson 95% [0.066, 0.205]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: checked |
| V4 | Params (M) | 48.63 | 48.63 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V4_Extreme_RCNN_K10`, column `trainable_params_M` |  |

## T12: confusion matrices

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| (a) full data gt=cap | pred=cap | 16 | 16 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`cap`; column `count` |  |
| (a) full data gt=cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`label`; column `count` |  |
| (a) full data gt=cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`not-crumbled`; column `count` |  |
| (a) full data gt=cap | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`no-cap`; column `count` |  |
| (a) full data gt=cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`crumbled`; column `count` |  |
| (a) full data gt=cap | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`cap`, pred_class=`MISSED`; column `count` |  |
| (a) full data gt=label | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`cap`; column `count` |  |
| (a) full data gt=label | pred=label | 29 | 29 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`label`; column `count` |  |
| (a) full data gt=label | pred=not-crumbled | 1 | 1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`not-crumbled`; column `count` |  |
| (a) full data gt=label | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`no-cap`; column `count` |  |
| (a) full data gt=label | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`crumbled`; column `count` |  |
| (a) full data gt=label | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`label`, pred_class=`MISSED`; column `count` |  |
| (a) full data gt=not-crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`cap`; column `count` |  |
| (a) full data gt=not-crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`label`; column `count` |  |
| (a) full data gt=not-crumbled | pred=not-crumbled | 17 | 17 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (a) full data gt=not-crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`no-cap`; column `count` |  |
| (a) full data gt=not-crumbled | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`crumbled`; column `count` |  |
| (a) full data gt=not-crumbled | pred=ESC | 1 | 1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`not-crumbled`, pred_class=`MISSED`; column `count` |  |
| (a) full data gt=no-cap | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`cap`; column `count` |  |
| (a) full data gt=no-cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`label`; column `count` |  |
| (a) full data gt=no-cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`not-crumbled`; column `count` |  |
| (a) full data gt=no-cap | pred=no-cap | 15 | 15 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`no-cap`; column `count` |  |
| (a) full data gt=no-cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`crumbled`; column `count` |  |
| (a) full data gt=no-cap | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`no-cap`, pred_class=`MISSED`; column `count` |  |
| (a) full data gt=crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`cap`; column `count` |  |
| (a) full data gt=crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`label`; column `count` |  |
| (a) full data gt=crumbled | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (a) full data gt=crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`no-cap`; column `count` |  |
| (a) full data gt=crumbled | pred=crumbled | 12 | 12 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`crumbled`; column `count` |  |
| (a) full data gt=crumbled | pred=ESC | 1 | 1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`A_full_data`, seed=0, gt_class=`crumbled`, pred_class=`MISSED`; column `count` |  |
| (a) full data | defect escapes | see table | 1 of 28 |  |  | info | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | run=`A_full_data`, seed=0, gt in no-cap/crumbled, pred=MISSED | one run (seed 0) in the raw file |
| (b) V0 seed 0 gt=cap | pred=cap | 16 | 16 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`cap`; column `count` |  |
| (b) V0 seed 0 gt=cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`label`; column `count` |  |
| (b) V0 seed 0 gt=cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`not-crumbled`; column `count` |  |
| (b) V0 seed 0 gt=cap | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`no-cap`; column `count` |  |
| (b) V0 seed 0 gt=cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`crumbled`; column `count` |  |
| (b) V0 seed 0 gt=cap | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`cap`, pred_class=`MISSED`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`cap`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=label | 27 | 27 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`label`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`not-crumbled`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`no-cap`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`crumbled`; column `count` |  |
| (b) V0 seed 0 gt=label | pred=ESC | 3 | 3 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`label`, pred_class=`MISSED`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`cap`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`label`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=not-crumbled | 14 | 14 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`no-cap`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=crumbled | 4 | 4 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`crumbled`; column `count` |  |
| (b) V0 seed 0 gt=not-crumbled | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`MISSED`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`cap`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`label`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`not-crumbled`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=no-cap | 11 | 11 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`no-cap`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`crumbled`; column `count` |  |
| (b) V0 seed 0 gt=no-cap | pred=ESC | 4 | 4 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`no-cap`, pred_class=`MISSED`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`cap`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`label`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`no-cap`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=crumbled | 12 | 12 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`crumbled`; column `count` |  |
| (b) V0 seed 0 gt=crumbled | pred=ESC | 1 | 1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V0_TFA_cos_K10`, seed=0, gt_class=`crumbled`, pred_class=`MISSED`; column `count` |  |
| (b) V0 seed 0 | defect escapes | see table | 5 of 28 |  |  | info | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | run=`B_V0_TFA_cos_K10`, seed=0, gt in no-cap/crumbled, pred=MISSED | only seed 0 is shown in the table; seeds 1, 2 exist in the raw file |
| (c) V4 seed 0 gt=cap | pred=cap | 15 | 15 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`cap`; column `count` |  |
| (c) V4 seed 0 gt=cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`label`; column `count` |  |
| (c) V4 seed 0 gt=cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`not-crumbled`; column `count` |  |
| (c) V4 seed 0 gt=cap | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`no-cap`; column `count` |  |
| (c) V4 seed 0 gt=cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`crumbled`; column `count` |  |
| (c) V4 seed 0 gt=cap | pred=ESC | 1 | 1 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`cap`, pred_class=`MISSED`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`cap`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=label | 26 | 26 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`label`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`not-crumbled`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`no-cap`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`crumbled`; column `count` |  |
| (c) V4 seed 0 gt=label | pred=ESC | 4 | 4 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`label`, pred_class=`MISSED`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`cap`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`label`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=not-crumbled | 8 | 8 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`no-cap`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=crumbled | 2 | 2 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`crumbled`; column `count` |  |
| (c) V4 seed 0 gt=not-crumbled | pred=ESC | 8 | 8 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`not-crumbled`, pred_class=`MISSED`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`cap`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`label`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`not-crumbled`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=no-cap | 14 | 15 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`no-cap`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`crumbled`; column `count` |  |
| (c) V4 seed 0 gt=no-cap | pred=ESC | 1 | 0 |  |  | **NO** | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`no-cap`, pred_class=`MISSED`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`cap`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=label | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`label`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=not-crumbled | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`not-crumbled`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=no-cap | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`no-cap`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=crumbled | 13 | 13 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`crumbled`; column `count` |  |
| (c) V4 seed 0 gt=crumbled | pred=ESC | 0 | 0 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | row run=`B_V4_Extreme_RCNN_K10`, seed=0, gt_class=`crumbled`, pred_class=`MISSED`; column `count` |  |
| (c) V4 seed 0 | defect escapes | see table | 0 of 28 |  |  | info | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv | run=`B_V4_Extreme_RCNN_K10`, seed=0, gt in no-cap/crumbled, pred=MISSED | only seed 0 is shown in the table; seeds 1, 2 exist in the raw file |

## T13: speed and cost

| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |
|---|---|---|---|---|---|---|---|---|---|
| YOLOv10s | params M | 8.07 | 8.07 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv10s`, column `Params (M)` |  |
| YOLOv10s | mean lat ms | 14.3 | 14.3 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv10s`, column `Latency mean (ms)` |  |
| YOLOv10s | p95 lat ms | 19.3 | 19.3 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv10s`, column `Latency p95 (ms)` |  |
| YOLOv10s | FPS | 69.9 | 69.9 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv10s`, column `FPS` |  |
| YOLOv10s | train min | 14.7 | 14.7 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv10s`, column `Train time (min)` |  |
| YOLO11s | params M | 9.43 | 9.43 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLO11s`, column `Params (M)` |  |
| YOLO11s | mean lat ms | 15.0 | 15.0 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLO11s`, column `Latency mean (ms)` |  |
| YOLO11s | p95 lat ms | 15.5 | 15.5 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLO11s`, column `Latency p95 (ms)` |  |
| YOLO11s | FPS | 66.7 | 66.7 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLO11s`, column `FPS` |  |
| YOLO11s | train min | 11.4 | 11.4 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLO11s`, column `Train time (min)` |  |
| YOLOv9s | params M | 7.29 | 7.29 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv9s`, column `Params (M)` |  |
| YOLOv9s | mean lat ms | 22.7 | 22.7 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv9s`, column `Latency mean (ms)` |  |
| YOLOv9s | p95 lat ms | 23.4 | 23.4 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv9s`, column `Latency p95 (ms)` |  |
| YOLOv9s | FPS | 44.1 | 44.1 |  |  | match | Output_Result/yolo_models_comparison.zip > speed.csv | row `YOLOv9s`, column `FPS` |  |
| YOLOv9s | train min | 14.7 | 14.7 |  |  | match | Output_Result/yolo_models_comparison.zip > final_comparison.csv | row `YOLOv9s`, column `Train time (min)` |  |
| Full-Data FRCNN | params M | 43.28 | 43.28 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`A_full_data`, column `trainable_params_M` |  |
| Full-Data FRCNN | mean lat ms | 42.5 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | p95 lat ms | 48.2 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | FPS | 23.5 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Full-Data FRCNN | train min | 19.8 | 19.8 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`A_full_data`, column `train_minutes` |  |
| Meta R-CNN | params M | 41.85 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | Output_Result/meta-RCNN.zip > training_summary.csv | - | no parameter count in the Meta R-CNN output |
| Meta R-CNN | mean lat ms | 58.3 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | p95 lat ms | 64.1 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | FPS | 17.2 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Meta R-CNN | train min | 45.8 | 45.8 |  |  | match | Output_Result/meta-RCNN.zip > training_summary.csv | column `total_wall_sec` / 60 |  |
| Extreme R-CNN | params M | 48.63 | 48.63 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V4_Extreme_RCNN_K10`, column `trainable_params_M` |  |
| Extreme R-CNN | mean lat ms | 46.8 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | p95 lat ms | 52.4 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | FPS | 21.4 | NOT AVAILABLE |  |  | **NOT AVAILABLE** | - | - | no latency/FPS measurement in any raw output |
| Extreme R-CNN | train min | 12.3 | 12.3 |  |  | match | Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv | row run=`B_V4_Extreme_RCNN_K10`, column `train_minutes` |  |
