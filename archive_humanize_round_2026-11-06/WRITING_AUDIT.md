# Manuscript Writing Style Audit (Step 0)

**Manuscript:** *Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection*  
**Target Journal:** *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
**Date:** November 6, 2026  
**Auditor:** Senior Scientific Copy Editor  
**Status:** Step 0 Complete — Awaiting User Confirmation Before Edits  

---

## 1. Pattern Counts & Habit Inventory

### 1.1 Inflated, Formulaic, and Promotional Vocabulary
| Word / Phrase | Count | Example Locations (File:Line) | Context & Planned Human Replacement |
|---|:---:|---|---|
| `delineates` | 5 | `04_method:L36`, `L86`, `L273`, `L324`; `10_deploy:L49` | Used exclusively to narrate figures (`Figure X delineates...`). Replace with `shows`, `presents`, or integrate into the technical explanation. |
| `orchestrates` | 1 | `03_problem:L37` | `"...orchestrates the progression from offline pre-training..."` $\to$ `coordinates` or `structures`. |
| `pristine` | 6 | `01_intro:L4`, `L6`, `L12`; `03_problem:L63`; `04_method:L86`; `07_results:L15` | Marketing adjective for non-defective objects. Replace with `intact`, `compliant`, or `defect-free`. |
| `unforgiving` | 1 | `01_intro:L4` | `"...unforgiving operational constraints..."` $\to$ `strict` or `demanding`. |
| `remarkable` | 1 | `01_intro:L6` | `"...established remarkable success..."` $\to$ `substantial` or cut entirely. |
| `leverages` / `leveraging` | 2 | `01_intro:L17`; `04_method:L58` | `"...leveraging an industrial bottling corpus..."` $\to$ `using` or `evaluating on`. |
| `harnesses` | 1 | `02_related:L14` | `"...harnesses multi-scale features..."` $\to$ `uses`. |
| `paradigm` | 3 | `01_intro:L21`; `02_related:L6`, `L8` | `"...dominant baseline paradigm..."` $\to$ `framework` or `method`. |
| `near-zero` | 2 | `01_intro:L4`; `09_discussion:L68` | `"...establishing a near-zero escape rate..."` $\to$ state the measured rate ($3.6\%$ or $7.1\%$). |
| `concerted` | 0 | None found | N/A |
| `synergistic` | 0 | None found | N/A |
| `robust blueprint` | 0 | None found | N/A |
| `holistic` | 0 | None found | N/A |
| `transformative` | 0 | None found | N/A |
| `outstanding` | 0 | None found | N/A |
| `honest` (adjective) | 0 | None found | N/A |
| `aggressive` | 0 | None found | N/A |

### 1.2 Transition Words Used as Sentence Openers
| Opener | Count | Example Locations (File:Line) | Planned Fix |
|---|:---:|---|---|
| `Crucially,` / `Critically,` | 3 | `03_problem:L29`; `05_dataset:L72`; `07_results:L44` | Drop or restructure; keep only where true technical conditionality exists. |
| `Furthermore,` | 2 | `04_method:L40`, `L311` | Vary transition; connect ideas directly with semicolons or conjunctions. |
| `Consequently,` | 1 | `04_method:L23` | Restructure to active consequence. |
| `Specifically,` | 2 | `03_problem:L37`; `07_results:L130` | Reduce formulaic narrowing; state the specific fact directly. |
| `Concurrently,` | 3 | `04_method:L23`, `L38`, `L64` | Overused in Section 4. Replace with `At the same time`, `In parallel`, or integrate clauses. |
| `Notably,` | 1 | `07_results:L109` | Drop or replace with concrete observation. |
| `Importantly,` | 1 | `08_ablation:L71` | Drop rhetorical emphasis; let the metric change speak. |
| `Moreover,` | 0 | None found | N/A |

### 1.3 Figure and Table Narration Patterns
There are **12 occurrences** where a paragraph begins with a mechanical description of a figure or table rather than presenting the engineering concept:
1. `04_method:L15`: `Figure~\ref{fig:faster_rcnn_baseline} depicts the baseline detector in left-to-right data flow...`
2. `04_method:L36`: `Figure~\ref{fig:proposed_architecture} delineates the adapted Extreme R-CNN architecture...`
3. `04_method:L53`: `Figure~\ref{fig:change_map} systematically aligns each operational component...`
4. `04_method:L86`: `Figure~\ref{fig:sample_synthesis} delineates the six-stage sample synthesis procedure...`
5. `04_method:L114`: `Figure~\ref{fig:head_architecture} depicts the internal topology of the decoupled detection heads...`
6. `04_method:L189`: `Figure~\ref{fig:hint_distillation_flow} illustrates the base-gated hint distillation mechanism...`
7. `04_method:L220`: `Figure~\ref{fig:triplet_space} illustrates the geometric feature space structured by...`
8. `04_method:L251`: `Figure~\ref{fig:loss_flow} illustrates the multi-task supervisory convergence across...`
9. `04_method:L273`: `Figure~\ref{fig:training_schedule} delineates the end-to-end training progression...`
10. `04_method:L324`: `Figure~\ref{fig:pipeline_overview} delineates the industrial inspection and few-shot adaptation lifecycle...`
11. `05_dataset:L17`: `Figure~\ref{fig:dataset_splits} illustrates the partitioning workflow and categorical composition...`
12. `10_deploy:L49`: `Figure~\ref{fig:rejection_pipeline} delineates the industrial deployment architecture...`

*Planned Fix:* Eliminate mechanical narrations ("Figure X depicts the boxes from left to right..."). State the core technical contribution directly and place the figure pointer parenthetically (`(Fig.~\ref{...})`).

---

## 2. Repetition Map

The manuscript exhibits heavy cross-sectional duplication of identical empirical numbers, justifications, and geometric statistics:

```
[Abstract] ────► [Intro (Sec 1)] ────► [Problem (Sec 3)] ────► [Method (Sec 4)] ────► [Results (Sec 7)] ────► [Ablation (Sec 8)] ────► [Discussion (Sec 9)] ────► [Conclusion (Sec 12)]
```

| Point / Metric / Fact | Stated In Sections | Frequency | Remediation Strategy |
|---|---|:---:|---|
| **$n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$** | Abstract, Sec 7 (8×), Sec 8 (2×), Sec 12 | 12× | Keep detailed analysis in Sec 7; keep brief summary in Abstract and Conclusion; condense in Sec 8. |
| **Defect FNR $= 7.1\% \pm 3.6\%$ ($3.6\%$ on Seed 0)** | Abstract, Sec 3, Sec 4 (2×), Sec 7 (5×), Sec 8 (4×), Sec 9, Sec 12 (2×) | 16× | Remove anticipatory claims from Sec 3 and Sec 4. Confine primary reporting to Sec 7 and Sec 8. |
| **TFA baseline escape rate $= 17.9\%$** | Sec 3, Sec 4 (3×), Sec 7 (2×), Sec 8 (5×), Sec 9 (2×) | 13× | Do not reveal baseline results in Sec 3 (Formulation) or Sec 4 (Method). Reserve for Sec 7–9. |
| **Base component $b\mathrm{AP}_{50} = 97.1\% \pm 1.5\%$** | Abstract, Sec 3, Sec 4, Sec 7 (5×), Sec 8, Sec 9, Sec 12 | 11× | Confine full discussion to Sec 7. Shorten mentions in abstract and conclusion. |
| **Hyperparameter triplet ($\lambda_d = 10.0, \lambda_t = 0.5, m = 0.3$)** | Sec 1, Sec 4 (2×), Sec 6, Sec 8 | 5× | State rationale in Sec 4; formalize in Sec 6 (Implementation). Cut from Sec 1 contribution bullet. |
| **Median `no-cap` bbox $117.0 \times 50.0\,\mathrm{px}$, $22.8\% < 32\,\mathrm{px}$** | Sec 1, Sec 4, Sec 5 (2×), Sec 9 | 5× | Establish in Sec 5 (Dataset Statistics); reference by table in Sec 1, 4, and 9 without verbatim prose repetition. |
| **681 base pre-training frames** | Sec 3, Sec 4 (2×), Sec 5 (5×), Sec 7 (2×) | 10× | Establish in Sec 5; refer to base corpus elsewhere without restating exact count 10 times. |
| **Conveyor throughput (30,000–60,000 cph, 100 ms cycle)** | Sec 1, Sec 3, Sec 5, Sec 10 (2×) | 5× | State in Sec 1 and Sec 10; omit from Sec 3 and Sec 5. |

---

## 3. Sentence-Length Profile

### 3.1 Per-Section Sentence Length Statistics
| Section | Word Count | Sentence Count | Mean Length (words) | Max Length (words) | Target Reduction |
|---|:---:|:---:|:---:|:---:|:---:|
| **Abstract** | 124 | 4 | 31.0 | 47 | ~10% (tighten syntax) |
| **01 Introduction** | 680 | 34 | 19.9 | 44 | ~15% (cut overclaims) |
| **02 Related Work** | 728 | 38 | 19.1 | 61 | ~15% (break long sentences) |
| **03 Problem Formulation** | 730 | 20 | **34.8** | 61 | ~20% (break compounds, cut results preview) |
| **04 Proposed Methodology** | 4,022 | 157 | 25.1 | 65 | ~20% (cut figure narration bloat) |
| **05 Dataset & Experimental Design** | 750 | 33 | 22.6 | 52 | ~10% (streamline descriptions) |
| **06 Implementation Details** | 729 | 32 | 22.2 | 46 | ~10% (direct parameter lists) |
| **07 Results & Comparative Analysis** | 633 | 21 | 29.3 | 71 | ~15% (break long multi-metric sentences) |
| **08 Ablation Study** | 476 | 17 | 27.4 | 63 | ~15% (cut recap of earlier tables) |
| **09 Error Analysis & Discussion** | 564 | 17 | **32.9** | **130** | ~20% (split giant sentences) |
| **10 Deployment Considerations** | 410 | 22 | 18.2 | 44 | ~10% (streamline pipeline narration) |
| **11 Limitations & Future Work** | 34 | 2 | 16.5 | 20 | Keep intact (already concise) |
| **12 Conclusion** | 106 | 3 | **35.3** | 54 | ~15% (break long compound sentences) |
| **13 Declarations** *(Protected)* | 339 | 11 | 30.8 | 72 | **0% (DO NOT TOUCH - Hard Rule 4)** |
| **Total Manuscript** | **~10,025** | **409** | **~24.5** | **130** | **~15% overall reduction** |

### 3.2 The 15 Longest Sentences in the Manuscript
1. **130 words** (`09_error_analysis_discussion.tex:L28`):  
   *"Figure~\ref{fig:visual_predictions} presents the complementary multi-class bounding box and semi-transparent instance mask overlay across the identical test bottle, illustrating precise closure boundary delineation..."*
2. **79 words** (`09_error_analysis_discussion.tex:L68`):  
   *"The primary operational achievement of Extreme R-CNN (Seed 0) is establishing a near-zero defect escape profile on novel industrial container classes, reducing uninspected defective containers from 17.9% down to 3.6%..."*
3. **72 words** (`13_declarations.tex:L18`): *[Protected Declarations Boilerplate - Will Not Edit]*
4. **71 words** (`07_results_comparative_analysis.tex:L138`):  
   *"On Seed 0, the model achieves 94.6% nAP50... Across the three randomized support seeds, the Standard Error of the Mean is 0.014 for nAP50, 0.009 for mAP50, and 0.021 for FNR..."*
5. **69 words** (`07_results_comparative_analysis.tex:L76`):  
   *"The per-class breakdown reveals two primary observations: enumerate Balanced Novel Defect Localization: Extreme R-CNN achieves robust detection on both novel defect topologies..."*
6. **65 words** (`04_proposed_methodology.tex:L8`):  
   *"Single-stage fine-tuning and shared heads fail because manufacturing anomalies are visually subtle yet spatially critical: a missing closure shares identical bottle geometry with a compliant container..."*
7. **63 words** (`08_ablation_study.tex:L38`):  
   *"The standard TFA baseline exhibits an escape rate of 17.9%... Detailed analysis of Table 11 and the visual ablations confirms that each architectural component addresses a distinct failure mode..."*
8. **61 words** (`02_related_work.tex:L31`):  
   *"Despite progress across these domains, a prominent gap persists: (i) Extreme R-CNN has never been adapted to industrial inspection; (ii) key hyperparameters were omitted; and (iii) previous studies evaluated only academic corpora..."*
9. **61 words** (`03_problem_formulation.tex:L15`):  
   *"In this study, the label universe comprises five mutually exclusive semantic classes: cap, label, not-crumbled, no-cap, and crumbled, partitioned into three base categories and two novel defect categories..."*
10. **61 words** (`04_proposed_methodology.tex:L324`):  
    *"Panel (a) covers base pre-training and qualification: Phase 0 ingests the base corpus (681 frames) with base backbone and heads optimized under cross-entropy..."*
11. **59 words** (`07_results_comparative_analysis.tex:L44`):  
    *"Extreme R-CNN achieves the highest novel category mean Average Precision (92.4%), outperforming Meta R-CNN by 11.2 percentage points and the TFA baseline by 6.7 percentage points..."*
12. **57 words** (`03_problem_formulation.tex:L33`):  
    *"Few-Shot Adaptation Phase (Stage 2): The detector is adapted using a balanced K-shot support dataset sampled randomly from the adaptation corpus containing both base and novel annotations..."*
13. **57 words** (`04_proposed_methodology.tex:L61`):  
    *"As demonstrated in our progressive ablation study, introducing sample synthesis in isolation slightly reduces performance unless paired with hint distillation to anchor base feature representations..."*
14. **56 words** (`04_proposed_methodology.tex:L223`):  
    *"To eliminate magnitude bias arising from sample imbalance between base and novel categories, the classification branch employs cosine similarity normalization where weights and features are projected onto the unit hypersphere..."*
15. **55 words** (`04_proposed_methodology.tex:L23`):  
    *"As established in Section 7, this limitation causes the TFA baseline to suffer an unacceptable defect-level false negative rate of 17.9%, allowing defective bottles to escape downstream..."*

---

## 4. Overclaims & Calibrated Hedging Inventory

| Location | Overclaim / Absolute Phrasing | Calibration / Hedging Required (Rule 5 & Habit 5) |
|---|---|---|
| `01_intro:L21` | `"...providing the first cross-paradigm comparison on this industrial task."` | Soften to: `"...providing a comprehensive cross-paradigm evaluation across two-stage transfer, meta-learning, and single-stage detectors on this dataset."` |
| `03_problem:L29` | `"...following rigorous FSOD standards... strictly expunged..."` | Change to: `"...following standard FSOD protocol, novel-class annotations are removed from the base training split."` |
| `03_problem:L65` | `"This evaluation suite guarantees that models are assessed..."` | Replace `guarantees` with `is designed to evaluate`. |
| `04_method:L44` | `"To provide transparent, rigorous, and verifiable architectural traceability..."` | Replace with: `"To clearly delineate architectural modifications..."` |
| `04_method:L64` | `"...ensuring that false rejection of compliant containers remains strictly controlled."` | Soften to: `"...limiting false rejections on compliant containers."` |
| `04_method:L220` | `"...guaranteeing D_an > D_ap + m."` | Change to: `"...enforcing the margin constraint D_an > D_ap + m during optimization."` |
| `04_method:L264` | `"...the architecture guarantees that common packaging features are fully stabilized..."` | Replace with: `"...ensures that base packaging features are learned before..."` |
| `04_method:L311` | `"...validation monitoring guarantees balanced detection..."` | Replace with: `"...validation checkpointing selects models that balance novel detection and base retention."` |
| `05_dataset:L84` | `"This balanced sampling guarantees that the model receives exactly 10 instances..."` | Replace with: `"...ensures that the model receives..."` |
| `09_discussion:L68` | `"...establishing a near-zero defect escape profile..."` | State the exact measured rate: `"...reducing defect escapes to 3.6% (1 missed defect out of 28 on Seed 0)."` |
| `10_deploy:L8` | `"...eliminate spurious ambient reflections..."` | Replace `eliminate` with `mitigate` or `suppress`. |
| `10_deploy:L52` | `"...consensus window eliminates transient misclassifications..."` | Replace `eliminates` with `filters` or `reduces`. |

---

## 5. Terminology Consistency & Standardization (`GLOSSARY.md` Baseline)

| Concept | Existing Variations Found in Text | Canonical Form to Enforce |
|---|---|---|
| Few-shot regime | `few-shot`, `few shot`, `low-shot` (`04_method:L38`) | **`few-shot`** (always hyphenated) |
| Class names | `no-cap`, `\textit{no-cap}`, `no cap` | **`\textit{no-cap}`** (italicized, hyphenated) |
| Structural defect | `crumbled`, `crumbled container` | **`\textit{crumbled}`** (italicized) |
| Compliant container | `pristine`, `clean`, `compliant`, `not-crumbled` | **`compliant`** or **`\textit{not-crumbled}`** (drop `pristine`) |
| Metric loss | `triplet loss`, `Siamese cosine triplet loss`, `triplet metric loss` | **`triplet loss`** / **`Siamese cosine triplet loss`** |
| Teacher guidance | `hint distillation`, `feature hint distillation`, `base-gated hint distillation` | **`hint distillation`** / **`base-gated hint distillation`** |
| Architecture version | `ResNet-50-FPN~v2`, `ResNet-50-FPN v2`, `ResNet-50-FPN` | **`ResNet-50-FPN~v2`** (consistent tilde) |
| Framework name | `Extreme R-CNN`, `adapted Extreme R-CNN`, `our framework` | **`Extreme R-CNN`** or **`adapted Extreme R-CNN`** |
| False negative rate | `FNR`, `FNR_defects`, `FNR_{def}`, `defect escape rate` | **$\mathrm{FNR}_{\mathrm{def}}$** (math) / **defect escape rate** (prose) |
| Spelling standard | `formalised` vs `formalized`, `licence` vs `license` | **American English** (`formalized`, `license`, `color`) |

---

## 6. Execution Roadmap (Section-by-Section)

Upon user confirmation of this audit:
1. **Create working copy:** `main_ijprai_humanized.tex` and copy all section files to an editable staging tree `manuscript/sections_humanized/`.
2. **Sequential Revision Pass:**
   - **Round 1:** Abstract & Section 1 (Introduction)
   - **Round 2:** Section 2 (Related Work) & Section 3 (Problem Formulation)
   - **Round 3:** Section 4 (Proposed Methodology) — *Largest section (~4,000 words); cut figure narration bloat*
   - **Round 4:** Section 5 (Dataset & Experimental Design) & Section 6 (Implementation Details)
   - **Round 5:** Section 7 (Results) & Section 8 (Ablation Study)
   - **Round 6:** Section 9 (Error Analysis & Discussion) & Section 10 (Deployment Considerations)
   - **Round 7:** Section 11 (Limitations), Section 12 (Conclusion), and Caption Polishing
3. **Verification After Each Round:**
   - Compile `main_ijprai_humanized.tex` with Tectonic / pdflatex (0 errors, 0 undefined citations).
   - Python multiset token diff (Rule 1 & 2): 100% preservation of math, numbers, table values, `\cite`, `\ref`, and `\label`.
   - Record line-by-line before/after excerpts in `HUMANIZE_CHANGELOG.md`.

---
*Awaiting your confirmation to proceed with the section-by-section editing pass.*

