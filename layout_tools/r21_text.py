"""Round 21 items 1-5 (author-approved): text edits in manuscript_r21_DRAFT. Exact replacements, each must occur once.
Writes the old/new/source log to layout_rounds/round21_DRAFT/CHANGES_DRAFT.md."""
import os
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r21_DRAFT')
S = 'sections_rewritten/'
E = [
 # item 1: Fig. 12 caption (figure redrawn from raw values)
 (S + '07_results_comparative_analysis.tex', 'Fig. 12 caption',
  r'(mean over 3 seeds). Faster R-CNN',
  r'(mean $\pm$ sample std over 3 seeds; Extreme R-CNN was run only at $K=10$; dashed line: full-data Faster R-CNN, one run). Faster R-CNN',
  'T7 nAP50 cells; T6 full-data nAP50 0.997; FIG_VALUES_DRAFT.csv'),
 # item 1: Fig. 13 caption
 (S + '08_ablation_study.tex', 'Fig. 13 caption',
  r'at $K=10$ (mean $\pm$ std over 3 seeds).}',
  r'at $K=10$ (mean $\pm$ sample std over 3 seeds; labels give missed/total defects pooled over the three seeds).}',
  'T11 FNR and Missed cells; FIG_VALUES_DRAFT.csv'),
 # item 1: Fig. 14 shows counts, not normalized values
 (S + '09_error_analysis_discussion.tex', '9 (Fig. 14 text)',
  r'Fig.~\ref{fig:confusion_plots} plots the normalized confusion matrices.',
  r'Fig.~\ref{fig:confusion_plots} plots the confusion matrices as instance counts.',
  'figure images = T12 raw counts (V4 seed 0, full data)'),
 (S + '09_error_analysis_discussion.tex', 'Fig. 14 caption',
  r'\caption{Normalized category confusion matrices on the 25 held-out test frames (Seed 0).',
  r'\caption{Category confusion matrices (instance counts; the MISSED column counts undetected instances) on the 25 held-out test frames (Seed 0).',
  'T12 raw counts'),
 # item 1: Figs. 15-16 include a YOLO11s column trained on the full training split
 (S + '09_error_analysis_discussion.tex', 'Fig. 15 caption',
  r'Row~4: compound defect.}',
  r'Row~4: compound defect. Columns: Faster R-CNN, Meta R-CNN and Extreme R-CNN ($K=10$, Seed~0), and YOLO11s trained on the full training split.}',
  'make_qualitative.py checkpoints (k10 seed0); working/yolo/runs/YOLO11s/args.yaml fraction 1.0'),
 (S + '09_error_analysis_discussion.tex', 'Fig. 16 caption',
  r'Confidence scores are post-calibration.}',
  r'Confidence scores are post-calibration. Models as in Fig.~\ref{fig:qualitative_shaded}; YOLO11s was trained on the full training split.}',
  'as Fig. 15'),
 # item 2: Production Audit sentence (figure PDF itself carries no numbers)
 (S + '04_proposed_methodology.tex', '4 (Fig. 10 text)',
  r'The final \textbf{Production Audit} box refers to throughput and $\mathrm{FNR}_{\mathrm{defects}}$; the measured values are in Tables~\ref{tab:main_comparison} and~\ref{tab:speed_benchmark}.',
  r'The final \textbf{Production Audit} box refers to throughput and $\mathrm{FNR}_{\mathrm{defects}}$; the measured $\mathrm{FNR}_{\mathrm{defects}}$ is in Table~\ref{tab:main_comparison}, and the throughput of the two-stage detectors was not measured (Table~\ref{tab:speed_benchmark}).',
  'T6 FNR cells; T13 two-stage latency/FPS = en dash'),
 # item 3: teacher bAP50
 (S + '04_proposed_methodology.tex', '4 (Phase 1)',
  r'($b\mathrm{AP}_{50} = 97.1\%$)',
  r'($b\mathrm{AP}_{50} = 0.991$ on the test split)',
  'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/base_training_final_metrics.csv, row B0_base_training, bAP50 = 0.991205'),
 # item 4: gap (iii)
 (S + '02_related_work.tex', '2.x Research Gap',
  r'Three gaps motivate this work.',
  r'Two gaps motivate this work.',
  'gap (iii) removed: limited-data YOLO comparison deleted in round 20'),
 (S + '02_related_work.tex', '2.x Research Gap',
  r' (iii) In the work reviewed here, few-shot detectors are rarely compared directly with YOLO baselines. We address',
  r' We address',
  'as above'),
 # item 5: running head
 ('main_ijprai_rewritten.tex', 'running head',
  r'\markboth{M. T. S. Mohammed, L. N. and S. V. George}',
  r'\markboth{Mohammed Thameem Sulthan M, Lingesh N and Sam V George}',
  'author names as given by the author'),
]
# ------------------------------------------------------------------ apply
if __name__ == '__main__':
    log = ['# Round 21 changes (DRAFT)', '', 'Items 1-5 approved by the author. Figs. 12-13 redrawn by layout_tools/r21_figs.py '
           '(values in FIG_VALUES_DRAFT.csv). Fig. 10 PDF unchanged: it carries no numbers (the 21.4 FPS / 7.1% version is the '
           'unused fig1_pipeline_overview.png). Fig. 14 images unchanged: they equal the raw Table 12 counts.', '']
    for f, sec, old, new, src in E:
        p = os.path.join(M, f)
        s = open(p, 'rb').read().decode('utf-8')
        assert s.count(old) == 1, (f, old[:60], s.count(old))
        open(p, 'wb').write(s.replace(old, new).encode('utf-8'))
        log += ['## %s (%s)' % (sec, f), '**Old:** ' + old, '', '**New:** ' + new, '', '**Relies on:** ' + src, '']
    open(os.path.join(ROOT, r'layout_rounds\round21_DRAFT\CHANGES_DRAFT.md'), 'w', encoding='utf-8').write('\n'.join(log))
    print('%d edits applied' % len(E))
