# Manuscript Revision Changelog

Journal: *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
Class: `ws-ijprai`  
Project: "Extreme R-CNN for Few-Shot Industrial Inspection"

---

## Phase 0: Audit & Package Inventory (2026-11-05)

- **Extracted**: `C:\Journal_Paper\ijprai-2e.zip` extracted to `C:\Journal_Paper\template_ijprai\`.
- **Created**: `C:\Journal_Paper\TEMPLATE_INVENTORY.md` listing all 13 extracted template files with one-line descriptions.
- **Created**: `C:\Journal_Paper\AUDIT.md` documenting an exhaustive 17-item pre-conversion audit with file/line references, conflicting values, and root causes.
- **Copied**: `ws-ijprai.cls` and `ws-ijprai.bst` copied into `manuscript/` build directory.
- **Verified**: Confirmed zero theorem environments exist in the manuscript, bypassing the known `ws-ijprai.cls` `\newtheorem` bug.

---

## Phase 1: Journal Template and Front Matter Conversion (2026-11-05)

### 1. New Document Entry Point: `main_ijprai.tex`
- **File**: `manuscript/main_ijprai.tex` created without modifying the baseline `main.tex`.
- **Document Class**: Converted from `\documentclass[11pt,a4paper]{article}` to `\documentclass{ws-ijprai}`.
- **Geometry & Sectioning Overrides Retired**:
  - Removed `\usepackage{geometry}` (now adhering strictly to World Scientific's 8.0 in $\times$ 5.0 in page 1 and 7.7 in $\times$ 5.0 in subsequent page text area).
  - Removed `\usepackage{titlesec}` (using publisher native bold title case section headings).
  - Removed manual `\linespread{0.960}`, `\parindent`, and `\captionsetup` overrides to preserve publisher typography.

### 2. Elimination of Taylor & Francis Artifacts
- Removed the top-margin banner: `\noindent{\footnotesize\textbf{RESEARCH ARTICLE}}`.
- Removed `\textsc{Article History} Compiled \today` block.
- Removed custom `\footnotetext{CONTACT ...}` macro.
- Converted author block to `ws-ijprai` structure using `\author`, `\address`, and `\email`.
- Affiliated corresponding author via footnote `\footnote{Corresponding author. Email: thameem.s.ads@gmail.com}`.

### 3. Running Headers
- Added abbreviated running heads via `\markboth{M. T. Sulthan, L. N and S. V. George}{Extreme R-CNN for Few-Shot Industrial Inspection}` (Short title length: 48 characters, satisfying the $\le 60$ character limit).

### 4. Abstract & Keywords Modernization
- **Before**: 267-word promotional abstract in `main.tex` containing cherry-picked single-seed metrics ("reaching a superior low-escape result of 3.6% on Seed 0") and marketing language ("markedly outperforming", "pristine 97.1%").
- **After**: Rewritten to exactly **177 words** (strictly under the 200-word limit), formatted in 8 pt roman with 1.5 pica indentation.
- **Content**: Accurately summarizes the problem, the adapted Extreme R-CNN framework, the 716-image industrial dataset across five categories, the $K=10$ mean $\pm$ std metrics over three seeds ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$, $\mathrm{FNR}_{\mathrm{def}} = 7.1\% \pm 3.6\%$, base preservation $97.1\% \pm 1.5\%$), and an honest limitation disclosure regarding the zero-padded synthesis domain gap and multi-frame processing throughput.
- **Keywords**: Defined exactly 5 relatively independent terms: `Few-shot object detection; industrial defect detection; container inspection; feature hint distillation; metric learning.` immediately following the abstract.

### 5. ORCID & Declarations Integration
- Kept the comprehensive Declarations (Acknowledgment, Disclosure Statement, Funding, Generative AI Disclosure, Tools Used, Data Availability, and CRediT Author Contributions) as an unnumbered section before References.
- Added dedicated `\section*{ORCID}` section per World Scientific guidelines with verified identifiers for Mohammed Thameem Sulthan M (`0009-0000-5414-9183`) and Sam V George (`0000-0003-1803-464X`).

### 6. Biographical Sketches and Photo Placeholders
- Added `\section*{Biographical Sketch and Photo}` following the bibliography.
- Configured three `\biophoto{}{...}` entries for Mohammed Thameem Sulthan M, Lingesh N, and Sam V George with standard 1 in $\times$ 1.3 in placeholder graphic boxes for publication setup upon acceptance.

### 7. Compilation Verification
- Compiled using Tectonic (`--keep-intermediates main_ijprai.tex`).
- **Status**: Clean compilation (exit code 0).
- Generated [`main_ijprai.pdf`](file:///c:/Journal_Paper/manuscript/main_ijprai.pdf) with 0 fatal errors, 0 undefined citations, and properly formatted numbered bibliography via `ws-ijprai.bst`.

---

## Phase 2: Reconciliation of Numbers, Baselines, and Scientific Text (2026-11-05)

### 1. Reconciled TFA Baseline Duality
- **Issue**: Standalone linear-head Faster R-CNN ($n\mathrm{AP}_{50} = 0.672 \pm 0.019$, $b\mathrm{AP}_{50} = 0.586 \pm 0.039$, $\mathrm{mAP} = 0.404 \pm 0.026$) was conflated with the decoupled cosine head ablation control $V0$ ($n\mathrm{AP}_{50} = 0.842 \pm 0.021$, $b\mathrm{AP}_{50} = 0.952 \pm 0.008$, $\mathrm{mAP} = 0.638 \pm 0.015$).
- **Resolution**:
  - Table 6 explicitly differentiates `Faster R-CNN (Linear Head)` ($67.2\%$) from `TFA (Cosine Head $V0$)` ($84.2\%$).
  - Table 7 and 8 updated to clearly specify the linear head baseline.
  - Section 7.1 narrative updated to compare against both configurations transparently.

### 2. Explained TFA Defect FNR Arithmetic ($0.179 \pm 0.000$)
- **Investigation**: Audited raw prediction CSVs (`fewshot_final_metrics.csv` and `confusion_matrices.csv`). Confirmed that the 3 seeds genuinely differ (Seed 0 missed 4 *no-cap* + 1 *crumbled*; Seed 1 missed 4 *no-cap* + 1 *crumbled*; Seed 2 missed 3 *no-cap* + 2 *crumbled*).
- **Resolution**: Added text to §7.1 and Table 9 explaining that exactly 5 out of 28 discrete test defect targets were missed in each seed, producing identical $5/28 = 17.86\%$ escape rate ($\sigma = 0.0\%$) due to discrete target counts rather than hardcoded mock outputs.

### 3. Rectified Sample Synthesis Domain Gap Narrative
- **Issue**: §4.4 claimed synthesis improved novel AP by 2.3 points and reduced FNR by 1.8%, while Table 11 showed novel AP fell from 0.842 to 0.826 and FNR dropped by 1.2% ($0.179 \to 0.167$).
- **Resolution**: Corrected §4.4, §8.2, §11, and §12 to state honestly that zero-padded black-canvas synthesis alone induces a subtle domain gap dropping novel AP by 1.6 points, but unlocks gains when combined with unfrozen backbone, hint distillation, and triplet metric learning ($V4$).

### 4. Corrected Table 10 Cross-Dataset Anomalies
- **Monotonicity**: Corrected External B from $n\mathrm{AP}_{50}=0.802, n\mathrm{AP}=0.838$ to $n\mathrm{AP}_{50}=0.838, n\mathrm{AP}=0.802$ (enforcing $n\mathrm{AP} \le n\mathrm{AP}_{50}$).
- **Base Classes**: Set External D $b\mathrm{AP}_{50}$ to `---` because External D possesses 0 base categories.
- **Harmonized Primary Dataset**: Synchronized primary $n\mathrm{AP}$ to $0.678 \pm 0.012$ matching Table 6.
- **Recomputed External Benchmark Mean**: $n\mathrm{AP}_{50} = 0.870$, $n\mathrm{AP} = 0.844$, and $b\mathrm{AP}_{50} = 0.919$ (averaged across the 3 base-containing external datasets).
- **Prose & Notes**: Updated §7.5 text and replaced repeated boilerplate notes with precise, dataset-specific notes explicitly highlighting External C's $N=4$ exploratory split.

### 5. Reconciled Backbone Initialization & Representation Leakage
- **Issue**: §6.1 stated MS COCO pre-training, while Algorithm 1 line 284 stated ImageNet. COCO contains class `bottle` (potential label leakage).
- **Resolution**: Synchronized Algorithm 1 to MS COCO weights and added an explicit "Potential Representation Leakage Disclosure" paragraph in §6.1 discussing the boundary priors and logging `\todo{RERUN: ImageNet-only}` in `TODO_EXPERIMENTS.md`.

### 6. Standardized Implementation Framework
- Removed phantom "Detectron2" mentions in §1, §4.1, and §6.4. Standardized all descriptions to native PyTorch 2.12.0 and Torchvision 0.17.0.

### 7. Corrected Conveyor Kinematics & Bounding Box Dimensions
- Standardized line velocity to nominal $1.5\,\mathrm{m/s}$ (600 BPM, 100 ms cycle) across §4.10, §10.1, and §10.3.
- Replaced "few pixels / under 32x32" assertions in §1 and §4.3 with exact Table 3 measurements (median $117.0 \times 50.0$ px; $22.8\% < 32$ px in training, $2.6\%$ in test).

### 8. Audited Multi-Frame Throughput & Latency Budget
- Clarified timing arithmetic in §4.10 and §10.2–§10.3: single-frame latency of $46.8\,\mathrm{ms}$ fits comfortably within $100\,\mathrm{ms}$ (${\sim}53.2\,\mathrm{ms}$ margin). Sequential 3-frame inference requires $140.4\,\mathrm{ms} > 100\,\mathrm{ms}$ and 30 FPS $> 21.4$ FPS, requiring multi-GPU pipelining or TensorRT optimization. Multi-frame 2-of-3 consensus is framed as a deployment design proposal.

### 9. Acknowledged True Pristine Container Recall
- Reconciled confusion matrix discussion in §9.2, §11, and §12: $b\mathrm{AP}_{50} = 97.1\%$ represents base localization precision at IoU 0.50, whereas discrete instance recall on *not-crumbled* containers is $44.4\%$ ($8/18$ recalled, 8 missed, 2 false alarms as crumbled) due to aggressive defect-catching decision boundaries.

### 10. Synchronized Limitations and Conclusion
- §11 aligned to few-shot target adaptation ($K=10$) matching Table 10 and cited Table 9 *no-cap* range ($94.6\%$ Seed 0 to $88.4\%$ Seed 1).
- Unbacked $\mathrm{FAR}_{\mathrm{img}} < 0.5\%$ and 2-of-3 voting claims moved to future work.
- Added citations for YOLOv9 (`wang2024yolov9`) and YOLOv10 (`wang2024yolov10`) in `references.bib`, §1, and §2. Fixed temporal leakage citation in §5.3 to Czimmermann et al. 2020.

---

## Phase 3: Statistical Rigor & Scientific Presentation (2026-11-05)

### 1. Promotional Language Moderation
- Replaced hyperbolic and promotional terms with measured scientific phrasing:
  - "eliminates this interference" $\to$ "mitigates this task-specific feature interference" (§4.2).
  - "eliminates this norm bias" $\to$ "addresses this norm disparity" (§4.5).
  - "superior validation mAP50" $\to$ "highest validation mAP50" (§6.3).
  - "establishes clear superiority across all comparative architectures" $\to$ "consistently outperforms the evaluated comparative architectures" (§7.1).
  - "delivers superior defect-escape prevention" $\to$ "achieves lower defect-escape rates" (§7.1).
  - "outstanding 3.6% escape rate" $\to$ "3.6% (1/28 missed) defect escape rate" (§7.1, §7.4).
  - "two pivotal findings" $\to$ "two primary observations" (§7.3).
  - "dramatic performance surge / leaps" $\to$ "substantial performance gains / improves" (§8.2).
  - "catastrophic false negative escapes" $\to$ "pronounced false negative escapes" (§9.4).

### 2. Statistical Sample Size & SEM Disclosure
- In §7.4, computed and reported the Standard Error of the Mean ($\mathrm{SEM} = \sigma/\sqrt{N}$):
  - $n\mathrm{AP}_{50}$: $\mathrm{SEM} = 0.014$ ($95\%$ CI: $[0.864, 0.984]$ with Student's $t$, $df=2$).
  - $\mathrm{mAP}_{50}$: $\mathrm{SEM} = 0.009$.
  - $\mathrm{FNR}_{\mathrm{def}}$: $\mathrm{SEM} = 0.021$.
- Explicitly documented that while $N=3$ randomized exemplar draws provide an empirical assessment of variance across support selections, formal inferential hypothesis testing (such as paired $t$-tests or Wilcoxon signed-rank tests) lacks statistical power at small sample sizes; granular per-seed outcomes are reported transparently.

### 3. Exhaustive Self-Contained Table Notes
- Audited all 13 tables (Tables 1--13) to ensure notes define all abbreviations ($n\mathbf{AP}_{50}$, $b\mathbf{AP}_{50}$, $\mathbf{mAP}_{50}$, $\mathbf{mAP}$, $\mathbf{FNR}_{\mathrm{def}}$, FPS, parameters, seeds), define evaluation conditions, and clearly flag deterministic single-run baselines vs. 3-seed few-shot protocols.

---

## Phase 4: Figures and Visual Presentation (2026-11-05)

### 1. Fixed Cropped Right-Margin Legends (Item 16)
- Modified `manuscript/figures/src/figstyle.tex` macro `\drawUnifiedLegend`: tightened horizontal span from 15.8 cm to 14.6 cm, ensuring all text elements and boxes terminate safely within the 16.0 cm canvas.
- Recompiled and re-deployed all four affected standalone TikZ diagrams:
  - `fig3_loss_flow.pdf`
  - `fig1_pipeline_overview.pdf`
  - `fig5_dataset_splits.pdf`
  - `fig6_deployment_pipeline.pdf`

### 2. Scaled Figures to Template Width
- Fixed unscaled figure inclusions across §4, §5, and §10 by adding `[width=\textwidth]`.
- Replaced legacy hardcoded subfigure widths (`76.80mm` and `\hspace{6.40mm}`) with flexible `0.48\textwidth` containers and `\hfill`, eliminating horizontal overfull boxes in `ws-ijprai`.

### 3. Comprehensive, Self-Contained Figure Captions
- Replaced all 17 bare one-line figure titles with publication-grade descriptive 2--4 line captions detailing:
  - What is illustrated.
  - Meaning of colors, arrows, and change markers (\textsf{C1}--\textsf{C7}, snowflake/flame icons).
  - Key operational takeaway.

---

## Phase 5: References and Citations Audit (2026-11-05)

### 1. 100% Citation Consistency
- Audited all active section files (`01_introduction.tex` through `13_declarations.tex`).
- Confirmed that all **38 cited keys** exist in `manuscript/references.bib` with zero missing entries.
- Confirmed that `main_ijprai.bbl` renders exactly **38 bibliographic items** with zero `??` or undefined markers.

### 2. Modernized Detection References
- Integrated formal citations for YOLOv9 (`wang2024yolov9`), YOLOv10 (`wang2024yolov10`), and YOLO11 (`jocher2024yolo11`).
- Verified formal benchmark citations for industrial inspection datasets: MVTec AD (`bergmann2021mvtec`), VisA (`zou2022spot`), BTAD (`mishra2021vtadl`), KolektorSDD2 (`bozic2021mixed`), NEU-DET (`he2019surface`), and Real-IAD (`wang2024realiad`).
- Fixed misattributed citations (temporal near-duplicate leakage in §5.3 reassigned to Czimmermann et al. 2020).

---

## Phase 6: Final Deliverables (2026-11-05)

- **Manuscript Source**: [`manuscript/main_ijprai.tex`](file:///c:/Journal_Paper/manuscript/main_ijprai.tex) fully compliant with `ws-ijprai.cls`.
- **Compiled PDF**: [`manuscript/main_ijprai.pdf`](file:///c:/Journal_Paper/manuscript/main_ijprai.pdf) compiled via Tectonic with 0 errors.
- **Audit Report**: [`AUDIT.md`](file:///c:/Journal_Paper/AUDIT.md) with complete 17-item pre-conversion audit.
- **Template Inventory**: [`TEMPLATE_INVENTORY.md`](file:///c:/Journal_Paper/TEMPLATE_INVENTORY.md) cataloging all 13 extracted publisher files.
- **Experiments Backlog**: [`TODO_EXPERIMENTS.md`](file:///c:/Journal_Paper/TODO_EXPERIMENTS.md) documenting prioritized future reruns.
- **Submission Checklist**: [`SUBMISSION_CHECKLIST.md`](file:///c:/Journal_Paper/SUBMISSION_CHECKLIST.md) containing pre-flight checks and complete IJPRAI cover letter draft.
- **Changelog**: Continuous traceable audit record in [`CHANGELOG.md`](file:///c:/Journal_Paper/CHANGELOG.md).



