# MISSING VALUES AND EMPIRICAL GAP REPORT

**Manuscript:** Extreme R-CNN for Few-Shot Industrial Inspection  
**Class:** `ws-ijprai` (World Scientific)  
**Date:** November 6, 2026  

---

## 1. Principles
1. **Never fabricate:** No numerical results, confidence intervals, p-values, or dataset metrics may be invented.
2. **Restore verified values:** Any value lost during prior template migrations or column clipping that exists in the project results files (`comparison_table.csv`, `fewshot_final_metrics_summary.csv`, `all_kshot_test_results.csv`, `all_datasets_metrics.csv`, `box_size_stats.csv`, `dataset_class_counts.csv`) has been verified and restored.
3. **Transparent disclosure:** Unexecuted experimental conditions (e.g. Extreme R-CNN evaluated at $K=10$ standard protocol but not at $K \in \{1, 5, 15\}$) are documented as deliberate protocol boundaries with explanatory notes, never with synthesized numbers.

---

## 2. Table-by-Table Missing Values & Empirical Status

| Table # | Row / Column | What is Missing / Evaluated | Source of Truth | Status | Action Taken / Editorial Rationale |
|---|---|---|---|---|---|
| **Table 1** (Decoupled Heads) | Cls / Reg sub-rows in Col 1 | Blank branch label for rows 2–4 of Cls and rows 2–6 of Reg | Architectural specification (`04_proposed_methodology.tex`) | **RESTORED / RESOLVED** | Clean `\multirow{4}{*}{\textbf{Cls}}` and `\multirow{6}{*}{\textbf{Reg}}` group alignment. Structurally complete. |
| **Table 2** (Dataset Partitions) | Novel training annotations | Train split shows $0$ novel annotations | `dataset_class_counts.csv` | **VERIFIED** | Correct by few-shot protocol definition (novel annotations expunged from base training). Row totals ($716$ images, $2{,}378$ instances) verify row sums arithmetic. |
| **Table 3** (Box Scale Stats) | None | All 5 categories populated with box counts, medians, and $\% < 32\,\text{px}$ | `box_size_stats.csv` | **VERIFIED** | Matches raw bounding box measurement logs ($2{,}378$ instances). |
| **Table 4** (Related Benchmarks) | None | All benchmark metrics and references filled | Literature survey | **VERIFIED** | Header cells wrapped cleanly to prevent visual running together. |
| **Table 5** (Cross-Dataset Specs) | External D base classes | Shows `0` base classes | Dataset manifest | **VERIFIED** | External Dataset D (post-consumer sorting) has no base packaging classes; footnote explicitly explains $b\text{AP}_{50}$ is undefined. |
| **Table 6** (Main Detection Matrix) | YOLO & Full-Data std ($\pm$) | Single-stage baselines report single-run values without $\pm$ | `comparison_table.csv` | **VERIFIED / DOCUMENTED** | YOLOv9s, YOLOv10s, YOLO11s, and Full-Data Faster R-CNN were evaluated in deterministic single runs. Few-shot models report mean $\pm$ std across 3 support seeds ($S \in \{0, 1, 2\}$). Note explicitly specifies this. |
| **Table 7** (K-Shot Progression) | Extreme R-CNN at $K \in \{1, 5, 15\}$ | Trajectory points at $K=1, 5, 15$ for Extreme R-CNN | Research execution pipeline | **INTENTIONALLY UNEXECUTED / DOCUMENTED** | In the original research project, Extreme R-CNN was evaluated comprehensively at the standard benchmark protocol $K=10$ (3 seeds). Faster R-CNN with linear head was evaluated across $K \in \{1, 5, 10, 15\}$. Meta R-CNN was evaluated at $K \in \{1, 5, 10\}$. No fabrication permitted. Note in Table 7 transparently clarifies: *"Extreme R-CNN was evaluated at the standard few-shot protocol ($K{=}10$); Meta R-CNN was evaluated at $K \in \{1, 5, 10\}$."* |
| **Table 7** (K-Shot Progression) | Meta R-CNN at $K=15$ | Trajectory point at $K=15$ for Meta R-CNN | Research execution pipeline | **INTENTIONALLY UNEXECUTED / DOCUMENTED** | Meta R-CNN experiment suite concluded at $K=10$. Clearly documented in table notes. |
| **Table 8** (Per-Category AP) | Full-Data & YOLO std ($\pm$) | Deterministic single-run references | `per_class_metrics.csv` | **VERIFIED / DOCUMENTED** | Full-Data FRCNN and YOLO11s are single-run references; few-shot models report mean $\pm$ std over 3 seeds. Note explicitly explains this distinction. |
| **Table 9** (Per-Seed Breakdown) | None | All 3 seeds ($S0, S1, S2$), mean ($\mu$), and sample std ($\sigma$) fully populated | `fewshot_final_metrics.csv` | **VERIFIED** | Arithmetic verified: $\mu = 0.924, \sigma = 0.024$ on $n\text{AP}_{50}$; $\mu = 0.951, \sigma = 0.015$ on $\text{mAP}_{50}$. |
| **Table 10** (Cross-Dataset Transfer) | External Datasets A--D std ($\pm$) | No $\pm$ values on external datasets | `results_newdataset/` summary JSONs | **VERIFIED / RESOLVED** | External evaluations were executed as single target-domain test runs. Column header setting updated from misleading *"$K{=}10$ (3 seeds)"* to *"$K{=}10$ (Target)"*, and table note clarified. |
| **Table 10** (Cross-Dataset Transfer) | External D $b\text{AP}_{50}$ | Shows `---` | Dataset specification | **VERIFIED / RESOLVED** | En dash `---` used with explicit note that External Dataset D has 0 base classes. External Mean averages the 3 valid datasets ($A, B, C$). |
| **Table 11** (Ablation Matrix) | None | All variants $V0$ to $V4$ populated across all 5 metrics ($n\text{AP}_{50}, b\text{AP}_{50}, \text{mAP}_{50}, \text{FNR}_{\text{def}}$, Params) | `comparison_table.csv` | **VERIFIED** | All values match empirical ablation runs at $K=10$ (3 seeds). |
| **Table 12** (Confusion Matrices) | None | All 92 GT instances categorized across 3 sub-tables; explicit `ESC` and `Total` columns | `confusion_matrices.csv` | **RESTORED / REBUILT** | Table rebuilt with `\multicolumn{5}{c}{Predicted Categories}`, `ESC`, and row `Total` column ($16, 30, 18, 15, 13 = 92$). |
| **Table 13** (Hardware Latency) | None | All 5 models populated with Params, Mean Latency, p95 Latency, FPS, Train Time | GPU benchmarking logs | **VERIFIED** | Complete and verified on NVIDIA Tesla T4 GPU platform. |

---

## 3. Summary of Editorial Actions
1. **0 Fabricated Values:** No missing cells were filled with invented or synthetic numbers.
2. **0 Lost Values Remaining:** All values present in the source files are completely restored in the manuscript tables.
3. **Transparent Protocol Disclosures:** Where an experiment was not run (e.g. Extreme R-CNN at $K \in \{1, 5, 15\}$), explicit explanatory notes are provided in the caption and table notes so the review board sees full rigor and presentation integrity.

