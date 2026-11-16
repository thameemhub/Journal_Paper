# Round 20 changes (option A), DRAFT 2026-11-16

Copy: `manuscript_r20_DRAFT\` (from `manuscript_r19_DRAFT\`). Nothing else touched.

## Stage 1: Tables 6-13 regenerated from the raw files

Script: `layout_tools\r20_build_tables.py` (every value read from the raw CSVs; generated cells in `TABLE_VALUES_DRAFT.json`).
Layout: `figures\src\table_layout_DRAFT.tex` (copy of `layout_tools\table_layout_DRAFT.tex`), loaded after `tablestyleA.tex`; macros of Tables 1-5 unchanged. Tables 1-5 unchanged. All eight tables 322-357 pt wide (text block 360 pt), 0 overfull boxes.

Structural changes (rows and columns), with reason:

| Table | Change | Reason |
|---|---|---|
| 6 | Deleted rows YOLOv9s, YOLOv10s, YOLO11s ("Limited Data") and the "Data Regime" column | no limited-data YOLO run exists; the raw YOLO runs used the full training split |
| 6 | FNR of Faster R-CNN and Meta R-CNN now an en dash | no FNR in their raw outputs |
| 6 | Pooled missed/total and Wilson 95% intervals in the note | author's rule |
| 7 | Same rows; values from raw | - |
| 8 | Deleted row YOLO11s; table transposed (rows = categories, columns = methods) so that mean ± std fits 5 in; Faster R-CNN per-class cells en dash | no limited-data YOLO run; raw Faster R-CNN has no per-class AP |
| 9 | Values from raw; "best seed" bolding removed; per-seed missed counts and Wilson interval in the note | - |
| 10 | Metrics now those defined in the raw files (mAP@0.5, mAP@0.5:0.95 over the evaluated classes) instead of nAP50/nAP/bAP50; setting "no target training, 1 run" instead of "K=10 (Target)"; added test images and evaluated classes; deleted row "External Benchmark Mean" | raw external runs are zero-shot single runs; the mean was not in any raw file and averages different class sets |
| 11 | Module descriptions moved into the note (option b); added column "Missed" (summed over 3 seeds); Wilson intervals in the note | author's option (b) and rule |
| 12 | Counts from raw; panel (c) no-cap now 15 detected, 0 escaped (was 14 and 1); defect escapes 0/28 | raw `confusion_matrices.csv` |
| 13 | Latency, p95 and FPS of the three two-stage detectors and the Meta R-CNN parameter count now en dashes; YOLO rows kept (their values match `speed.csv`) and labelled "full training split" | no latency measurement in any raw output |

Deleted table rows (YOLO, limited data): Table 6 rows YOLOv9s / YOLOv10s / YOLO11s; Table 8 row YOLO11s.

## Stage 2: rewritten and deleted sentences

Script: `layout_tools\r20_rewrite_claims.py` (exact replacements; numbers copied from `TABLE_VALUES_DRAFT.json`). 40 edits.

### 1. Section Abstract (`main_ijprai_rewritten.tex`)

**Old:** On an industrial bottling dataset of 716 images in five component and defect categories, with ten support shots per class and three randomized seeds, Extreme R-CNN reaches a novel mean Average Precision ($n\mathrm{AP}_{50}$) of $92.4\% \pm 2.4\%$ and an average defect false negative rate of $7.1\% \pm 3.6\%$, while keeping base packaging accuracy at $97.1\% \pm 1.5\%$. Two limitations remain: zero-padded canvas synthesis creates a context domain gap that lowers small-closure precision when used alone, and multi-frame consensus voting at line speed would need hardware pipelining beyond sequential single-GPU throughput.

**New:** On an industrial bottling dataset of 716 images in five component and defect categories, with ten support shots per class and three randomized seeds, Extreme R-CNN reached a novel-class mean Average Precision ($n\mathrm{AP}_{50}$) of $0.882 \pm 0.096$, which is not higher than that of the TFA baseline ($0.887 \pm 0.021$), and its results varied strongly across seeds. Over the three seeds it missed 10 of 84 defect instances (defect false negative rate $0.119$, Wilson 95\% interval $[0.066, 0.205]$), against 15 of 84 for TFA ($[0.111, 0.274]$); the two intervals overlap, and with a test set of 25 images and 28 defect instances these data do not allow a firm conclusion. Applied without target training to four external datasets, the model reached $\mathrm{mAP}@0.5$ between $0.089$ and $0.456$, so transfer to these domains was weak. Zero-padded canvas synthesis used alone lowered $n\mathrm{AP}_{50}$ (from $0.887$ to $0.869$), and the inference latency of the two-stage detectors was not measured.

**Relies on:** T6/V4/nAP50, T6/V0/nAP50, T6/V4/FNR/missed, T6/V4/FNR/wilson, T6/V0/FNR/missed, T6/V0/FNR/wilson, T10/B/mAP50, T10/C/mAP50, T11/V0/nAP50, T11/V1/nAP50, T13

### 2. Section 1 (intro) (`01_introduction.tex`)

**Old:** We compare it with Meta R-CNN~\citep{yan2019meta}, TFA~\citep{wang2020frustratingly}, and recent YOLO detectors (YOLOv9~\citep{wang2024yolov9}, YOLOv10~\citep{wang2024yolov10}, and YOLO11~\citep{jocher2024yolo11}).

**New:** We compare it with Meta R-CNN~\citep{yan2019meta} and TFA~\citep{wang2020frustratingly}.

**Relies on:** YOLO rows deleted (Tables 6, 8)

### 3. Section 1 (contributions) (`01_introduction.tex`)

**Old:** We compare Extreme R-CNN ($K{=}10$) with two-stage transfer learning, episodic meta-learning, and limited-data YOLO baselines on this task.

**New:** We compare Extreme R-CNN ($K{=}10$) with two-stage transfer learning and episodic meta-learning baselines on this task.

**Relies on:** YOLO rows deleted (Tables 6, 8)

### 4. Section 1 (contributions) (`01_introduction.tex`)

**Old:** a cross-split leakage audit, inference latency, and deployment considerations

**New:** a cross-split leakage audit, parameter counts and training times, and deployment considerations

**Relies on:** T13 (no two-stage latency)

### 5. Section 4.8 (deployment link) (`04_proposed_methodology.tex`)

**Old:** (measured p95 of $52.4\,\mathrm{ms}$; Table~\ref{tab:speed_benchmark})

**New:** (the latency of the two-stage detectors was not measured; Table~\ref{tab:speed_benchmark})

**Relies on:** T13/V4 latency = not available

### 6. Section 4.8 (pipeline figure text) (`04_proposed_methodology.tex`)

**Old:** The final \textbf{Production Audit} box reports 21.4~FPS throughput and $\mathrm{FNR}_{\mathrm{defects}} = 7.1\%$ from our offline measurements.

**New:** The final \textbf{Production Audit} box refers to throughput and $\mathrm{FNR}_{\mathrm{defects}}$; the measured values are in Tables~\ref{tab:main_comparison} and~\ref{tab:speed_benchmark}.

**Relies on:** T6/V4/FNR_defects, T13/V4 FPS = not available

### 7. Section 4.8 (consensus) (`04_proposed_methodology.tex`)

**Old:** Single-frame inference meets the line cycle time at 21.4~FPS ($46.8\,\mathrm{ms} < 100\,\mathrm{ms}$), but running multi-frame consensus at 600~BPM requires hardware pipelining

**New:** The latency of single-frame inference was not measured, and running multi-frame consensus at 600~BPM may require hardware pipelining

**Relies on:** T13/V4 latency = not available

### 8. Section 7.1 (`07_results_comparative_analysis.tex`)

**Old:** We compare Extreme R-CNN with representative methods from three paradigms: (i) two-stage transfer learning via TFA \citep{wang2020frustratingly}, (ii) episodic meta-learning via Meta R-CNN \citep{yan2019meta}, and (iii) single-stage YOLO detectors \citep{jocher2024yolo11}.

**New:** We compare Extreme R-CNN with representative methods from two paradigms: (i) two-stage transfer learning via TFA \citep{wang2020frustratingly} and (ii) episodic meta-learning via Meta R-CNN \citep{yan2019meta}.

**Relies on:** YOLO rows deleted (Table 6)

### 9. Section 7.1 (`07_results_comparative_analysis.tex`)

**Old:** Among the few-shot and limited-data methods in Table~\ref{tab:main_comparison}, Extreme R-CNN has the highest novel mean Average Precision ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$) and total mean Average Precision ($\mathrm{mAP}_{50} = 95.1\% \pm 1.5\%$). The corresponding $n\mathrm{AP}_{50}$ values are $67.2\% \pm 1.9\%$ for Faster R-CNN with linear fine-tuning, $84.2\% \pm 2.1\%$ for the frozen TFA cosine-head baseline, $79.4\% \pm 2.5\%$ for episodic Meta R-CNN, and $74.8\%$--$77.2\%$ for the single-stage YOLO models. The full-data upper bound remains higher on both metrics.

**New:** In Table~\ref{tab:main_comparison}, the novel-class $n\mathrm{AP}_{50}$ of Extreme R-CNN ($0.882 \pm 0.096$) is not higher than that of the frozen TFA cosine-head baseline ($0.887 \pm 0.021$), and its standard deviation across seeds is much larger. Meta R-CNN reaches $0.832 \pm 0.025$ and Faster R-CNN with linear fine-tuning $0.695 \pm 0.017$. On $\mathrm{mAP}_{50}$, Extreme R-CNN ($0.933 \pm 0.047$) is below TFA ($0.946 \pm 0.009$). The full-data upper bound remains higher on both metrics.

**Relies on:** T6/V4/nAP50, T6/V0/nAP50, T6/meta/nAP50, T6/frcnn/nAP50, T6/V4/mAP50, T6/V0/mAP50

### 10. Section 7.1 (`07_results_comparative_analysis.tex`)

**Old:** From a manufacturing perspective, Extreme R-CNN also has the lowest $\mathrm{FNR}_{\mathrm{defects}}$ of these methods ($7.1\% \pm 3.6\%$). On Seed~0 it reaches $3.6\%$, missing a single defect out of 28 test instances. The single-stage YOLO baselines miss between $14.3\%$ and $17.9\%$ of defects, and the TFA cosine baseline misses $17.9\% \pm 0.0\%$.

**New:** Over the three seeds, Extreme R-CNN missed 10 of 84 defect instances ($\mathrm{FNR}_{\mathrm{defects}} = 0.119 \pm 0.109$; Wilson 95\% interval $[0.066, 0.205]$), and the TFA cosine baseline missed 15 of 84 ($0.179 \pm 0.000$; $[0.111, 0.274]$). We observed a lower average defect false negative rate for Extreme R-CNN, but the two intervals overlap, and with 28 defect instances per seed this does not allow a firm conclusion. Per seed, Extreme R-CNN missed 0, 6 and 4 of the 28 defects (Table~\ref{tab:per_seed_extreme}).

**Relies on:** T6/V4/FNR_defects, T6/V4/FNR/missed, T6/V4/FNR/wilson, T6/V0/FNR_defects, T6/V0/FNR/missed, T6/V0/FNR/wilson, T9/seed0..2/missed

### 11. Section 7.1 (`07_results_comparative_analysis.tex`)

**Old:** giving identical $5/28 = 17.86\%$ escape rates despite different continuous AP values. A possible explanation for the YOLO results is that single-stage anchor-dense architectures lack the decoupled RoI embedding stage on which metric learning acts, which may suppress proposals for subtle transparent closure anomalies under limited exemplar supervision.

**New:** giving identical $5/28$ escape rates despite different continuous AP values.

**Relies on:** T6/V0/FNR/missed; YOLO sentence deleted

### 12. Section 7.2 (Fig. 12 caption) (`07_results_comparative_analysis.tex`)

**Old:**  Faster R-CNN with linear fine-tuning plateaus and loses base accuracy beyond $K=5$; Extreme R-CNN reaches $92.4\%$ at $K=10$ while retaining base accuracy.}

**New:**  Faster R-CNN with linear fine-tuning plateaus and loses base accuracy beyond $K=5$.}

**Relies on:** T7/V4/K10/nAP50 (figure image not regenerated, see open items)

### 13. Section 7.2 (`07_results_comparative_analysis.tex`)

**Old:** At $K=1$, both Faster R-CNN ($39.7\%$) and Meta R-CNN ($45.4\%$) perform poorly and vary across seeds. From $K=1$ to 5, Meta R-CNN rises to $76.5\%$ and Faster R-CNN gains 25 percentage points. Beyond $K=5$, Faster R-CNN with a linear head plateaus, while its base-class accuracy falls from $78.5\%$ at $K=1$ to $58.6\%$ at $K=10$, possibly because the shared linear classifier is retrained on scarce novel exemplars without regularization. In contrast, Extreme R-CNN at $K=10$ attains $92.4\%$ novel $\mathrm{mAP}_{50}$ while maintaining $97.1\%$ base accuracy ($b\mathrm{AP}_{50}$). In this setting, cosine classification, feature hint distillation, and triplet metric separation together avoid the trade-off between novel plasticity and base retention.

**New:** At $K=1$, both Faster R-CNN ($0.397$) and Meta R-CNN ($0.454$) perform poorly and vary across seeds. From $K=1$ to 5, Meta R-CNN rises to $0.810$ and Faster R-CNN to $0.677$. Beyond $K=5$, Faster R-CNN with a linear head plateaus, while its base-class accuracy falls from $0.785$ at $K=1$ to $0.586$ at $K=10$, possibly because the shared linear classifier is retrained on scarce novel exemplars without regularization. Extreme R-CNN at $K=10$ reaches $0.882 \pm 0.096$ $n\mathrm{AP}_{50}$ and $0.967 \pm 0.022$ $b\mathrm{AP}_{50}$; raw runs at other $K$ are not available, so its trajectory across $K$ cannot be shown.

**Relies on:** T7/frcnn/K1/nAP50, T7/meta/K1/nAP50, T7/meta/K5/nAP50, T7/frcnn/K5/nAP50, T7/frcnn/K1/bAP50, T7/frcnn/K10/bAP50, T7/V4/K10/nAP50, T7/V4/K10/bAP50

### 14. Section 7.3 (`07_results_comparative_analysis.tex`)

**Old:** \item \textbf{Balanced Novel Defect Localization:} Among the few-shot and YOLO models, Extreme R-CNN performs best on both structural wall collapses ($\mathrm{AP}_{50} = 93.4\% \pm 1.8\%$) and missing closures ($\mathrm{AP}_{50} = 91.4\% \pm 3.1\%$). YOLO11s reaches $74.2\%$ on \textit{no-cap} and $78.0\%$ on \textit{crumbled}, and Meta R-CNN $76.2\%$ and $82.6\%$. The combination of instance synthesis and cosine triplet separation enables Extreme R-CNN to accurately isolate subtle closure anomalies.

**New:** \item \textbf{Novel Defect Localization:} Extreme R-CNN reaches $\mathrm{AP}_{50} = 0.943 \pm 0.035$ on structural wall collapses (\textit{crumbled}) and $0.821 \pm 0.159$ on missing closures (\textit{no-cap}); Meta R-CNN reaches $0.785 \pm 0.090$ and $0.880 \pm 0.069$. The \textit{no-cap} result of Extreme R-CNN varies strongly across seeds (Table~\ref{tab:per_seed_extreme}).

**Relies on:** T8/V4/crumbled, T8/V4/no-cap, T8/meta/crumbled, T8/meta/no-cap

### 15. Section 7.3 (`07_results_comparative_analysis.tex`)

**Old:** \item \textbf{High Base Category Protection:} Base components keep high AP in Extreme R-CNN ($97.8\%$ for \textit{cap}, $96.5\%$ for \textit{label}, and $97.0\%$ for \textit{not-crumbled}), which is consistent with hint distillation preserving the packaging components.

**New:** \item \textbf{Base Category Accuracy:} Base components keep high AP in Extreme R-CNN ($0.980$ for \textit{cap}, $0.961$ for \textit{label}, and $0.961$ for \textit{not-crumbled}); the TFA baseline without hint distillation has a similar $b\mathrm{AP}_{50}$ ($0.986 \pm 0.001$, Table~\ref{tab:main_comparison}), so these values do not isolate an effect of hint distillation.

**Relies on:** T8/V4/cap, T8/V4/label, T8/V4/not-crumbled, T6/V0/bAP50

### 16. Section 7.4 (`07_results_comparative_analysis.tex`)

**Old:** Results are similar across the three random support draws (Table~\ref{tab:per_seed_extreme}). On Seed~0, the model reaches $94.6\%$ $\mathrm{AP}_{50}$ on \textit{no-cap} and $95.4\%$ on \textit{crumbled}, with a $3.57\%$ (1/28 missed) defect escape rate. On Seed~1 and Seed~2, \textit{no-cap} AP is $88.4\%$ and $91.3\%$, and $n\mathrm{AP}_{50}$ stays above $90\%$ on all seeds. The tight standard deviation ($\sigma = 2.4\%$ on $n\mathrm{AP}_{50}$) confirms that Siamese metric regularization prevents extreme collapse on challenging exemplar samples.

**New:** Results vary strongly across the three random support draws (Table~\ref{tab:per_seed_extreme}). On Seed~0, the model reaches $1.000$ $\mathrm{AP}_{50}$ on \textit{no-cap} and $0.983$ on \textit{crumbled}, and misses none of the 28 defect instances. On Seed~1 and Seed~2, \textit{no-cap} $\mathrm{AP}_{50}$ is $0.697$ and $0.765$, $n\mathrm{AP}_{50}$ is $0.811$ and $0.844$, and 6 and 4 defects are missed. The standard deviation of $n\mathrm{AP}_{50}$ across seeds is $0.096$.

**Relies on:** T9/seed0/AP50_no-cap, T9/seed0/AP50_crumbled, T9/seed0/missed, T9/seed1..2/AP50_no-cap, T9/seed1..2/nAP50, T9/seed1..2/missed, T9/std/nAP50

### 17. Section 7.4 (`07_results_comparative_analysis.tex`)

**Old:** Across the three support seeds ($N=3$), the standard error of the mean ($\mathrm{SEM} = \sigma/\sqrt{N}$) is $0.014$ for $n\mathrm{AP}_{50}$, $0.009$ for $\mathrm{mAP}_{50}$, and $0.021$ for $\mathrm{FNR}_{\mathrm{defects}}$; the $95\%$ confidence interval for $n\mathrm{AP}_{50}$ is $[0.864, 0.984]$ (Student's $t$ with 2 degrees of freedom). Three draws give an empirical view of sampling variance, but formal hypothesis tests (such as paired $t$-tests or Wilcoxon signed-rank tests) have little power at this sample size, so we report per-seed outcomes rather than claiming statistical significance.

**New:** Three draws give an empirical view of sampling variance, but formal hypothesis tests (such as paired $t$-tests or Wilcoxon signed-rank tests) have little power at this sample size, so we report per-seed outcomes and Wilson intervals for the pooled defect false negative rate rather than claiming statistical significance.

**Relies on:** SEM/t-interval sentence deleted (computed from the old std); T9/pooled/wilson

### 18. Section 7.5 (`07_results_comparative_analysis.tex`)

**Old:** On the external benchmarks, it is evaluated under few-shot target adaptation ($K=10$, 3 seeds) on held-out test splits. The baselines (Faster R-CNN TFA, Meta R-CNN, and YOLO11s) were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), so we make no cross-dataset comparison with them. All evaluations use the standard MS~COCO definitions at IoU threshold $0.50$ ($n\mathrm{AP}_{50}$, $b\mathrm{AP}_{50}$) and averaged over IoU thresholds $[0.50:0.05:0.95]$ ($n\mathrm{AP}$).

**New:** On the external benchmarks, the model trained on the primary dataset is applied to each test split without any training, fine-tuning or weight update on the target data (one run, no seeds). The baselines (Faster R-CNN, TFA, and Meta R-CNN) were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), so we make no cross-dataset comparison with them. The external results are reported as $\mathrm{mAP}@0.5$ and $\mathrm{mAP}@0.5{:}0.95$ over the model classes annotated in each dataset, as defined in the raw evaluation files.

**Relies on:** T10 (setting: no target training, 1 run)

### 19. Section 7.5 (`07_results_comparative_analysis.tex`)

**Old:** With target-domain few-shot adaptation ($K=10$), the highest $n\mathrm{AP}_{50}$ values in Table~\ref{tab:cross_dataset_transfer} are on External Dataset C ($n\mathrm{AP}_{50} = 0.910$, $n\mathrm{AP} = 0.898$; an exploratory $N=4$ test split) and External Dataset A ($n\mathrm{AP}_{50} = 0.905$, $n\mathrm{AP} = 0.857$), followed by External Dataset B ($n\mathrm{AP}_{50} = 0.838$, $n\mathrm{AP} = 0.802$) and External Dataset D ($n\mathrm{AP}_{50} = 0.826$, $n\mathrm{AP} = 0.818$). Base-component $b\mathrm{AP}_{50}$ is $0.942$ on External Dataset A, $0.933$ on External Dataset C, $0.923$ on External Dataset D, and $0.881$ on External Dataset B. The means over the four external benchmarks are $0.870$ $n\mathrm{AP}_{50}$, $0.844$ $n\mathrm{AP}$, and $0.920$ $b\mathrm{AP}_{50}$.

**New:** Without target training, $\mathrm{mAP}@0.5$ in Table~\ref{tab:cross_dataset_transfer} is $0.456$ on External Dataset C (a 4-image test split), $0.426$ on External Dataset D, $0.423$ on External Dataset A, and $0.089$ on External Dataset B, against $0.933 \pm 0.047$ on the primary dataset. The detector trained on the primary line therefore does not transfer well to these external domains without adaptation; whether few-shot target adaptation would close this gap was not tested.

**Relies on:** T10/C/mAP50, T10/C/images, T10/D/mAP50, T10/A/mAP50, T10/B/mAP50, T10/primary/mAP50

### 20. Section 8.2 (Fig. 13 caption) (`08_ablation_study.tex`)

**Old:**  Unconstrained backbone unfreezing ($V2$) triggers escape rate rebound to $17.9\%$; integrating hint distillation ($V3$) and Siamese triplet loss ($V4$) lowers defect escapes to $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0).}

**New:** (deleted)

**Relies on:** T11/*/FNR (figure image not regenerated, see open items)

### 21. Section 8.2 (`08_ablation_study.tex`)

**Old:** In Fig.~\ref{fig:fnr_ablation}, the TFA baseline has a defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $17.9\%$. Sample synthesis lowers it slightly to $16.7\%$, but unconstrained backbone unfreezing brings it back to $17.9\%$. Adding base-gated hint distillation lowers it to $14.3\%$, and the complete Extreme R-CNN reaches $7.1\% \pm 3.6\%$, with a minimum of $3.6\%$ on Seed~0.

**New:** In Table~\ref{tab:ablation_matrix}, the TFA baseline has a defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $0.179$ (15 of 84 defects missed over the three seeds). Sample synthesis lowers it slightly to $0.167$ (14 of 84), unconstrained backbone unfreezing brings it back to $0.179$, and adding base-gated hint distillation leaves it at $0.179$. The complete Extreme R-CNN reaches $0.119 \pm 0.109$ (10 of 84), with no missed defect on Seed~0. The Wilson intervals of all five variants overlap.

**Relies on:** T11/V0/FNR, T11/V0/missed, T11/V1/FNR, T11/V1/missed, T11/V2/FNR, T11/V3/FNR, T11/V4/FNR, T11/V4/missed, T9/seed0/missed, T11/*/wilson

### 22. Section 8.2.1 (`08_ablation_study.tex`)

**Old:** Adding sample synthesis to a frozen predictor lowers the defect escape rate from $17.9\%$ to $16.7\%$, but lowers $n\mathrm{AP}_{50}$ from $84.2\%$ to $82.6\%$.

**New:** Adding sample synthesis to a frozen predictor lowers the defect escape rate from $0.179$ to $0.167$ (one fewer missed defect over three seeds), but lowers $n\mathrm{AP}_{50}$ from $0.887$ to $0.869$.

**Relies on:** T11/V0/FNR, T11/V1/FNR, T11/V0/missed, T11/V1/missed, T11/V0/nAP50, T11/V1/nAP50

### 23. Section 8.2.2 (`08_ablation_study.tex`)

**Old:** $n\mathrm{AP}_{50}$ drops by $4.2$ percentage points (from $82.6\%$ to $78.4\%$), and closure defect detection declines.

**New:** $n\mathrm{AP}_{50}$ drops from $0.869$ to $0.818$.

**Relies on:** T11/V1/nAP50, T11/V2/nAP50

### 24. Section 8.2.3 (`08_ablation_study.tex`)

**Old:** Adding base-gated hint distillation, which penalizes divergence of the multi-scale FPN features from the teacher, recovers part of the loss. $b\mathrm{AP}_{50}$ rises to $95.8\%$, $n\mathrm{AP}_{50}$ to $81.2\%$, and the defect false negative rate falls from $17.9\%$ to $14.3\%$.

**New:** Adding base-gated hint distillation, which penalizes divergence of the multi-scale FPN features from the teacher, leaves the results nearly unchanged: $b\mathrm{AP}_{50}$ is $0.960$, $n\mathrm{AP}_{50}$ is $0.819$, and the defect false negative rate stays at $0.179$.

**Relies on:** T11/V3/bAP50, T11/V3/nAP50, T11/V3/FNR

### 25. Section 8.2.4 (`08_ablation_study.tex`)

**Old:** Adding the Siamese cosine triplet loss gives large gains. Novel category $\mathrm{mAP}_{50}$ improves by $11.2$ percentage points, rising from $81.2\%$ to $92.4\%$. Most importantly, structural container collapse detection reaches its peak value of $93.4\% \pm 1.8\%$, and defect false negatives decrease to $7.1\% \pm 3.6\%$. By actively mining semi-hard triplets between confusable categories (\textit{crumbled} versus \textit{not-crumbled}, and \textit{no-cap} versus \textit{cap}), the triplet loss forces the RoI embedding space to enforce a $0.3$ cosine margin. This margin prevents marginal candidate proposals from being absorbed into pristine base clusters, allowing subtle defect signatures to break through the classification threshold.

**New:** Adding the Siamese cosine triplet loss raises the mean $n\mathrm{AP}_{50}$ from $0.819$ to $0.882$, but with a standard deviation of $0.096$ across seeds ($0.992$, $0.811$ and $0.844$ per seed). The defect false negative rate falls to $0.119 \pm 0.109$ (10 of 84 missed; Wilson 95\% interval $[0.066, 0.205]$, against $[0.111, 0.274]$ for $V3$). Because the intervals overlap and the seed-to-seed variation is large, these data do not allow a firm conclusion about the contribution of the triplet loss. The intended mechanism is that semi-hard triplets between confusable categories (\textit{crumbled} versus \textit{not-crumbled}, and \textit{no-cap} versus \textit{cap}) enforce a $0.3$ cosine margin in the RoI embedding space.

**Relies on:** T11/V3/nAP50, T11/V4/nAP50, T9/seed0..2/nAP50, T11/V4/FNR, T11/V4/missed, T11/V4/wilson, T11/V3/wilson

### 26. Section 9.2.1 (`09_error_analysis_discussion.tex`)

**Old:** On Seed~0, Extreme R-CNN misses a single defect in the held-out test split: it localizes 14 of 15 \textit{no-cap} instances and all 13 \textit{crumbled} containers ($\mathrm{FNR}_{\mathrm{defects}} = 3.57\%$). The TFA baseline ($V0$, cosine head) misses 4 \textit{no-cap} closures and 1 \textit{crumbled} bottle ($\mathrm{FNR}_{\mathrm{defects}} = 17.86\%$).

**New:** On Seed~0, Extreme R-CNN misses no defect in the held-out test split: it localizes all 15 \textit{no-cap} instances and all 13 \textit{crumbled} containers ($0/28$). The TFA baseline ($V0$, cosine head) misses 4 \textit{no-cap} closures and 1 \textit{crumbled} bottle ($5/28$). On Seeds~1 and~2, however, Extreme R-CNN misses 6 and 4 defects (Table~\ref{tab:per_seed_extreme}), so Seed~0 is its best case.

**Relies on:** T12/V4/no-cap/no-cap, T12/V4/crumbled/crumbled, T12/V4/escapes, T12/V0/no-cap/MISSED, T12/V0/crumbled/MISSED, T12/V0/escapes, T9/seed1..2/missed

### 27. Section 9.2.1 (`09_error_analysis_discussion.tex`)

**Old:** Note that $b\mathrm{AP}_{50} = 97.1\%$ measures

**New:** Note that $b\mathrm{AP}_{50}$ measures

**Relies on:** old number removed (no longer a table value)

### 28. Section 9.2.2 (`09_error_analysis_discussion.tex`)

**Old:** Without synthesis and metric separation, the RPN assigns low sensitivity to micro-scale features. Extreme R-CNN's combination of isolated neck crop synthesis and cosine triplet separation forces high discriminative weight on the absence of the cap flange, and the model gives confident proposals on 14 of 15 instances.

**New:** On Seed~0, Extreme R-CNN detects all 15 \textit{no-cap} instances, but its \textit{no-cap} $\mathrm{AP}_{50}$ is $0.697$ and $0.765$ on Seeds~1 and~2 (Table~\ref{tab:per_seed_extreme}), so this does not show a consistent advantage on small closures.

**Relies on:** T12/V4/no-cap/no-cap, T9/seed1/AP50_no-cap, T9/seed2/AP50_no-cap

### 29. Section 9.3 (Fig. 14 caption) (`09_error_analysis_discussion.tex`)

**Old:** (a)~Extreme R-CNN ($K=10$): $100\%$ accuracy on \textit{crumbled} and $93.3\%$ on \textit{no-cap}; \textit{not-crumbled} predictions disperse

**New:** (a)~Extreme R-CNN ($K=10$): \textit{not-crumbled} predictions disperse

**Relies on:** T12/V4 (figure image not regenerated, see open items)

### 30. Section 9.3 (`09_error_analysis_discussion.tex`)

**Old:** Extreme R-CNN attains $100\%$ classification accuracy on \textit{crumbled} structural collapses and $93.3\%$ on \textit{no-cap} closures, demonstrating that metric triplet separation successfully prevents novel anomalies from being misassigned to base packaging categories.

**New:** On Seed~0, Extreme R-CNN assigns all 13 \textit{crumbled} and all 15 \textit{no-cap} instances to the correct class (Table~\ref{tab:confusion_matrices}); TFA also assigns no defect to a base category on this seed, so this does not isolate an effect of the triplet loss.

**Relies on:** T12/V4/crumbled/crumbled, T12/V4/no-cap/no-cap, T12/V0/no-cap/*, T12/V0/crumbled/*

### 31. Section 10.2 (`10_deployment_considerations.tex`)

**Old:** We measured inference latency, throughput, and parameter count for all evaluated methods on an NVIDIA GPU workstation (Table~\ref{tab:speed_benchmark}).

**New:** Table~\ref{tab:speed_benchmark} lists parameter counts, training times and, where the raw run files contain them, inference latency and throughput.

**Relies on:** T13

### 32. Section 10.2 (`10_deployment_considerations.tex`)

**Old:** In Table~\ref{tab:speed_benchmark}, the YOLO detectors run at $14$--$23\,\mathrm{ms}$ latency ($44$--$70\,\mathrm{FPS}$). Extreme R-CNN has a mean latency of $46.8\,\mathrm{ms}$ ($21.4\,\mathrm{FPS}$) and a p95 tail latency of $52.4\,\mathrm{ms}$. Single-frame inspection therefore fits within the $100\,\mathrm{ms}$ cycle at 600~BPM, leaving a ${\sim}53.2\,\mathrm{ms}$ margin for programmable logic controller (PLC) routing and pneumatic actuation. Sequential 3-frame processing on a single GPU, however, would take $3 \times 46.8 = 140.4\,\mathrm{ms}$, more than the $100\,\mathrm{ms}$ budget, so multi-frame consensus requires either multi-GPU pipelining or TensorRT acceleration to meet real-time constraints (see Section~\ref{subsec:pneumatic_rejection}).

**New:** In Table~\ref{tab:speed_benchmark}, the YOLO detectors, trained on the full training split, run at $14.3$--$22.7\,\mathrm{ms}$ mean latency ($44.1$--$69.9\,\mathrm{FPS}$). No latency or throughput was recorded for the two-stage detectors, including Extreme R-CNN, so our measurements do not establish whether single-frame inspection fits within the $100\,\mathrm{ms}$ cycle at 600~BPM; multi-frame consensus would need three inferences per container within the same budget (see Section~\ref{subsec:pneumatic_rejection}).

**Relies on:** T13/YOLOv10s/lat, T13/YOLOv9s/lat, T13/YOLOv9s/fps, T13/YOLOv10s/fps, T13/V4 latency = not available

### 33. Section 10.3 (`10_deployment_considerations.tex`)

**Old:** Because three sequential inferences exceed the cycle budget (see above), practical deployment of this scheme would require multi-GPU pipelining, TensorRT optimization, or a reduced line speed.

**New:** Because three sequential inferences would have to fit within one cycle and the latency of Extreme R-CNN was not measured, practical deployment of this scheme may require multi-GPU pipelining, TensorRT optimization, or a reduced line speed.

**Relies on:** T13/V4 latency = not available

### 34. Section 10.3 (stations list) (`10_deployment_considerations.tex`)

**Old:** runs at $896 \times 896$ resolution (mean $46.8\,\mathrm{ms}$, p95 $52.4\,\mathrm{ms} < 100\,\mathrm{ms}$)

**New:** runs at $896 \times 896$ resolution (latency not yet measured)

**Relies on:** T13/V4 latency = not available

### 35. Section 11 (`11_limitations_future_work.tex`)

**Old:** First, small-closure detection is sensitive to support composition: \textit{no-cap} $\mathrm{AP}_{50}$ ranged from $94.6\%$ (Seed~0) to $88.4\%$ (Seed~1; Table~\ref{tab:per_seed_extreme}),

**New:** First, results vary strongly with support composition: \textit{no-cap} $\mathrm{AP}_{50}$ ranged from $1.000$ (Seed~0) to $0.697$ (Seed~1; Table~\ref{tab:per_seed_extreme}) and $n\mathrm{AP}_{50}$ from $0.992$ to $0.811$,

**Relies on:** T9/seed0/AP50_no-cap, T9/seed1/AP50_no-cap, T9/seed0/nAP50, T9/seed1/nAP50

### 36. Section 11 (`11_limitations_future_work.tex`)

**Old:** Fifth, cross-dataset transfer was evaluated under few-shot target adaptation ($K=10$) for Extreme R-CNN only; evaluating the baselines on the external domains and extending to zero-shot ($K=0$) transfer remain future work.

**New:** Fifth, cross-dataset transfer was evaluated for Extreme R-CNN only and only without target training (one run, no seeds), with $\mathrm{mAP}@0.5$ between $0.089$ and $0.456$ (Table~\ref{tab:cross_dataset_transfer}); evaluating few-shot target adaptation and the baselines on the external domains remains future work.

**Relies on:** T10/B/mAP50, T10/C/mAP50

### 37. Section 11 (`11_limitations_future_work.tex`)

**Old:** Seventh, the \textit{not-crumbled} class had low discrete instance recall ($44.4\%$ on Seed~0) at the operating threshold, which was selected to maximize macro $\mathrm{F}_1$ on the novel classes; the threshold needs calibration for production throughput of defect-free containers.

**New:** Seventh, the \textit{not-crumbled} class had low discrete instance recall (8 of 18 on Seed~0) at the operating threshold, which was selected to maximize macro $\mathrm{F}_1$ on the novel classes; the threshold needs calibration for production throughput of defect-free containers. Eighth, the test set is small (25 images, 28 defect instances) and only three support seeds were run; the defect false negative rates of Extreme R-CNN and TFA have overlapping Wilson 95\% intervals ($[0.066, 0.205]$ and $[0.111, 0.274]$), so the observed difference may not hold on a larger test set. Ninth, no limited-data YOLO comparison was run; the available YOLO runs used the full training split. Tenth, the backbone was initialized from MS~COCO pre-trained weights, so leakage of COCO label information cannot be excluded (Section~\ref{subsec:base_pretraining_details}).

**Relies on:** T12/V4/not-crumbled/not-crumbled, T12/V4/not-crumbled/total, T10/primary/images, T6/V4/FNR/wilson, T6/V0/FNR/wilson

### 38. Section 12 (`12_conclusion.tex`)

**Old:** evaluated it against transfer-learning, meta-learning, and YOLO baselines. By augmenting TFA on ResNet-50-FPN~v2 with sample synthesis, masked hint distillation, and Siamese cosine triplet learning, the architecture resolves rare packaging anomaly detection without costly retraining or compromising base verification.

**New:** evaluated it against transfer-learning and meta-learning baselines. The architecture augments TFA on ResNet-50-FPN~v2 with sample synthesis, masked hint distillation, and Siamese cosine triplet learning.

**Relies on:** YOLO rows deleted; claim removed

### 39. Section 12 (`12_conclusion.tex`)

**Old:** On an industrial dataset with five categories, Extreme R-CNN reached an average defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0), a novel $n\mathrm{AP}_{50}$ of $92.4\% \pm 2.4\%$, and $93.4\% \pm 1.8\%$ AP on structural buckles. The baselines reached $74.8\%$--$77.2\%$ (single-stage YOLO), $79.4\%$ (episodic Meta R-CNN), and $67.2\%$ (Faster R-CNN with linear fine-tuning). Base-component $b\mathrm{AP}_{50}$ stayed at $97.1\% \pm 1.5\%$, but discrete \textit{not-crumbled} instance recall was only $44.4\%$ on Seed~0 at the selected operating threshold.

**New:** On an industrial dataset with five categories, Extreme R-CNN reached a novel $n\mathrm{AP}_{50}$ of $0.882 \pm 0.096$, which is not higher than that of the TFA baseline ($0.887 \pm 0.021$), with strong variation across seeds. It missed 10 of 84 defect instances over three seeds ($\mathrm{FNR}_{\mathrm{defects}} = 0.119$, Wilson 95\% interval $[0.066, 0.205]$), against 15 of 84 for TFA ($[0.111, 0.274]$); the intervals overlap, and with 25 test images and 28 defect instances this does not allow a firm conclusion. Meta R-CNN reached $0.832 \pm 0.025$ and Faster R-CNN with linear fine-tuning $0.695 \pm 0.017$ $n\mathrm{AP}_{50}$. Base-component $b\mathrm{AP}_{50}$ was $0.967 \pm 0.022$, and discrete \textit{not-crumbled} instance recall was only 8 of 18 on Seed~0 at the selected operating threshold.

**Relies on:** T6/V4/nAP50, T6/V0/nAP50, T6/V4/FNR/*, T6/V0/FNR/*, T6/meta/nAP50, T6/frcnn/nAP50, T6/V4/bAP50, T12/V4/not-crumbled

### 40. Section 12 (`12_conclusion.tex`)

**Old:** Ablations confirmed that while Siamese metric learning improves class separation, zero-padded synthesis on closures introduces subtle domain gaps that slightly reduce novel AP in isolation ($V0$: $84.2\%$ to $V1$: $82.6\%$), though the full pipeline ($V4$) overcomes this through distillation and triplet regularization. With a mean GPU latency of $46.8\,\mathrm{ms}$, Extreme R-CNN meets the $100\,\mathrm{ms}$ budget of a 600~BPM bottling line for single-frame inference.

**New:** In the ablation, zero-padded synthesis alone lowered novel AP ($V0$: $0.887$ to $V1$: $0.869$), and adding the triplet loss raised the mean $n\mathrm{AP}_{50}$ from $0.819$ ($V3$) to $0.882$ ($V4$) with a large seed-to-seed spread. The inference latency of Extreme R-CNN was not measured, so whether it meets the $100\,\mathrm{ms}$ budget of a 600~BPM bottling line remains open. Applied without target training, the model transferred poorly to four external datasets ($\mathrm{mAP}@0.5$ between $0.089$ and $0.456$).

**Relies on:** T11/V0/nAP50, T11/V1/nAP50, T11/V3/nAP50, T11/V4/nAP50, T13/V4 latency = not available, T10/B/mAP50, T10/C/mAP50

## Alternative titles (proposals only; the title is unchanged)

1. Extreme R-CNN for Few-Shot Container Defect Inspection: An Empirical Evaluation on a Small Industrial Bottling Dataset
2. Adapting Extreme R-CNN to Few-Shot Bottle Defect Detection: Seed Variability and Defect Escape Rates
