# Table 11 provenance (report only, DRAFT 2026-11-15)

Table: `tab:ablation_matrix` in `manuscript_r17_DRAFT/sections_rewritten/08_ablation_study.tex` (lines 32-36).
Raw source: `Output_Result/proposed_Model_Extreme_RCNN.zip` -> `outputs/fewshot_final_metrics.csv` (one row per variant and seed; the same file is inside the nested `bottle_defect_results.zip`, byte-identical). The zip's own `outputs/fewshot_final_metrics_summary.csv` (written by the same run) was used only as a cross-check of the means.
Statistics: mean and sample standard deviation (n-1) over all seeds present in the raw file. No seed dropped.

## Findings (read first)

- Raw per-seed outputs exist for all five variants, 3 seeds each (0, 1, 2). None is NOT AVAILABLE. The zip's summary CSV gives the same means.
- 17 of the 20 mean ± std cells in Table 11 do not match the raw file. Only V0, V1 and V2 FNR_def and all Params match.
- The table's bold row (V4 best everywhere) is not supported by the raw file. Raw nAP50: V0 0.887 ± 0.021 is higher than V4 0.882 ± 0.096; raw mAP50: V0 0.946 is higher than V4 0.933; raw bAP50: V0 0.986 is the highest. V4 has the lowest raw FNR_def (0.119 ± 0.109, i.e. 0/28, 6/28 and 4/28 per seed), with a large spread.
- The V0 base value 0.986 (raw) vs 0.952 (table) is the change already recorded in the project's AUDIT.md as calibration.
- Seed 0 of V4 misses 0 of 28 defects (FNR 0.0%), not 1 of 28 (3.6%) as the text says (Sections 7, 8, 12 and the Fig. 15 caption).
- 31 sentences quote Table 11 numbers (list at the end). Many of the same numbers are also in Table 6 (main comparison, out of scope here), so changing Table 11 alone would leave Table 6 and these sentences inconsistent. This needs your decision before Step 2.
- Pages marked "?" could not be located automatically: 04:320 "The baseline misses 17.9%..." is in the Fig. 10 caption on p. 22; 07:83 is on p. 30; 07:115 (Meta R-CNN 82.6%) is on p. 31.

## V0 (`B_V0_TFA_cos_K10`), seeds present: 0, 1, 2

| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |
|---|---|---|---|---|---|---|
| nAP50 | L2: s0 = 0.911043; L7: s1 = 0.875878; L12: s2 = 0.873630 | 0.886851 | 0.020982 | 0.887 ± 0.021 | 0.842 ± 0.021 | **NO** |
| bAP50 | L2: s0 = 0.986769; L7: s1 = 0.985239; L12: s2 = 0.985687 | 0.985898 | 0.000787 | 0.986 ± 0.001 | 0.952 ± 0.008 | **NO** |
| mAP50 | L2: s0 = 0.956479; L7: s1 = 0.941495; L12: s2 = 0.940864 | 0.946279 | 0.008839 | 0.946 ± 0.009 | 0.908 ± 0.012 | **NO** |
| FNR_def | L2: s0 = 0.178571; L7: s1 = 0.178571; L12: s2 = 0.178571 | 0.178571 | 0.000000 | 0.179 ± 0.000 | 0.179 ± 0.000 | yes |
| Params | L2: s0 = 30744; L7: s1 = 30744; L12: s2 = 30744 | | | 0.03 M | 0.03 M | yes |

FNR_defects as counts (missed defects out of 28 per seed): seed 0: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356]; seed 1: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356]; seed 2: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356].
Pooled over seeds: 15/84 = 0.179, Wilson 95% CI [0.111, 0.274]. Caution: the seeds re-test the same 28 defects, so the pooled count is not 84 independent trials; the per-seed intervals are the conservative ones.

## V1 (`B_V1_SS_K10`), seeds present: 0, 1, 2

| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |
|---|---|---|---|---|---|---|
| nAP50 | L3: s0 = 0.884106; L8: s1 = 0.855887; L13: s2 = 0.866784 | 0.868926 | 0.014231 | 0.869 ± 0.014 | 0.826 ± 0.018 | **NO** |
| bAP50 | L3: s0 = 0.952611; L8: s1 = 0.978506; L13: s2 = 0.953539 | 0.961552 | 0.014690 | 0.962 ± 0.015 | 0.935 ± 0.015 | **NO** |
| mAP50 | L3: s0 = 0.925209; L8: s1 = 0.929458; L13: s2 = 0.918837 | 0.924501 | 0.005346 | 0.925 ± 0.005 | 0.891 ± 0.011 | **NO** |
| FNR_def | L3: s0 = 0.142857; L8: s1 = 0.178571; L13: s2 = 0.178571 | 0.166667 | 0.020620 | 0.167 ± 0.021 | 0.167 ± 0.021 | yes |
| Params | L3: s0 = 30744; L8: s1 = 30744; L13: s2 = 30744 | | | 0.03 M | 0.03 M | yes |

FNR_defects as counts (missed defects out of 28 per seed): seed 0: 4/28 = 0.143, Wilson 95% CI [0.057, 0.315]; seed 1: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356]; seed 2: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356].
Pooled over seeds: 14/84 = 0.167, Wilson 95% CI [0.102, 0.261]. Caution: the seeds re-test the same 28 defects, so the pooled count is not 84 independent trials; the per-seed intervals are the conservative ones.

## V2 (`B_V2_SS_unfrozen_K10`), seeds present: 0, 1, 2

| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |
|---|---|---|---|---|---|---|
| nAP50 | L4: s0 = 0.808668; L9: s1 = 0.809406; L14: s2 = 0.837042 | 0.818372 | 0.016173 | 0.818 ± 0.016 | 0.784 ± 0.022 | **NO** |
| bAP50 | L4: s0 = 0.965106; L9: s1 = 0.975603; L14: s2 = 0.941034 | 0.960581 | 0.017724 | 0.961 ± 0.018 | 0.928 ± 0.018 | **NO** |
| mAP50 | L4: s0 = 0.902531; L9: s1 = 0.909125; L14: s2 = 0.899437 | 0.903698 | 0.004948 | 0.904 ± 0.005 | 0.870 ± 0.014 | **NO** |
| FNR_def | L4: s0 = 0.178571; L9: s1 = 0.214286; L14: s2 = 0.142857 | 0.178571 | 0.035714 | 0.179 ± 0.036 | 0.179 ± 0.036 | yes |
| Params | L4: s0 = 48629031; L9: s1 = 48629031; L14: s2 = 48629031 | | | 48.63 M | 48.63 M | yes |

FNR_defects as counts (missed defects out of 28 per seed): seed 0: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356]; seed 1: 6/28 = 0.214, Wilson 95% CI [0.102, 0.395]; seed 2: 4/28 = 0.143, Wilson 95% CI [0.057, 0.315].
Pooled over seeds: 15/84 = 0.179, Wilson 95% CI [0.111, 0.274]. Caution: the seeds re-test the same 28 defects, so the pooled count is not 84 independent trials; the per-seed intervals are the conservative ones.

## V3 (`B_V3_SS_KD_K10`), seeds present: 0, 1, 2

| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |
|---|---|---|---|---|---|---|
| nAP50 | L5: s0 = 0.812501; L10: s1 = 0.810193; L15: s2 = 0.834829 | 0.819174 | 0.013606 | 0.819 ± 0.014 | 0.812 ± 0.016 | **NO** |
| bAP50 | L5: s0 = 0.962135; L10: s1 = 0.977539; L15: s2 = 0.941579 | 0.960418 | 0.018042 | 0.960 ± 0.018 | 0.958 ± 0.014 | **NO** |
| mAP50 | L5: s0 = 0.902281; L10: s1 = 0.910601; L15: s2 = 0.898879 | 0.903920 | 0.006030 | 0.904 ± 0.006 | 0.900 ± 0.012 | **NO** |
| FNR_def | L5: s0 = 0.178571; L10: s1 = 0.214286; L15: s2 = 0.142857 | 0.178571 | 0.035714 | 0.179 ± 0.036 | 0.143 ± 0.036 | **NO** |
| Params | L5: s0 = 48629031; L10: s1 = 48629031; L15: s2 = 48629031 | | | 48.63 M | 48.63 M | yes |

FNR_defects as counts (missed defects out of 28 per seed): seed 0: 5/28 = 0.179, Wilson 95% CI [0.079, 0.356]; seed 1: 6/28 = 0.214, Wilson 95% CI [0.102, 0.395]; seed 2: 4/28 = 0.143, Wilson 95% CI [0.057, 0.315].
Pooled over seeds: 15/84 = 0.179, Wilson 95% CI [0.111, 0.274]. Caution: the seeds re-test the same 28 defects, so the pooled count is not 84 independent trials; the per-seed intervals are the conservative ones.

## V4 (`B_V4_Extreme_RCNN_K10`), seeds present: 0, 1, 2

| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |
|---|---|---|---|---|---|---|
| nAP50 | L6: s0 = 0.991673; L11: s1 = 0.810696; L16: s2 = 0.844139 | 0.882169 | 0.096296 | 0.882 ± 0.096 | 0.924 ± 0.024 | **NO** |
| bAP50 | L6: s0 = 0.983740; L11: s1 = 0.974709; L16: s2 = 0.942734 | 0.967061 | 0.021546 | 0.967 ± 0.022 | 0.971 ± 0.015 | **NO** |
| mAP50 | L6: s0 = 0.986913; L11: s1 = 0.909104; L16: s2 = 0.903296 | 0.933104 | 0.046690 | 0.933 ± 0.047 | 0.951 ± 0.015 | **NO** |
| FNR_def | L6: s0 = 0.000000; L11: s1 = 0.214286; L16: s2 = 0.142857 | 0.119048 | 0.109109 | 0.119 ± 0.109 | 0.071 ± 0.036 | **NO** |
| Params | L6: s0 = 48629031; L11: s1 = 48629031; L16: s2 = 48629031 | | | 48.63 M | 48.63 M | yes |

FNR_defects as counts (missed defects out of 28 per seed): seed 0: 0/28 = 0.000, Wilson 95% CI [0.000, 0.121]; seed 1: 6/28 = 0.214, Wilson 95% CI [0.102, 0.395]; seed 2: 4/28 = 0.143, Wilson 95% CI [0.057, 0.315].
Pooled over seeds: 10/84 = 0.119, Wilson 95% CI [0.066, 0.205]. Caution: the seeds re-test the same 28 defects, so the pooled count is not 84 independent trials; the per-seed intervals are the conservative ones.

## Summary of mismatches (raw vs Table 11 now)

17 of 20 mean ± std cells differ:

| Variant | Metric | Raw (3 d.p.) | Table 11 now |
|---|---|---|---|
| V0 | nAP50 | 0.887 ± 0.021 | 0.842 ± 0.021 |
| V0 | bAP50 | 0.986 ± 0.001 | 0.952 ± 0.008 |
| V0 | mAP50 | 0.946 ± 0.009 | 0.908 ± 0.012 |
| V1 | nAP50 | 0.869 ± 0.014 | 0.826 ± 0.018 |
| V1 | bAP50 | 0.962 ± 0.015 | 0.935 ± 0.015 |
| V1 | mAP50 | 0.925 ± 0.005 | 0.891 ± 0.011 |
| V2 | nAP50 | 0.818 ± 0.016 | 0.784 ± 0.022 |
| V2 | bAP50 | 0.961 ± 0.018 | 0.928 ± 0.018 |
| V2 | mAP50 | 0.904 ± 0.005 | 0.870 ± 0.014 |
| V3 | nAP50 | 0.819 ± 0.014 | 0.812 ± 0.016 |
| V3 | bAP50 | 0.960 ± 0.018 | 0.958 ± 0.014 |
| V3 | mAP50 | 0.904 ± 0.006 | 0.900 ± 0.012 |
| V3 | FNR_def | 0.179 ± 0.036 | 0.143 ± 0.036 |
| V4 | nAP50 | 0.882 ± 0.096 | 0.924 ± 0.024 |
| V4 | bAP50 | 0.967 ± 0.022 | 0.971 ± 0.015 |
| V4 | mAP50 | 0.933 ± 0.047 | 0.951 ± 0.015 |
| V4 | FNR_def | 0.119 ± 0.109 | 0.071 ± 0.036 |

## Sentences that quote Table 11 numbers (or values derived from them)

Searched: all body sections. Numbers: the table means in percent (7.1, 14.3, 16.7, 17.9, 78.4, 81.2, 82.6, 84.2, 87.0, 89.1, 90.0, 90.8, 92.4, 92.8, 93.5, 95.1, 95.2, 95.8, 97.1); the table standard deviations (0.8, 1.1, 1.2, 1.4, 1.5, 1.6, 1.8, 2.1, 2.2, 2.4, 3.6) only when written after \pm; and 48.63, 30,744, the differences 11.2 and 4.2, the V4 crumbled AP 93.4. Several of these numbers also appear in Table 6 (main comparison, out of scope); such sentences are marked "also Table 6".
Page = page in the current pdfLaTeX PDF (48 pages).

| Section file:line | Page | Sentence | Numbers |
|---|---|---|---|
| 03_problem_formulation.t:37 | 7 | Because the unadapted baseline yields $17.9\%$ escapes, execution transitions to few-shot adaptation with balanced support pooling, multi-scale hint distillation, and metric margin separation, driving final deployment under real-time line qualification. | 17.9 (also Table 6) |
| 04_proposed_methodology.:23 | 9 | This limitation is one possible explanation for the TFA baseline's defect-level false negative rate of $\mathrm{FNR}_{\mathrm{defects}} = 17.9\%$ at $K=10$ support instances (Section~\ref{sec:results_comparative_analysis}), which exceeds the required $10\%$ industrial safety threshold and motivates the adaptations below. | 17.9 |
| 04_proposed_methodology.:87 | 13 | In the ablation (Section~\ref{sec:ablation_study}), synthesis alone lowers the defect false negative rate by 1.2 percentage points ($17.9\% \to 16.7\%$) but also lowers $n\mathrm{AP}_{50}$ from $84.2\%$ to $82.6\%$; a possible cause is the domain gap created by removing the surrounding container context on black canvases. | 16.7, 17.9, 82.6, 84.2 |
| 04_proposed_methodology.:158 | 14 | In Stage~2, the TFA baseline ($V0$) and the sample synthesis variant ($V1$) freeze the backbone, FPN, RPN, and the feature-extraction heads (\texttt{cls\_head} and \texttt{reg\_head}), and update only the final predictor layers (\texttt{cls\_score} and \texttt{bbox\_pred}), $30,744$ parameters in total. | 30,744 |
| 04_proposed_methodology.:320 | 22 | \textbf{Phase~1} trains the ResNet-50-FPN~v2 architecture for 20 epochs to obtain the frozen \textbf{Teacher $\theta_{\mathrm{base}}$} ($b\mathrm{AP}_{50} = 97.1\%$). | 97.1 |
| 04_proposed_methodology.:320 | ? | The baseline misses $17.9\%$ of defects, so the process continues to panel~(b). | 17.9 |
| 04_proposed_methodology.:320 | 22 | The final \textbf{Production Audit} box reports 21.4~FPS throughput and $\mathrm{FNR}_{\mathrm{defects}} = 7.1\%$ from our offline measurements. | 7.1 |
| 06_implementation_detail:43 | 28 | The full-data detector has 43.28 million parameters in total and the decoupled-head base model 57.16 million; unfrozen few-shot adaptation trains 48.63 million parameters, and the linear predictor-only baselines train 30,744. | 48.63, 30,744 |
| 07_results_comparative_a:40 | 29 | Among the few-shot and limited-data methods in Table~\ref{tab:main_comparison}, Extreme R-CNN has the highest novel mean Average Precision ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$) and total mean Average Precision ($\mathrm{mAP}_{50} = 95.1\% \pm 1.5\%$). | ±1.5, ±2.4, 92.4, 95.1 (also Table 6) |
| 07_results_comparative_a:40 | 29 | The corresponding $n\mathrm{AP}_{50}$ values are $67.2\% \pm 1.9\%$ for Faster R-CNN with linear fine-tuning, $84.2\% \pm 2.1\%$ for the frozen TFA cosine-head baseline, $79.4\% \pm 2.5\%$ for episodic Meta R-CNN, and $74.8\%$--$77.2\%$ for the single-stage YOLO models. | ±2.1, 84.2 (also Table 6) |
| 07_results_comparative_a:42 | 29 | From a manufacturing perspective, Extreme R-CNN also has the lowest $\mathrm{FNR}_{\mathrm{defects}}$ of these methods ($7.1\% \pm 3.6\%$). | ±3.6, 7.1 (also Table 6) |
| 07_results_comparative_a:42 | 29 | The single-stage YOLO baselines miss between $14.3\%$ and $17.9\%$ of defects, and the TFA cosine baseline misses $17.9\% \pm 0.0\%$. | 14.3, 17.9 (also Table 6) |
| 07_results_comparative_a:79 | 30 | Faster R-CNN with linear fine-tuning plateaus and loses base accuracy beyond $K=5$; Extreme R-CNN reaches $92.4\%$ at $K=10$ while retaining base accuracy.} | 92.4 (also Table 6) |
| 07_results_comparative_a:83 | ? | In contrast, Extreme R-CNN at $K=10$ attains $92.4\%$ novel $\mathrm{mAP}_{50}$ while maintaining $97.1\%$ base accuracy ($b\mathrm{AP}_{50}$). | 92.4, 97.1 (also Table 6) |
| 07_results_comparative_a:115 | 31 | \item \textbf{Balanced Novel Defect Localization:} Among the few-shot and YOLO models, Extreme R-CNN performs best on both structural wall collapses ($\mathrm{AP}_{50} = 93.4\% \pm 1.8\%$) and missing closures ($\mathrm{AP}_{50} = 91.4\% \pm 3.1\%$). | ±1.8, 93.4 (also Table 6) |
| 07_results_comparative_a:115 | ? | YOLO11s reaches $74.2\%$ on \textit{no-cap} and $78.0\%$ on \textit{crumbled}, and Meta R-CNN $76.2\%$ and $82.6\%$. | 82.6 (also Table 6) |
| 08_ablation_study.tex:8 | 33 | The ResNet-50-FPN backbone and RPN stay frozen after Stage~1 base pre-training, and adaptation fine-tunes only the final linear classification and regression layers on the $K=10$ support set with the cosine classifier ($s=20.0$), updating $30,744$ parameters. | 30,744 |
| 08_ablation_study.tex:12 | 33 | In this unfrozen baseline, all backbone residual stages ($C_1$--$C_5$), FPN lateral layers, RPN heads, and decoupled RoI heads are set to trainable status alongside sample synthesis, but without hint distillation ($\lambda_d = 0$) and without triplet metric loss ($\lambda_t = 0$), optimizing the full $48.63$ million parameter network under low-shot supervision. | 48.63 |
| 08_ablation_study.tex:45 | 35 | Unconstrained backbone unfreezing ($V2$) triggers escape rate rebound to $17.9\%$; integrating hint distillation ($V3$) and Siamese triplet loss ($V4$) lowers defect escapes to $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0).} | ±3.6, 7.1, 17.9 |
| 08_ablation_study.tex:49 | 34 | In Fig.~\ref{fig:fnr_ablation}, the TFA baseline has a defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $17.9\%$. | 17.9 |
| 08_ablation_study.tex:49 | 34 | Sample synthesis lowers it slightly to $16.7\%$, but unconstrained backbone unfreezing brings it back to $17.9\%$. | 16.7, 17.9 |
| 08_ablation_study.tex:49 | 34 | Adding base-gated hint distillation lowers it to $14.3\%$, and the complete Extreme R-CNN reaches $7.1\% \pm 3.6\%$, with a minimum of $3.6\%$ on Seed~0. | ±3.6, 7.1, 14.3 |
| 08_ablation_study.tex:54 | 35 | Adding sample synthesis to a frozen predictor lowers the defect escape rate from $17.9\%$ to $16.7\%$, but lowers $n\mathrm{AP}_{50}$ from $84.2\%$ to $82.6\%$. | 16.7, 17.9, 82.6, 84.2 |
| 08_ablation_study.tex:57 | 35 | Unfreezing 48.63 million backbone parameters without distillation lowers performance: $n\mathrm{AP}_{50}$ drops by $4.2$ percentage points (from $82.6\%$ to $78.4\%$), and closure defect detection declines. | 4.2, 48.63, 78.4, 82.6 |
| 08_ablation_study.tex:60 | 36 | $b\mathrm{AP}_{50}$ rises to $95.8\%$, $n\mathrm{AP}_{50}$ to $81.2\%$, and the defect false negative rate falls from $17.9\%$ to $14.3\%$. | 14.3, 17.9, 81.2, 95.8 |
| 08_ablation_study.tex:63 | 36 | Novel category $\mathrm{mAP}_{50}$ improves by $11.2$ percentage points, rising from $81.2\%$ to $92.4\%$. | 11.2, 81.2, 92.4 |
| 08_ablation_study.tex:63 | 36 | Most importantly, structural container collapse detection reaches its peak value of $93.4\% \pm 1.8\%$, and defect false negatives decrease to $7.1\% \pm 3.6\%$. | ±1.8, ±3.6, 7.1, 93.4 |
| 09_error_analysis_discus:68 | 36 | Note that $b\mathrm{AP}_{50} = 97.1\%$ measures bounding-box localization precision on base classes at IoU $\ge 0.50$, not a discrete instance recall rate. | 97.1 |
| 12_conclusion.tex:6 | 43 | On an industrial dataset with five categories, Extreme R-CNN reached an average defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0), a novel $n\mathrm{AP}_{50}$ of $92.4\% \pm 2.4\%$, and $93.4\% \pm 1.8\%$ AP on structural buckles. | ±1.8, ±2.4, ±3.6, 7.1, 92.4, 93.4 (also Table 6) |
| 12_conclusion.tex:6 | 43 | Base-component $b\mathrm{AP}_{50}$ stayed at $97.1\% \pm 1.5\%$, but discrete \textit{not-crumbled} instance recall was only $44.4\%$ on Seed~0 at the selected operating threshold. | ±1.5, 97.1 (also Table 6) |
| 12_conclusion.tex:8 | 43 | Ablations confirmed that while Siamese metric learning improves class separation, zero-padded synthesis on closures introduces subtle domain gaps that slightly reduce novel AP in isolation ($V0$: $84.2\%$ to $V1$: $82.6\%$), though the full pipeline ($V4$) overcomes this through distillation and triplet regularization. | 82.6, 84.2 (also Table 6) |
