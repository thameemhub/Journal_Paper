# Round 21 changes (DRAFT)

Items 1-5 approved by the author. Figs. 12-13 redrawn by layout_tools/r21_figs.py (values in FIG_VALUES_DRAFT.csv). Fig. 10 PDF unchanged: it carries no numbers (the 21.4 FPS / 7.1% version is the unused fig1_pipeline_overview.png). Fig. 14 images unchanged: they equal the raw Table 12 counts.

## Fig. 12 caption (sections_rewritten/07_results_comparative_analysis.tex)
**Old:** (mean over 3 seeds). Faster R-CNN

**New:** (mean $\pm$ sample std over 3 seeds; Extreme R-CNN was run only at $K=10$; dashed line: full-data Faster R-CNN, one run). Faster R-CNN

**Relies on:** T7 nAP50 cells; T6 full-data nAP50 0.997; FIG_VALUES_DRAFT.csv

## Fig. 13 caption (sections_rewritten/08_ablation_study.tex)
**Old:** at $K=10$ (mean $\pm$ std over 3 seeds).}

**New:** at $K=10$ (mean $\pm$ sample std over 3 seeds; labels give missed/total defects pooled over the three seeds).}

**Relies on:** T11 FNR and Missed cells; FIG_VALUES_DRAFT.csv

## 9 (Fig. 14 text) (sections_rewritten/09_error_analysis_discussion.tex)
**Old:** Fig.~\ref{fig:confusion_plots} plots the normalized confusion matrices.

**New:** Fig.~\ref{fig:confusion_plots} plots the confusion matrices as instance counts.

**Relies on:** figure images = T12 raw counts (V4 seed 0, full data)

## Fig. 14 caption (sections_rewritten/09_error_analysis_discussion.tex)
**Old:** \caption{Normalized category confusion matrices on the 25 held-out test frames (Seed 0).

**New:** \caption{Category confusion matrices (instance counts; the MISSED column counts undetected instances) on the 25 held-out test frames (Seed 0).

**Relies on:** T12 raw counts

## Fig. 15 caption (sections_rewritten/09_error_analysis_discussion.tex)
**Old:** Row~4: compound defect.}

**New:** Row~4: compound defect. Columns: Faster R-CNN, Meta R-CNN and Extreme R-CNN ($K=10$, Seed~0), and YOLO11s trained on the full training split.}

**Relies on:** make_qualitative.py checkpoints (k10 seed0); working/yolo/runs/YOLO11s/args.yaml fraction 1.0

## Fig. 16 caption (sections_rewritten/09_error_analysis_discussion.tex)
**Old:** Confidence scores are post-calibration.}

**New:** Confidence scores are post-calibration. Models as in Fig.~\ref{fig:qualitative_shaded}; YOLO11s was trained on the full training split.}

**Relies on:** as Fig. 15

## 4 (Fig. 10 text) (sections_rewritten/04_proposed_methodology.tex)
**Old:** The final \textbf{Production Audit} box refers to throughput and $\mathrm{FNR}_{\mathrm{defects}}$; the measured values are in Tables~\ref{tab:main_comparison} and~\ref{tab:speed_benchmark}.

**New:** The final \textbf{Production Audit} box refers to throughput and $\mathrm{FNR}_{\mathrm{defects}}$; the measured $\mathrm{FNR}_{\mathrm{defects}}$ is in Table~\ref{tab:main_comparison}, and the throughput of the two-stage detectors was not measured (Table~\ref{tab:speed_benchmark}).

**Relies on:** T6 FNR cells; T13 two-stage latency/FPS = en dash

## 4 (Phase 1) (sections_rewritten/04_proposed_methodology.tex)
**Old:** ($b\mathrm{AP}_{50} = 97.1\%$)

**New:** ($b\mathrm{AP}_{50} = 0.991$ on the test split)

**Relies on:** Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/base_training_final_metrics.csv, row B0_base_training, bAP50 = 0.991205

## 2.x Research Gap (sections_rewritten/02_related_work.tex)
**Old:** Three gaps motivate this work.

**New:** Two gaps motivate this work.

**Relies on:** gap (iii) removed: limited-data YOLO comparison deleted in round 20

## 2.x Research Gap (sections_rewritten/02_related_work.tex)
**Old:**  (iii) In the work reviewed here, few-shot detectors are rarely compared directly with YOLO baselines. We address

**New:**  We address

**Relies on:** as above

## running head (main_ijprai_rewritten.tex)
**Old:** \markboth{M. T. S. Mohammed, L. N. and S. V. George}

**New:** \markboth{Mohammed Thameem Sulthan M, Lingesh N and Sam V George}

**Relies on:** author names as given by the author
