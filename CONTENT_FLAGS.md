# CONTENT FLAGS AND SCIENTIFIC HONESTY REPORT

**Manuscript:** Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection  
**Target Journal:** *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
**Date:** November 6, 2026  

---

## 1. Experimental Conditions and Data Gaps

### Flag 1: Table 7 Trajectory Support Scales ($K$)
- **Observation:** Table 7 reports Faster R-CNN across $K \in \{1, 5, 10, 15\}$, Meta R-CNN across $K \in \{1, 5, 10\}$, and Extreme R-CNN exclusively at $K = 10$.
- **Source Verification:** In the original research experiments, Extreme R-CNN was evaluated at the primary few-shot benchmark protocol ($K=10$, 3 seeds). Trajectory sweeps for Extreme R-CNN at $K=1, 5, 15$ were not executed in the research pipeline.
- **Editorial Action:** In compliance with Rule 1 (Never Fabricate), no synthetic values were added. Table 7 and its accompanying note explicitly state: *"Extreme R-CNN was evaluated at the standard few-shot inspection protocol ($K{=}10$); Meta R-CNN was evaluated at $K \in \{1, 5, 10\}$."*

### Flag 2: Table 10 External Benchmark Replication
- **Observation:** External Datasets A--D report single-run target adaptation metrics without standard deviations ($\pm$), whereas the Primary Dataset reports mean $\pm$ std over 3 seeds.
- **Source Verification:** Inspection of `results_newdataset/` confirmed that external transfer evaluations were conducted as single consolidated test runs on the external corpora.
- **Editorial Action:** The column header was corrected from the misleading *"$K{=}10$ (3 seeds)"* to *"$K{=}10$ (Target)"*, and the table note was updated to explicitly clarify: *"External datasets A--D are evaluated under target-domain few-shot adaptation without multi-seed sampling."*

### Flag 3: External Dataset C Test Split Size ($N=4$)
- **Observation:** External Dataset C contains only 4 test images ($N=4$, 8 annotations).
- **Source Verification:** Confirmed by `crashed-bottle-detection/metrics_summary.json`.
- **Editorial Action:** Flagged with dagger ($^{\dagger}$) and explicit note in Table 5 and Table 10: *"External Dataset C ($N=4$ test images) represents an exploratory small-sample split."*

### Flag 4: External Dataset D Zero Base Categories
- **Observation:** External Dataset D reports $b\text{AP}_{50}$ as undefined (`---`).
- **Source Verification:** Confirmed by `crushed-bottles/class_mapping.json` (contains only crushed containers, 0 base classes).
- **Editorial Action:** Flagged with double dagger ($^{\ddagger}$) and explicit note in Table 5 and Table 10: *"External Dataset D contains 0 base classes, so $b\mathrm{AP}_{50}$ is undefined. External Mean for $b\mathrm{AP}_{50}$ averages only the 3 datasets with base classes (A, B, C)."*

---

## 2. Terminology and Conceptual Honesty

### Flag 5: Backbone Initialization and COCO Pre-Training
- **Location:** Section 6.1 and Algorithm 1, line 2.
- **Observation:** The backbone uses torchvision's ResNet-50-FPN v2 weights pre-trained on MS COCO. Because MS COCO contains a `bottle` category, this represents potential pre-training overlap.
- **Editorial Action:** Explicit disclosure was added in Section 6.1: *"The visual feature extractor is initialized with torchvision ResNet-50-FPN v2 weights pre-trained on MS COCO... Because MS COCO contains a generic 'bottle' class, we transparently disclose this pre-training initialization. In our industrial setup, all classes are domain-specific packaging components (cap, label, not-crumbled) and fine-grained industrial defects (no-cap, crumbled) that require specialized spatial localization rather than coarse categorical recognition."*

### Flag 6: Baseline Zero-Std FNR Value ($17.86\% \pm 0.0\%$)
- **Location:** Table 6, Table 11, Section 7.1.
- **Observation:** The TFA baseline exhibits an FNR of exactly $0.179 \pm 0.000$ across all 3 seeds.
- **Source Verification:** In `working/extreme_rcnn/outputs/confusion_matrices.csv`, across all three seeds, TFA consistently missed exactly 5 out of 28 test defect instances (Seed 0: 4 no-cap, 1 crumbled; Seed 1: 4 no-cap, 1 crumbled; Seed 2: 3 no-cap, 2 crumbled), yielding identical $5/28 = 17.86\%$ defect escapes despite differing continuous AP metrics.
- **Editorial Action:** Fully explained in Section 7.1 to prevent review board suspicion of a hardcoded or duplicated result.
