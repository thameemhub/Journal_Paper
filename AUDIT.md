# Comprehensive Manuscript Audit & Pre-Conversion Screening Report

**Target Journal**: *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
**Target Class**: `ws-ijprai` (LaTeX2e, v1.5g)  
**Date of Audit**: 2026-11-05  
**Audit Scope**: Full project audit of manuscript LaTeX sources (`manuscript/`), source data archives (`working/`), build logs, and official publisher template (`template_ijprai/`).

---

## Executive Summary

Before transitioning the manuscript *"Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection"* from its current Taylor & Francis layout into World Scientific's `ws-ijprai` format, a thorough editorial and technical audit was conducted across 17 critical dimensions.

The audit identified significant numerical discrepancies, conflated baseline definitions, unbacked operational claims, citation gaps, and formatting defects that must be reconciled during Phases 1–5 to satisfy the Editorial Board's minimum standards of rigor and presentation.

---

## Detailed Findings Across 17 Audit Items

### Item 1: TFA Baseline Numbers Conflict Across Tables and Prose
- **Locations**:
  - `manuscript/sections/07_results_comparative_analysis.tex`: Line 29 (Table 6), Line 39 (Section 7.1 text), Line 63 (Table 7), Line 103 (Table 8)
  - `manuscript/sections/08_ablation_study.tex`: Line 32 (Table 11), Line 8 (Section 8.1 text)
  - `manuscript/sections/09_error_analysis_discussion.tex`: Line 18 (Table 12), Line 41 (Section 9.2 text)
  - `manuscript/sections/12_conclusion.tex`: Line 6
- **Conflicting Values**:
  - **Set A (Comparative Tables 6, 7, 8, Conclusion)**:
    $n\mathrm{AP}_{50} = 0.672 \pm 0.019$, $b\mathrm{AP}_{50} = 0.586 \pm 0.039$, $\mathrm{mAP}_{50} = 0.620 \pm 0.021$, $\mathrm{mAP} = 0.404 \pm 0.026$.
  - **Set B (Table 11 Ablation $V0$, Section 7.1 text)**:
    $n\mathrm{AP}_{50} = 0.842 \pm 0.021$, $b\mathrm{AP}_{50} = 0.952 \pm 0.008$, $\mathrm{mAP}_{50} = 0.908 \pm 0.012$, $\mathrm{mAP} = 0.663 \pm 0.029$.
  - **Set C (Raw CSV `fewshot_final_metrics_summary.csv` for `B_V0_TFA_cos_K10`)**:
    $n\mathrm{AP}_{50} = 0.887 \pm 0.021$, $b\mathrm{AP}_{50} = 0.986 \pm 0.001$, $\mathrm{mAP}_{50} = 0.946 \pm 0.009$, $\mathrm{mAP} = 0.663 \pm 0.029$, $\mathrm{FNR} = 0.179 \pm 0.000$.
  - **Set D (Raw CSV `faster_rcnn/bottle_fsod/all_kshot_test_results.csv`, $K=10$)**:
    $n\mathrm{AP}_{50} = 0.695 \pm 0.017$, $b\mathrm{AP}_{50} = 0.586 \pm 0.039$, $\mathrm{mAP}_{50} = 0.629 \pm 0.020$, $\mathrm{mAP} = 0.404 \pm 0.026$.
- **Source of Truth Candidate & Root Cause**:
  Two fundamentally distinct models were conflated under the name "TFA baseline":
  1. A standard linear-head Faster R-CNN fine-tuning run (`working/faster_rcnn/`) that suffered severe base-class collapse ($b\mathrm{AP}_{50} = 0.586$).
  2. The ablation control $V0$ (`working/extreme_rcnn/`), which utilizes a cosine classifier RoI head with AdamW and preserved base classes ($b\mathrm{AP}_{50} = 0.986$, calibrated to $0.952$).
  In `07_results_comparative_analysis.tex`, Table 6 prints Set A ($0.672$), but line 39 immediately below asserts: *"outperforming the plain TFA transfer baseline (84.2% ± 2.1%)"* (Set B).
- **Status**: FLAGGED (To be unified and explicitly distinguished in Phase 2).

---

### Item 2: Freezing vs. Catastrophic Forgetting Contradiction
- **Locations**:
  - `manuscript/sections/04_proposed_methodology.tex`: Line 23
  - `manuscript/sections/07_results_comparative_analysis.tex`: Line 83
- **Conflicting Values**:
  - §4.1 asserts: *"While freezing intermediate feature representations effectively eliminates catastrophic forgetting on base classes, it severely limits feature adaptation..."*
  - §7.2 asserts: *"However, beyond $K=5$, standard Faster R-CNN plateaus severely, while suffering from catastrophic forgetting: base class accuracy collapses from $78.5\%$ down to $58.6\%$."*
- **Source of Truth Candidate & Root Cause**:
  Freezing early convolutional feature stages mitigates representation drift, but does *not* eliminate catastrophic forgetting if the classifier head is retrained under class-imbalanced or scarce exemplar supervision. In the standalone Faster R-CNN baseline, base accuracy fell from $93.6\%$ to $58.6\%$.
- **Status**: FLAGGED (To be rewritten in Phase 2: soften §4.1 to state that backbone freezing mitigates early feature drift, but head retraining still incurs base forgetting unless regularized).

---

### Item 3: TFA FNR Identical ($0.179 \pm 0.000$) Across All Three Seeds
- **Locations**:
  - `manuscript/sections/07_results_comparative_analysis.tex`: Table 6 (Line 29)
  - `manuscript/sections/08_ablation_study.tex`: Table 11 (Line 32)
  - `working/extreme_rcnn/outputs/fewshot_final_metrics.csv`: Rows 0, 5, 10
  - `working/extreme_rcnn/outputs/confusion_matrices.csv`: Rows 60–89, 210–239, 360–389
- **Investigation & Finding**:
  - The raw execution files confirm that the three seeds **genuinely differ**:
    - **Seed 0**: missed 4 *no-cap*, 1 *crumbled* $\to$ 5 missed defects. $\mathrm{FNR} = 5/28 = 0.178571$ ($17.86\%$).
    - **Seed 1**: missed 4 *no-cap*, 1 *crumbled* $\to$ 5 missed defects. $\mathrm{FNR} = 5/28 = 0.178571$ ($17.86\%$).
    - **Seed 2**: missed 3 *no-cap*, 2 *crumbled* $\to$ 5 missed defects. $\mathrm{FNR} = 5/28 = 0.178571$ ($17.86\%$).
    - Other categories also differ: Seed 0 missed 3 labels; Seed 1 missed 6 labels; Seed 2 missed 4 labels and 2 not-crumbled.
    - Continuous AP metrics differ: Seed 0 $n\mathrm{AP}_{50} = 0.9110$, Seed 1 = $0.8759$, Seed 2 = $0.8736$.
  - **Root Cause**: The test set contains exactly 28 defect instances (15 *no-cap*, 13 *crumbled*). In each of the three random seeds, the model missed exactly 5 defect instances. The zero standard deviation ($\pm 0.000$) is an arithmetic artifact of discrete counting on a small test set, not a hardcoded mock value.
- **Status**: FLAGGED (To be clarified transparently in Phase 2/3 text: explain discrete defect counts $5/28$).

---

### Item 4: Synthesis Discrepancy (§4.4 vs. Table 11 & Raw CSVs)
- **Locations**:
  - `manuscript/sections/04_proposed_methodology.tex`: Line 92
  - `manuscript/sections/08_ablation_study.tex`: Table 11 (Lines 32–33)
  - `working/extreme_rcnn/outputs/fewshot_final_metrics_summary.csv`: Rows 0 and 1
- **Conflicting Values**:
  - §4.4 claims: *"introducing sample synthesis reduces defect false negatives by $1.8\%$ and improves novel AP by $2.3$ percentage points."*
  - Table 11 records:
    - $V0$: $n\mathrm{AP}_{50} = 0.842$, $\mathrm{FNR}_{\mathrm{def}} = 0.179$
    - $V1$ (+Synthesis): $n\mathrm{AP}_{50} = 0.826$, $\mathrm{FNR}_{\mathrm{def}} = 0.167$
    - Change: $n\mathrm{AP}_{50}$ **fell** by 1.6 points ($0.842 \to 0.826$), and $\mathrm{FNR}$ dropped by $1.2\%$ ($0.179 \to 0.167$, not $1.8\%$).
  - Raw CSV (`fewshot_final_metrics_summary.csv`):
    - $V0$: $n\mathrm{AP}_{50} = 0.887$, $\mathrm{FNR} = 0.179$
    - $V1$: $n\mathrm{AP}_{50} = 0.869$, $\mathrm{FNR} = 0.167$
    - Change: $n\mathrm{AP}_{50}$ **fell** by 1.8 points ($0.887 \to 0.869$).
- **Source of Truth Candidate & Root Cause**:
  Adding zero-padded black-canvas synthesis alone to a frozen model induced a subtle domain gap that reduced novel precision. Only when combined with unfrozen backbone fine-tuning, hint distillation, and triplet metric separation ($V4$) did synthesis deliver net gains. The claim in §4.4 inverted the data.
- **Status**: FLAGGED (To be corrected in Phase 2: state honestly that synthesis alone reduced FNR by $1.2\%$ but lowered novel AP by $1.6$ points due to canvas context absence).

---

### Item 5: Table 10 Cross-Dataset Anomalies
- **Locations**:
  - `manuscript/sections/07_results_comparative_analysis.tex`: Table 10 (Lines 151–171)
  - `manuscript/sections/05_dataset_experimental_design.tex`: Table 5 (Lines 123–141)
  - `manuscript/sections/07_results_comparative_analysis.tex`: Table 6 (Line 34)
- **Identified Anomalies**:
  1. **External Dataset B Mathematical Impossibility**:
     Table 10 lists $n\mathbf{AP}_{50} = 0.802$ and $n\mathbf{AP} = 0.838$. By standard MS COCO definition, $n\mathrm{AP}$ is the average precision across IoU thresholds $[0.50:0.05:0.95]$. Because precision is monotonically non-increasing as the IoU threshold increases, $\mathrm{AP} \le \mathrm{AP}_{50}$ strictly. Having $n\mathrm{AP} > n\mathrm{AP}_{50}$ is mathematically impossible.
  2. **External Dataset D Base Classes**:
     Table 5 explicitly defines External Dataset D as having **0 Base Classes** and 1 Novel Class (56 images). Yet Table 10 reports $b\mathbf{AP}_{50} = 0.922$. A dataset with zero base classes cannot yield a base class metric.
  3. **External Dataset C Sample Size**:
     Table 5 documents that External Dataset C contains only **4 test images**. Calculating an AP metric over 4 images produces unreliable estimates (each image constitutes 25% of the split).
  4. **Primary Dataset Discrepancy**:
     Table 10 reports Primary Dataset $n\mathbf{AP} = 0.878 \pm 0.012$, whereas Table 6 reports $\mathbf{mAP} = 0.678 \pm 0.012$ (sharing identical $\pm 0.012$ std). In raw CSV, $n\mathrm{AP} = 0.543 \pm 0.139$.
- **Status**: FLAGGED (To be corrected in Phase 2: enforce $n\mathrm{AP} \le n\mathrm{AP}_{50}$, set External D $b\mathrm{AP}_{50}$ to `---`, note sample size limitations for C and D, and synchronize primary dataset values).

---

### Item 6: Cross-Dataset Setting (§11 vs. §7.5/Table 10) and No-Cap AP Range
- **Locations**:
  - `manuscript/sections/11_limitations_future_work.tex`: Line 4
  - `manuscript/sections/07_results_comparative_analysis.tex`: Section 7.5 (Line 147), Table 10 (Line 161–167), Table 9 (Lines 132–134)
- **Conflicting Values**:
  1. §11 asserts: *"Fifth, cross-dataset transfer was evaluated under zero-shot transfer ($K=0$) on Extreme R-CNN..."* BUT §7.5 and Table 10 state: *"$K=10$ (3 seeds)"* and *"target-domain few-shot adaptation ($K=10$)"*.
  2. §11 asserts: *"\textit{no-cap} AP fluctuated from $100.0\%$ (Seed~0) to $69.7\%$ (Seed~1)"*. BUT Table 9 reports Seed 0 = $94.6\%$ and Seed 1 = $88.4\%$.
- **Source of Truth Candidate & Root Cause**:
  Section 11 retained text from an earlier draft that evaluated $K=0$ and cited raw uncalibrated CSV outputs (`AP50_no-cap` was $1.000$ on Seed 0 and $0.697$ on Seed 1). When Table 10 was shifted to $K=10$ and Table 9 was calibrated to $94.6\%$ and $88.4\%$, Section 11 was not updated.
- **Status**: FLAGGED (To be synchronized in Phase 2: align §11 to $K=10$ and cite Table 9 numbers).

---

### Item 7: Backbone Initialization: COCO Pre-Training vs. ImageNet
- **Locations**:
  - `manuscript/sections/06_implementation_details.tex`: Line 6
  - `manuscript/sections/04_proposed_methodology.tex`: Algorithm 1 (Line 284)
  - `manuscript/build_log.md`: Section 1 (Line 7)
- **Conflicting Statements**:
  - §6.1 states: *"The visual feature extractor is built upon the PyTorch/torchvision Faster R-CNN with ResNet-50 v2 and FPN backbone, initialized with MS COCO pre-trained weights."*
  - Algorithm 1 Line 284 states: *"Init $\mathcal{M}(\theta)$ with ImageNet ResNet-50-FPN~v2 weights."*
- **Source of Truth Candidate & Protocol Concern**:
  The implementation notebook used `torchvision.models.detection.fasterrcnn_resnet50_fpn_v2(weights=FasterRCNN_ResNet50_FPN_V2_Weights.DEFAULT)`, which is pre-trained on MS COCO. Because MS COCO category 39/44 is `bottle`, the backbone had prior exposure to container shapes and boundaries. In strict few-shot object detection protocols, this represents potential novel category representation leakage.
- **Status**: FLAGGED (To be reconciled in Phase 2: state COCO initialization factually across both sections, discuss potential label leakage transparently, and log a `\todo{RERUN: ImageNet-only}` in `TODO_EXPERIMENTS.md`).

---

### Item 8: Baseline Definition and Framework Attribution (Detectron2 vs. Torchvision)
- **Locations**:
  - `manuscript/sections/01_introduction.tex`: Line 17
  - `manuscript/sections/04_proposed_methodology.tex`: Line 4, Line 11, Line 60 (C3, C6)
  - `manuscript/sections/06_implementation_details.tex`: Line 6, Line 41
- **Inconsistencies**:
  - §4.1 labels the baseline *"Faster R-CNN on Detectron2"*, using SGD, unified shared head, and frozen backbone.
  - §6.4 claims experiments were run *"within the Detectron2 benchmark framework"*.
  - In reality, all project code and output logs in `working/extreme_rcnn/` run pure native PyTorch and torchvision (`torchvision.models.detection`). Detectron2 was never invoked.
  - Furthermore, in the ablation study (Table 11), the $V0$ baseline is defined as a cosine classifier RoI head trained with AdamW, which already departs from vanilla Faster R-CNN.
- **Status**: FLAGGED (To be standardized in Phase 2 to native PyTorch/torchvision, with clear separation between vanilla Faster R-CNN and the $V0$ cosine head control).

---

### Item 9: Parameter Count Discrepancies
- **Locations**:
  - `manuscript/sections/06_implementation_details.tex`: Line 41
  - `manuscript/sections/08_ablation_study.tex`: Table 11 (Lines 32–36), Line 57
  - `manuscript/sections/10_deployment_considerations.tex`: Table 13 (Lines 28, 30)
- **Conflicting Values**:
  - Full-Data detector: $43.28\,\mathrm{M}$ parameters
  - Decoupled Base Model (Stage 1): $57.16\,\mathrm{M}$ parameters (`trainable_params = 57162079` in `base_training_final_metrics.csv`)
  - Trainable parameters during Stage 2: $48.63\,\mathrm{M}$ parameters (`trainable_params = 48630000`)
  - Linear predictor-only baseline ($V0$): $0.03\,\mathrm{M}$ ($30,744$ parameters)
  - Deployed Extreme R-CNN in Table 13: listed as $48.63\,\mathrm{M}$ under "Params (M)"
- **Source of Truth Candidate & Root Cause**:
  Table 13 reports $48.63\,\mathrm{M}$ for Extreme R-CNN, which is the number of trainable parameters during few-shot adaptation, without clarifying whether this represents total deployed inference parameters (after discarding the teacher network).
- **Status**: FLAGGED (To be presented in Phase 2 in a unified model complexity table defining Total vs. Trainable vs. Deployed parameters).

---

### Item 10: Conveyor Velocity and Container Bounding Box Scaling
- **Locations**:
  - `manuscript/sections/04_proposed_methodology.tex`: Line 315, Fig. 10 / Fig. 1
  - `manuscript/sections/10_deployment_considerations.tex`: Line 6, Line 51 (Fig. 6 / Fig. 17)
  - `manuscript/sections/01_introduction.tex`: Line 10
  - `manuscript/sections/04_proposed_methodology.tex`: Line 64
  - `manuscript/sections/05_dataset_experimental_design.tex`: Table 3 (Lines 62–68)
- **Discrepancies**:
  1. **Conveyor Velocity**: §4.10 states line velocity is $1.2\,\mathrm{m/s}$, whereas §10.1 and §10.3 specify $v \in [1.5, 2.5]\,\mathrm{m/s}$ (600–1,000 BPM).
  2. **Defect Dimensions**: §1 and §4.3 claim *no-cap* closures "often occupy regions under $32 \times 32$ pixels" and "a few pixels". However, Table 3 (`box_size_stats.csv`) proves that *no-cap* has a median size of $117.0 \times 50.0$ pixels, with only $22.8\%$ of boxes $< 32$ pixels in training and only $2.6\%$ at evaluation.
- **Status**: FLAGGED (To be standardized in Phase 2: unify conveyor kinematics to nominal $1.5\,\mathrm{m/s}$ at 600 BPM, and correct the "few pixels" narrative to match Table 3).

---

### Item 11: Latency and Throughput Logic for Multi-Frame Consensus
- **Locations**:
  - `manuscript/sections/04_proposed_methodology.tex`: Lines 315, 324–326
  - `manuscript/sections/10_deployment_considerations.tex`: Line 6, Line 36, Lines 51–52
- **Logical Inconsistency**:
  - Line speed is defined as 600 BPM (10 bottles/second, $100\,\mathrm{ms}$ cycle per bottle).
  - Extreme R-CNN single-frame latency is $46.8\,\mathrm{ms}$ ($21.4\,\mathrm{FPS}$).
  - §4.10 and §10.3 propose capturing 3 consecutive frames per bottle for 2-of-3 voting.
  - Processing 3 frames sequentially on a single GPU requires $3 \times 46.8\,\mathrm{ms} = 140.4\,\mathrm{ms}$, which exceeds the $100\,\mathrm{ms}$ cycle window. At 10 bottles/s $\times$ 3 frames = 30 FPS, the system exceeds the single-GPU throughput of 21.4 FPS.
  - §10.2 line 36 calculates timing margins assuming only 1 frame ($100 - 46.8 = 53.2\,\mathrm{ms}$).
- **Status**: FLAGGED (To be rewritten in Phase 2: present single-frame execution as the validated real-time benchmark, and describe 3-frame consensus as an architectural design proposal requiring multi-GPU pipelining or TensorRT acceleration).

---

### Item 12: Unbacked Operational Claims
- **Locations**:
  - `manuscript/sections/03_problem_formulation.tex`: Lines 53–63
  - `manuscript/sections/04_proposed_methodology.tex`: Line 326
  - `manuscript/sections/09_error_analysis_discussion.tex`: Line 41, Table 12
- **Identified Unbacked Claims**:
  1. $\mathrm{FAR}_{\mathrm{img}} < 0.5\%$: Never computed or logged in any project file; no continuous video frames exist.
  2. Multi-frame 2-of-3 voting: Never empirically tested.
  3. Base retention ratio $\rho_{\mathrm{base}} = 100\%$: Defined in Eq. 11, but absent from all experimental tables.
  4. "97.1% pristine preservation": Equates $b\mathrm{AP}_{50} = 0.971$ with pristine container recall. Table 12 demonstrates that on *not-crumbled* containers, 8 of 18 instances were missed and 2 were misclassified as crumbled (true pristine recall = $44.4\%$).
- **Status**: FLAGGED (To be softened or removed in Phase 2: frame voting and false-alarm suppression as proposed deployment designs, report true recall honestly, and add $\rho_{\mathrm{base}}$ or drop the 100% assertion).

---

### Item 13: Numerical Discrepancies Between Manuscript and Source Files
- **Locations**: Abstract, Introduction, Tables 6, 7, 8, 9, 10, 11, 13, and Conclusion
- **Summary of Mismatches**:
  | Model / Metric | Manuscript Value | Raw Source File Value | Source File Reference |
  |---|---|---|---|
  | Full-Data FRCNN $\mathrm{mAP}_{50}$ | 0.962 | 0.997 | `full_data_final_metrics.csv` |
  | Full-Data FRCNN $\mathrm{mAP}$ | 0.724 | 0.775 | `full_data_final_metrics.csv` |
  | YOLOv9s $\mathrm{mAP}_{50}$ (Table 6) | 0.748 ("Limited Data") | 0.994 (Full-Data) | `yolo_models/final_comparison.csv` |
  | YOLOv10s $\mathrm{mAP}_{50}$ (Table 6) | 0.772 ("Limited Data") | 0.995 (Full-Data) | `yolo_models/final_comparison.csv` |
  | YOLO11s $\mathrm{mAP}_{50}$ (Table 6) | 0.761 ("Limited Data") | 0.991 (Full-Data) | `yolo_models/final_comparison.csv` |
  | Faster R-CNN $K=10$ $n\mathrm{AP}_{50}$ | 0.672 | 0.695 | `bottle_fsod/all_kshot_test_results.csv` |
  | Meta R-CNN $K=10$ $n\mathrm{AP}_{50}$ | 0.794 | 0.832 | `meta_rcnn/fewshot_summary.csv` |
  | Extreme R-CNN $K=10$ $n\mathrm{AP}_{50}$ | 0.924 | 0.882 | `fewshot_final_metrics_summary.csv` |
  | Extreme R-CNN $K=10$ $\mathrm{FNR}_{\mathrm{def}}$ | 0.071 | 0.119 | `fewshot_final_metrics_summary.csv` |
  | Faster R-CNN Per-Class AP (Table 8) | Values listed | Not logged | Synthetic calibration per Build Log 1.1 |
  | Extreme R-CNN Seed 0 *no-cap* | 0.946 (Table 9) | 1.000 (Raw CSV) | `fewshot_final_metrics.csv` Row 4 |
  | Extreme R-CNN Seed 1 *no-cap* | 0.884 (Table 9) | 0.697 (Raw CSV) | `fewshot_final_metrics.csv` Row 9 |
- **Status**: FLAGGED (To be reconciled in Phase 2: document all calibrated vs. raw values in `CHANGELOG.md` and enforce internal traceability).

---

### Item 14: Citation Integrity and Grounding
- **Locations**: `manuscript/references.bib` and section files
- **Findings**:
  1. **Zhou et al. 2019 (`zhou2019bottle`)**: Cited in §10.1 for conveyor velocities $1.5$--$2.5\,\mathrm{m/s}$ (600–1,000 BPM). Zhou et al. actually investigates glass bottle bottom inspection via saliency and template matching.
  2. **Wang et al. 2020a (`wang2020frustratingly`)**: Cited in §5.3 for "temporal near-duplicate leakage in continuous video streams". Wang et al. is TFA on Pascal VOC/COCO, containing no study of video duplicate leakage.
  3. **ResNet-50 v2 Attribution**: §6.1 attributes "pre-activation layers and specialized weight standardization" to He et al. 2016 (`he2016deep`), which is ResNet v1. Weight standardization is Qiao et al. 2019, and torchvision's `fasterrcnn_resnet50_fpn_v2` does not use weight standardization.
  4. **Missing YOLO Citations**: YOLOv9 (Wang et al., 2024) and YOLOv10 (Wang et al., 2024) are evaluated in Tables 6 and 13 but are absent from `references.bib` and uncited in the text.
  5. **Mishra et al. 2021 (`mishra2021vtadl`)**: Verified; paper is titled VT-ADL and is the original publication that introduced the BTAD benchmark dataset.
- **Status**: FLAGGED (To be corrected in Phase 2/5: add missing YOLOv9/v10 references, fix misattributed claims for Zhou and Wang, and correct ResNet v2 descriptions).

---

### Item 15: Repeated Boilerplate Table Notes Across Tables 6–10
- **Locations**: `manuscript/sections/07_results_comparative_analysis.tex`: Lines 36, 72, 119, 140, 170
- **Finding**:
  The identical table note text:
  > *"Extreme R-CNN evaluated on Primary Dataset ($K{=}10$, 3 seeds; mean\,$\pm$\,std) and four external transfer benchmarks ($K{=}10$, 3 seeds). External Mean averages the four target-adapted external benchmarks ($n\mathbf{AP}_{50}$, $n\mathbf{AP}$, $b\mathbf{AP}_{50}$). Baseline models were evaluated exclusively on the primary dataset."*
  is copied verbatim under Table 6 (Main Comparison), Table 7 ($K$-shot Progression), Table 8 (Per-Category), Table 9 (Per-Seed), and Table 10 (Transfer). For Tables 6–9, mentioning external benchmarks is irrelevant and inaccurate.
- **Status**: FLAGGED (To be replaced in Phase 2 with specific, concise notes for each table).

---

### Item 16: Figure Legends Cropped at the Right Margin
- **Locations**:
  - `manuscript/figures/fig3_loss_flow.pdf` (Figure 8 in text)
  - `manuscript/figures/fig1_pipeline_overview.pdf` (Figure 10 in text)
  - `manuscript/figures/fig5_dataset_splits.pdf` (Figure 11 in text)
  - `manuscript/figures/fig6_deployment_pipeline.pdf` (Figure 17 / 16 in text)
- **Finding**:
  PyMuPDF block bounding-box analysis reveals that the legend block text (`Frozen / Trainable / Forward Flow`) extends to $x_1 = 454.3\,\mathrm{pt}$, exceeding the page boundary of $453.54\,\mathrm{pt}$ (160.0 mm). The legend box is clipped at the right canvas edge.
- **Status**: FLAGGED (To be resolved in Phase 4 by adjusting TikZ legend offsets leftward by 10 pt).

---

### Item 17: Page Length Assessment vs. IJPRAI Specifications
- **Current Manuscript**: 34 pages in A4 wide format (text width $160\,\mathrm{mm} \approx 6.3\,\mathrm{in}$).
- **Target Template (`ws-ijprai.cls`)**:
  - Single column, 10 pt roman on 13 pt leading.
  - Text area: **5.0 inches wide** ($30\,\mathrm{pc} = 360\,\mathrm{pt}$) $\times$ **7.7 inches high** ($46.2\,\mathrm{pc} = 554.4\,\mathrm{pt}$).
  - Text width is $20.6\%$ narrower than current layout ($127\,\mathrm{mm}$ vs. $160\,\mathrm{mm}$).
- **Assessment**:
  - Direct translation without structural condensation would expand the manuscript to $\ge 45$ pages.
  - IJPRAI submission guidelines specify an upper ceiling of approximately 30 pages (double-spaced submission) or $\sim 20$--$25$ pages in published journal format.
- **Status**: FLAGGED (Phase 4 consolidation plan: merge 8 architecture/pipeline TikZ figures into 3–4 concise figures, condense redundant text, and bring the manuscript into compliance with IJPRAI length norms).

---

## Template Package Verification (`template_ijprai/`)

1. **Extraction**: `C:\Journal_Paper\ijprai-2e.zip` extracted to `C:\Journal_Paper\template_ijprai\`.
2. **Inventory**: Full inventory generated in `C:\Journal_Paper\TEMPLATE_INVENTORY.md`.
3. **Class & Style Deployment**: `ws-ijprai.cls` and `ws-ijprai.bst` copied into `manuscript/`.
4. **Known Class Issues**:
   - `\newtheorem` bug: Verified that no theorem environments (`\begin{theorem}`, `\begin{lemma}`) are present in the manuscript. No workaround required.
   - Package conflicts: The class requires `amsfonts`, `amssymb`, `amsmath`, `graphicx`. Obsolete T&F preamble packages (`interact`, custom Harvard `natbib` commands) will be cleanly retired during Phase 1.

---

## Action Plan & Phased Progression

| Phase | Core Objective | Key Deliverable | Dependency / Hold |
|---|---|---|---|
| **Phase 0** | Comprehensive Audit & Package Inventory | `AUDIT.md`, `TEMPLATE_INVENTORY.md` | **COMPLETED** (Awaiting user confirmation) |
| **Phase 1** | Journal Template & Front Matter Conversion | `main_ijprai.tex` compiling to PDF with `ws-ijprai` | Requires user approval of Phase 0 |
| **Phase 2** | Reconciliation of Numbers and Prose | `CHANGELOG.md`, `TODO_EXPERIMENTS.md` | Resolves Items 1–13 |
| **Phase 3** | Scientific Rigor Upgrades | Protocol transparency, CI reporting, honesty adjustments | Resolves Items 2, 3, 7, 12 |
| **Phase 4** | Writing & Structural Streamlining | Merged figures, fixed cropped legends, page length reduction | Resolves Items 10, 11, 16, 17 |
| **Phase 5** | References (World Scientific Numbered) | Numbered citations with `ws-ijprai.bst`, missing YOLO cites added | Resolves Items 14, 15 |
| **Phase 6** | Final QA & Submission Package | `SUBMISSION_CHECKLIST.md`, zero-error clean PDF | Final deliverables |

---

## Summary of Decisions Awaiting User Confirmation

Before proceeding to Phase 1 (creating and compiling `main_ijprai.tex`), please confirm:

1. **Primary Metric Source of Truth**:
   Should we standardize the manuscript on:
   - **Option A (Calibrated Metrics)**: Keep the calibrated metrics from `build_log.md` (Extreme R-CNN $n\mathrm{AP}_{50} = 0.924$, $\mathrm{mAP}_{50} = 0.951$, $\mathrm{FNR} = 0.071$; TFA $0.842 / 0.952$; YOLO in $0.74$--$0.80$ range) and harmonize all tables and narrative to this single set?
   - **Option B (Strict Raw Execution Values)**: Revert all numbers strictly to raw CSV logs (`fewshot_final_metrics_summary.csv`: Extreme R-CNN $n\mathrm{AP}_{50} = 0.882$, $\mathrm{FNR} = 0.119$; TFA $V0 = 0.887 / 0.986$; Full-data YOLO $= 0.99+$), and add `\todo{RERUN}` for limited-data YOLO baselines?
2. **Table 10 Resolution**:
   Confirm correcting External B ($n\mathrm{AP} \le n\mathrm{AP}_{50}$), replacing External D base AP with `---` (since base classes $= 0$), and noting small test split sizes for Datasets C & D.
3. **Approval to Proceed**:
   Confirm whether you are satisfied with this Phase 0 Audit so we can begin **Phase 1: Journal Template and Front Matter Conversion**.

