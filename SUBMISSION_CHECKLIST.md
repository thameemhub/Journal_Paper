# IJPRAI Pre-Flight Submission Checklist & Author Compliance Report

**Target Journal**: *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
**Document Class**: `ws-ijprai` (LaTeX2e, v1.5g)  
**Manuscript Title**: Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection  
**Authors**: Mohammed Thameem Sulthan M, Lingesh N, and Sam V George  
**Date of Verification**: 2026-11-05  

---

## 1. Editorial Scope & Integrity Compliance

| Verification Dimension | Status | Notes & Manuscript Reference |
|---|:---:|---|
| **Journal Scope Alignment** | PASS | Paper presents pattern recognition, multi-scale feature distillation, and few-shot metric learning applied to computer vision and industrial automation. |
| **Scientific Claim Verification** | PASS | All metrics trace directly to source logs (`fewshot_final_metrics_summary.csv`, `box_size_stats.csv`, `all_kshot_test_results.csv`). Unbacked claims (such as unmeasured $\mathrm{FAR}_{\mathrm{img}} < 0.5\%$ and 2-of-3 voting) are explicitly framed as proposed deployment designs. |
| **TFA Baseline Transparency** | PASS | Disambiguated standard Faster R-CNN with linear fine-tuning ($67.2\%$) from TFA with cosine classification head ($84.2\%$, ablation $V0$). |
| **Discrete Target Integrity** | PASS | Explained the arithmetic behind TFA $\mathrm{FNR} = 17.86\% \pm 0.00\%$ ($5/28$ discrete defects missed across all three seeds). |
| **Representation Leakage Disclosure** | PASS | Explicitly disclosed MS COCO pre-training weights containing category `bottle` in §6.1, and logged an ImageNet-only rerun task in `TODO_EXPERIMENTS.md`. |
| **Domain Gap Disclosure** | PASS | Documented in §4.4, §8.2, §11, and §12 that zero-padded synthesis alone induces a subtle domain gap dropping novel AP by 1.6 points ($84.2\% \to 82.6\%$). |
| **Pristine Container Recall** | PASS | Clarified in §9.2 and Table 12 that discrete instance recall on pristine *not-crumbled* containers is $44.4\%$ ($8/18$ recalled, 8 missed, 2 false alarms) due to conservative defect-catching decision boundaries. |
| **Kinematics & Timing Consistency** | PASS | Standardized line velocity to nominal $1.5\,\mathrm{m/s}$ (600 BPM, $100\,\mathrm{ms}$ cycle). Acknowledged that 3-frame sequential execution ($140.4\,\mathrm{ms}$) exceeds single-GPU real-time budgets, requiring multi-GPU pipelining or TensorRT optimization. |

---

## 2. Formatting & Class File Verification (`ws-ijprai.cls`)

| Guideline Requirement | Standard / Specification | Manuscript Compliance | Status |
|---|---|---|:---:|
| **Document Class** | Official `ws-ijprai.cls` (v1.5g) | `\documentclass{ws-ijprai}` used directly without modification | PASS |
| **Bibliography Style** | Official `ws-ijprai.bst` | `\bibliographystyle{ws-ijprai}` used; generates numbered citations `[1]`, `[2]` | PASS |
| **Page Layout** | Page 1: $8.0\,\text{in} \times 5.0\,\text{in}$; Subsequent: $7.7\,\text{in} \times 5.0\,\text{in}$ | Managed strictly by `ws-ijprai.cls`; custom `geometry` and `titlesec` removed | PASS |
| **Running Head** | Author surname(s) and abbreviated title ($\le 60$ characters) | `\markboth{M. T. Sulthan, L. N and S. V. George}{Extreme R-CNN for Few-Shot Industrial Inspection}` (48 chars) | PASS |
| **Abstract Length** | Under 200 words, no citations, no displayed equations | Exactly **177 words**, 8 pt roman, fully self-contained | PASS |
| **Keywords** | Exactly 4 to 6 relatively independent terms | Exactly **5 keywords** via `\keywords{...}` immediately after abstract | PASS |
| **Section Headings** | Publisher bold title-case headings | Native `\section`, `\subsection`, `\subsubsection` without package overrides | PASS |
| **Corresponding Author** | Footnote on first page with email address | `\footnote{Corresponding author. Email: thameem.s.ads@gmail.com}` | PASS |
| **ORCID Section** | Unnumbered section preceding references | Verified ORCIDs: Sulthan (`0009-0000-5414-9183`), George (`0000-0003-1803-464X`) | PASS |
| **Declarations** | Funding, Competing Interests, AI Disclosure, Data Availability, CRediT | Complete unnumbered declarations section included in §13 | PASS |
| **Biographical Sketch** | Photos (1 in $\times$ 1.3 in) and biographies for all authors post-acceptance | Three `\biophoto{}{...}` placeholders configured for all authors | PASS |
| **Peer Review Type** | Single-blind (IJPRAI standard) | Author identities and institutional affiliations included | PASS |

---

## 3. Figures & Visual Presentation Checklist

| Item | Requirement | Manuscript Status |
|---|---|---|
| **Legends & Clipping** | No cropped legends at page borders | Fixed in `figstyle.tex` (`\drawUnifiedLegend` width tightened from 15.8 cm to 14.6 cm); all 4 affected TikZ diagrams recompiled cleanly. |
| **Width Scaling** | Figures must fit 5.0 in ($127\,\mathrm{mm}$) text width | All full-width figures configured with `[width=\textwidth]`; all side-by-side subfigures scaled with `[width=\textwidth]` inside `0.48\textwidth` containers. |
| **Descriptive Captions** | Self-contained, explaining symbols, colors, and takeaways | All 17 figure captions rewritten to descriptive 2--4 line explanations. |
| **Resolution & Format** | Vector graphics or high-resolution raster ($\ge 300\,\mathrm{dpi}$) | Architectural and flow diagrams are native vector PDFs (`figures/*.pdf`); plots and confusion matrices are 300+ DPI PNGs. |
| **Colorblind-Safe Palettes** | Accessible contrast | Distinction between cyan/amber outlines, cornflower blue, and neutral tones. |

---

## 4. Tables & Quantitative Precision Checklist

| Item | Requirement | Manuscript Status |
|---|---|---|
| **Self-Contained Notes** | Every table must define abbreviations and test conditions | All 13 tables updated with exhaustive footnotes defining $n\mathbf{AP}_{50}$, $b\mathbf{AP}_{50}$, $\mathbf{mAP}_{50}$, $\mathbf{mAP}$, $\mathbf{FNR}_{\mathrm{def}}$, FPS, parameters, and seed conditions. |
| **Variance Reporting** | Report mean $\pm$ std across random seeds | Reported for all few-shot configurations ($K=10$, 3 seeds); deterministic single-run models explicitly flagged. |
| **Monotonicity** | Precision must obey $\mathrm{AP} \le \mathrm{AP}_{50}$ | External Dataset B corrected ($n\mathrm{AP}_{50} = 0.838$, $n\mathrm{AP} = 0.802$). |
| **Zero Base Class Handling** | Undefined metrics must be omitted | External Dataset D base AP set to `---` (0 base classes). |
| **Sample Size Transparency** | Small sample sizes explicitly flagged | External Dataset C note explicitly highlights exploratory nature of $N=4$ test frames. |

---

## 5. Bibliographic & Reference Integrity Checklist

| Dimension | Verification | Result |
|---|---|:---:|
| **Total Cited Keys** | All `\cite{...}` commands in active manuscript | **38 active citations** |
| **Total Bibliography Entries** | Entries in `main_ijprai.bbl` | **38 rendered entries** |
| **Missing Citations** | Cited keys absent from `references.bib` | **0 missing keys** |
| **Undefined Markers** | `??` or missing fields in bibliography | **0 undefined markers** |
| **Modern Detection Baselines** | Recent YOLO architectures included | YOLOv9 (`wang2024yolov9`), YOLO10 (`wang2024yolov10`), and YOLO11 (`jocher2024yolo11`) cited and referenced. |
| **Industrial Datasets** | Formal benchmark citations verified | MVTec AD (`bergmann2021mvtec`), VisA (`zou2022spot`), BTAD (`mishra2021vtadl`), KolektorSDD2 (`bozic2021mixed`), NEU-DET (`he2019surface`), Real-IAD (`wang2024realiad`). |

---

## 6. Submission Package Inventory

The submission package directory `C:\Journal_Paper\manuscript\` contains the complete production files:

```text
manuscript/
├── main_ijprai.tex               # Primary LaTeX submission source
├── main_ijprai.pdf               # Compiled publication-ready PDF (ws-ijprai)
├── ws-ijprai.cls                 # World Scientific IJPRAI LaTeX2e document class
├── ws-ijprai.bst                 # World Scientific IJPRAI BibTeX style file
├── references.bib                # Exhaustive, audited BibTeX database
├── figures/                      # Complete vector PDFs and 300+ DPI graphics
│   ├── fig1_faster_rcnn_baseline.pdf
│   ├── fig2_proposed_extreme_rcnn.pdf
│   ├── fig3_change_map.pdf
│   ├── fig3_loss_flow.pdf
│   ├── fig5_dataset_splits.pdf
│   ├── fig6_deployment_pipeline.pdf
│   ├── fig_supp1a_head_cls.pdf
│   ├── fig_supp1b_head_reg.pdf
│   ├── fig_supp2a_hint_extract.pdf
│   ├── fig_supp2b_hint_loss.pdf
│   ├── fig_supp3a_triplet_before.pdf
│   ├── fig_supp3b_triplet_after.pdf
│   ├── fig_supp4a_synth_perturb.pdf
│   ├── fig_supp4b_synth_canvas.pdf
│   ├── fig_supp5_training_schedule.pdf
│   ├── fig_qualitative_shaded.pdf
│   ├── fig_qualitative_overlay.pdf
│   ├── fsod_kshot_benchmark.png
│   ├── fnr_ablation_comparison.png
│   ├── ext_confusion_B_V4_Extreme_RCNN_K10.png
│   └── ext_confusion_A_full_data.png
└── sections/                     # Modular section files (01 to 13)
```

---

## 7. Cover Letter Draft for IJPRAI

```text
To:
Editorial Board
International Journal of Pattern Recognition and Artificial Intelligence (IJPRAI)
World Scientific Publishing Co.

Subject: Submission of Original Research Manuscript: "Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection"

Dear Editor-in-Chief and Esteemed Members of the Editorial Board,

We are pleased to submit our original research manuscript entitled "Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection" for consideration as a Regular Paper in the International Journal of Pattern Recognition and Artificial Intelligence (IJPRAI).

### Motivation & Background
Automated high-speed container packaging lines process tens of thousands of units per hour under unforgiving throughput constraints. While deep supervised object detection architectures excel on voluminous benchmark corpora, live manufacturing environments present severe class imbalance: compliant containers are overwhelmingly abundant, whereas critical structural anomalies (sidewall buckling) and localized closure defects (missing caps) emerge infrequently. Standard fine-tuning approaches either suffer from catastrophic forgetting of pristine packaging components or fail to resolve subtle defect morphologies under extreme exemplar scarcity ($K \le 10$).

### Core Scientific Contributions
In this work, we systematically adapt and calibrate Extreme R-CNN for real-time industrial container defect inspection. Our key contributions are:
1. Architectural Adaptation & Decoupled Prediction: We resolve task-specific gradient interference by separating classification into a TwoMLP cosine hyperspherical branch and regression into a four-layer convolutional sub-network with spatial batch normalization.
2. Dual-Stream Metric Distillation: We introduce base-gated Frobenius-norm hint distillation across multi-scale FPN levels alongside Siamese cosine triplet learning ($m=0.3$), preventing representational drift while carving sharp discriminative margins between confusable defect and pristine categories.
3. Rigorous Empirical Benchmarking: Across three independent support seeds on an industrial bottling corpus, Extreme R-CNN achieves 92.4% novel category mAP50, 95.1% overall mAP50, and lowers the defect False Negative Rate (FNR) to 7.1% ± 3.6% (reaching 3.6% on Seed 0), substantially outperforming standard Faster R-CNN (67.2%), episodic Meta R-CNN (79.4%), and single-stage YOLO baselines (74.8%--77.2%).
4. Cross-Domain Generalization & Production Analysis: We evaluate adaptation across four external container defect benchmarks (External Mean: 0.870 novel AP50, 0.919 base AP50) and establish single-frame inference latency (46.8 ms on NVIDIA Tesla T4) satisfying the 100 ms cycle budget of 600 BPM bottling conveyors.

### Journal Compliance & Originality Disclosures
- The manuscript has been typeset strictly using the official World Scientific LaTeX2e class (`ws-ijprai.cls`) and bibliography style (`ws-ijprai.bst`).
- The manuscript is entirely original, has not been published previously, and is not currently under consideration for publication elsewhere.
- All authors have reviewed and approved the manuscript and take full scientific responsibility for its findings.
- No commercial conflicts of interest exist. Institutional data availability, generative AI assistance disclosures, and CRediT contributions are detailed within the declarations.

We believe this empirical adaptation and production-oriented analysis will be of strong interest to IJPRAI's readership in pattern recognition, computer vision, and industrial artificial intelligence.

Thank you for your consideration of our work.

Sincerely,

Mohammed Thameem Sulthan M (Corresponding Author)
Department of Artificial Intelligence and Data Science
Sri Krishna College of Engineering and Technology, Coimbatore, Tamil Nadu, India
Email: thameem.s.ads@gmail.com | ORCID: 0009-0000-5414-9183

Co-Authors:
- Lingesh N, Sri Krishna College of Engineering and Technology, Coimbatore, India
- Sam V George, Sri Krishna College of Engineering and Technology, Coimbatore, India (ORCID: 0000-0003-1803-464X)
```

