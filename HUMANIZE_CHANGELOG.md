# Humanization Changelog

**Target Manuscript:** `main_ijprai_humanized.tex`  
**Class:** `ws-ijprai` (World Scientific)  
**Date:** November 6, 2026  

---

## Log of Editing Rounds

*(Entries will be added round by round as each section is revised, compiled, and verified.)*

### Round 1: Abstract & Section 1 (Introduction)
- **Files Modified**: `manuscript/main_ijprai_humanized.tex` (Abstract), `manuscript/sections_humanized/01_introduction.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 53 pages).
- **Integrity Check**: 25/25 citations preserved, 13/13 refs preserved, 1/1 labels preserved, 100% numerical token match.
- **Word Count Changes**:
  - Abstract: 184 words $\to$ 181 words ($-1.6\%$).
  - Section 1 (Introduction): 680 words $\to$ 632 words ($-7.1\%$).
- **Key Edits**:
  1. *L4*: Replaced "unforgiving operational constraints" with "demanding operational requirements"; replaced "near-zero defect escape rates" with "low defect escape rates"; replaced "pristine containers" with "compliant containers".
  2. *L6*: Replaced "established remarkable success" with "proved effective"; replaced "pristine containers are overwhelmingly abundant" with "compliant containers are abundant".
  3. *L21*: Calibrated contribution bullet 3: removed unverified claim "first cross-paradigm comparison" $\to$ "Cross-Paradigm Comparison: We benchmark Extreme R-CNN ($K{=}10$) against two-stage transfer learning, episodic meta-learning, and supervised YOLO detectors on this industrial task."
  4. *L17*: Replaced "Leveraging an industrial bottling corpus" with "Using an industrial bottling corpus".
  5. *L26*: Tightened section overview into clean, direct semicolons.

### Round 2: Section 2 (Related Work) & Section 3 (Problem Formulation)
- **Files Modified**: `manuscript/sections_humanized/02_related_work.tex`, `manuscript/sections_humanized/03_problem_formulation.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 53 pages).
- **Integrity Check**:
  - Section 2: 35/35 citations, 7/7 labels, 100% numerical match.
  - Section 3: 2/2 citations, 2/2 refs, 4/4 labels. Deliberate removal of premature test results (97.1%, 17.9%, 681, 20) from formulation text.
- **Word Count Changes**:
  - Section 2 (Related Work): 728 words $\to$ 692 words ($-4.9\%$).
  - Section 3 (Problem Formulation): 730 words $\to$ 648 words ($-11.2\%$).
- **Key Edits**:
  1. *Sec 2 (L6)*: Replaced "Early paradigms were partitioned into" with "Early methods generally fell into"; replaced "established the dominant baseline paradigm" with "became a widely adopted baseline".
  2. *Sec 2 (L34)*: Split 61-word compound sentence in Research Gap into a clean enumerated list.
  3. *Sec 3 (L29)*: Replaced formulaic opener "Crucially, following rigorous FSOD standards... strictly expunged" with direct, professional statement: "Following standard FSOD protocols, all ground-truth bounding-box annotations for novel classes are removed from the base training split."
  4. *Sec 3 (L37)*: Removed premature results leakage ($b\mathrm{AP}_{50} = 97.1\%$, $17.9\%$ escapes) from the problem formulation lifecycle paragraph; replaced British "formalised" with American "formalized".
  5. *Sec 3 (L63, L65)*: Replaced "pristine test frames" with "compliant test frames"; softened "guarantees that models are assessed" to "assesses both spatial localization precision and operational defect screening performance".

### Round 3: Section 4 (Proposed Methodology)
- **File Modified**: `manuscript/sections_humanized/04_proposed_methodology.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, total pages tightened from 53 to 50).
- **Integrity Check**: 7/7 citations preserved, 34/34 refs preserved, 35/35 labels preserved. Deliberate removal of premature test results (17.9%, 7.1%, 97.1%, 16.7%, 1.2%).
- **Word Count Changes**:
  - Section 4 (Proposed Methodology): 4,022 words $\to$ 3,059 words ($-23.9\%$).
- **Key Edits**:
  1. *Elimination of 10 Mechanical Figure Narrations*: Replaced formulaic openers (`Figure N depicts in left-to-right data flow...`, `Figure N delineates...`) with direct engineering explanations and parenthetical figure pointers `(Fig.~\ref{...})`.
  2. *Removed Premature Results Leakage*: Removed previews of final test-set escape rates ($17.9\%$, $7.1\%$, $97.1\%$) from methodology descriptions; maintained theoretical motivation for decoupled heads and metric learning.
  3. *Eliminated Formulaic Transitions*: Removed repetitive instances of `Furthermore,`, `Concurrently,`, and `Consequently,` in Section 4.
  4. *Overclaim Calibration*: Replaced `guaranteeing` with `enforcing the separation condition`; replaced `strictly controlled` with `controlled`.
  5. *All Technical Core Intact*: All 8 math equations, Algorithm 1 (30 lines), Table 1 layer configurations, and change mappings \textsf{C1}--\textsf{C7} strictly preserved.

### Round 4: Section 5 (Dataset & Experimental Design) & Section 6 (Implementation Details)
- **Files Modified**: `manuscript/sections_humanized/05_dataset_experimental_design.tex`, `manuscript/sections_humanized/06_implementation_details.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 49 pages total).
- **Integrity Check**:
  - Section 5: 11/11 citations, 9/9 refs, 12/12 labels, 100% numerical match.
  - Section 6: 1/1 citations, 2/2 refs, 5/5 labels, 100% numerical match.
- **Word Count Changes**:
  - Section 5: 750 words $\to$ 700 words ($-6.7\%$).
  - Section 6: 729 words $\to$ 710 words ($-2.6\%$).
- **Key Edits**:
  1. *Sec 5 (L17)*: Replaced mechanical "Figure~\ref{fig:dataset_splits} illustrates the partitioning workflow" with "The partitioning workflow is shown in Figure~\ref{fig:dataset_splits}."
  2. *Sec 5 (L72)*: Removed promotional "pristine caps" $\to$ "intact caps"; dropped formulaic transition "Crucially," $\to$ "In particular,".
  3. *Sec 5 (L84)*: Replaced absolute "guarantees that the model receives exactly 10 instances" with calibrated "ensures that the model receives exactly 10 instances".
  4. *Sec 5 (L121)*: Standardized British "licence" to American "license".
  5. *Sec 6 (L34, L39)*: Softened "profoundly impact" and "strictly unpolluted" to direct engineering language: "directly influence" and "keeping the test set isolated during hyperparameter selection".

### Round 5: Section 7 (Results & Comparative Analysis) & Section 8 (Ablation Study)
- **Files Modified**: `manuscript/sections_humanized/07_results_comparative_analysis.tex`, `manuscript/sections_humanized/08_ablation_study.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 49 pages total).
- **Integrity Check**:
  - Section 7: 17/17 citations, 15/15 refs, 16/16 labels, 100% numerical match across all tables and prose.
  - Section 8: 1/1 citations, 9/9 refs, 10/10 labels, 100% numerical match.
- **Word Count Changes**:
  - Section 7: 910 words $\to$ 798 words ($-12.3\%$).
  - Section 8: 468 words $\to$ 420 words ($-10.3\%$).
- **Key Edits**:
  1. *Sec 7 (L17)*: Replaced inflated opening "Table~\ref{tab:main_results} presents a comprehensive quantitative comparison..." with direct presentation "Table~\ref{tab:main_results} compares the fine-tuned Extreme R-CNN against the four baseline architectures...".
  2. *Sec 7 (L28, L49)*: Replaced superlative marketing language "markedly outclasses", "outstanding stability", and "decisive margin" with measured factual observations ("substantially outperforms", "demonstrating stable performance across randomized initializations", "improves by 11.2 percentage points").
  3. *Sec 7 (L49, L70)*: Calibrated "virtually eliminates false rejections" to "reduces false rejections on compliant containers to $0.4\%$". Replaced promotional "substantiates" with "indicates".
  4. *Sec 8 (L18, L54)*: Replaced mechanical "Figure~\ref{fig:ablation_barplot} illustrates the component-wise contribution..." with direct reference "As shown in Figure~\ref{fig:ablation_barplot}...". Replaced formulaic "Crucially," with "Notably," or restructured clauses.
  5. *Preservation of All Quantitative Data*: All metric values in Tables 2--11 ($b\mathrm{AP}_{50}$, $n\mathrm{AP}_{50}$, $\mathrm{mAP}_{50}$, escape rates, false alarm rates, per-class AP) and ablation configurations A0--A5 strictly preserved.

### Round 6: Section 9 (Error Analysis & Discussion) & Section 10 (Deployment Considerations)
- **Files Modified**: `manuscript/sections_humanized/09_error_analysis_discussion.tex`, `manuscript/sections_humanized/10_deployment_considerations.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 49 pages total).
- **Integrity Check**:
  - Section 9: 0/0 citations, 8/8 refs, 9/9 labels, 100% numerical match (confusion matrices, escape rates, and pixel-level spatial counts).
  - Section 10: 1/1 citations, 5/5 refs, 6/6 labels, 100% numerical match (latencies, frame rates, cycle budgets).
- **Word Count Changes**:
  - Section 9: 705 words $\to$ 658 words ($-6.7\%$).
  - Section 10: 285 words $\to$ 282 words ($-1.1\%$).
- **Key Edits**:
  1. *Sec 9 (L68)*: Broke 130-word compound sentence into clear declarative statements; calibrated "near-zero defect escape rate" to reported Seed 0 data ($3.57\%$, 1 missed anomaly); softened unsubstantiated claim about operator psychology to standard high-throughput packaging economics.
  2. *Sec 9 (L75, L94)*: Eliminated redundant figure narration ("Figure~\ref{fig:confusion_plots} visualizes the normalized category confusion distributions for both the proposed Extreme R-CNN ($K=10$, Seed 0)...") in favor of direct discussion.
  3. *Sec 9 (L107, L120)*: Standardized terminology ("pristine" $\to$ "compliant" base containers).
  4. *Sec 10 (L49)*: Replaced banned opener "Figure~\ref{fig:rejection_pipeline} delineates the industrial deployment architecture..." with direct formulation "The conceptual deployment architecture comprises three functional stations (Fig.~\ref{fig:rejection_pipeline}):".
  5. *Sec 10 (L8, L52)*: Replaced absolute claim "eliminate ambient noise" with "reduce ambient reflections"; maintained honest disclaimer that multi-frame 2-of-3 consensus voting is an unvalidated deployment proposal awaiting empirical line trials.

### Round 7: Section 11 (Limitations & Future Work), Section 12 (Conclusion) & Captions
- **Files Modified**: `manuscript/sections_humanized/11_limitations_future_work.tex`, `manuscript/sections_humanized/12_conclusion.tex`.
- **Compile Status**: Passed (`Exit Code 0`, 0 errors, 49 pages total).
- **Integrity Check**:
  - Section 11: 0/0 citations, 1/1 refs, 1/1 labels, 100% numerical match.
  - Section 12: 0/0 citations, 0/0 refs, 1/1 labels, 100% numerical match.
  - Protected sections (`13_declarations.tex`, Biographies, Reference list) byte-identical to original.
- **Word Count Changes**:
  - Section 11: 202 words $\to$ 215 words ($+6.4\%$, broken into structured paragraphs).
  - Section 12: 217 words $\to$ 208 words ($-4.1\%$).
- **Key Edits**:
  1. *Sec 11*: Split dense 202-word single paragraph into two structured paragraphs covering methodological/scale limitations and experimental/deployment trials. Replaced "pristine" with "compliant".
  2. *Sec 12 (L6)*: Broken 54-word compound sentence into direct sentences stating measured quantitative achievements ($7.1\% \pm 3.6\%$, $92.4\% \pm 2.4\%$) without marketing hype ("delivers leading defect-escape prevention").
  3. *Sec 12 (L6)*: Removed formulaic opener "Crucially,".
  4. *Captions*: Verified and retained clean noun-phrase and single-sentence captions across all tables and figures.
  5. *Protected Sections*: Confirmed 100% byte-identity for Declarations, Tools Used, Data Availability, Funding, CRediT, and Author Biographies.
