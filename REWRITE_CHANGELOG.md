# Rewrite changelog

Working copy: `manuscript/main_ijprai_rewritten.tex` + `manuscript/sections_rewritten/`. Original files untouched.
Version control: git in `manuscript/` (tracks `.tex`, `.bib`, `.md`; `core.autocrlf=false` so bytes are preserved).
Build: Tectonic 0.15 (`working/tectonic_bin/tectonic.exe`), since latexmk is not installed.
Checks: `rewrite_tools/verify.py` (numbers, cite, ref and label multisets; protected-block hashes); `rewrite_tools/baseline_labels.txt` (numbering).

## Pass 0: factual corrections 4a–4d (2026-11-09), pending approval

| Item | File:line | Change |
|---|---|---|
| 4d | 04:L315 | "requires deterministic sub-50~ms inference latency" → "requires inference latency within that window (measured p95 of 52.4 ms; Table~\ref{tab:speed_benchmark})". |
| 4a | 07:L83 | "with base class accuracy collapsing from 78.5% down to 58.6%" → "while its base class accuracy falls from 78.5% at K=1 to 58.6% at K=10" (Table 7). |
| 4b | 09:L68 | "This conservative over-rejection strategy ensures defect coverage" → "This over-rejection occurs at the operating threshold selected to maximize the macro F1-score on the validation split (Section~\ref{subsec:inference_tuning}); it retains defect coverage". |
| 4b | 09:L90 (Fig. 14 caption) | "reflecting conservative thresholding to eliminate defect escapes." → "at the operating threshold calibrated for macro F1 on validation." |
| 4b | 09:L94 | "conservative decision thresholding induces significant dispersion" → "predictions at the operating threshold show significant dispersion". The sentence "This deliberate bias reflects the aggressive defect-catching operational stance, prioritizing near-zero defect escapes over base-class recall." → "The operating threshold was selected to maximize the macro F1-score across novel defect classes on the validation split (Section~\ref{subsec:inference_tuning})." |
| 4c | 09:L107 | Removed "pervasive". The claim of "effective background suppression" is replaced by "Extreme R-CNN produces a larger false positive area on this frame (FP = 74,131 pixels), from a crumbled prediction on the lower wall with confidence 0.57, and TN = 123,429 pixels." **Deleted:** "In high-throughput packaging, this conservative bias protects against escaped defects at the cost of minor secondary manual audit." |
| 4e | n/a | Not applied; waiting for author input (AUTHOR_QUESTIONS Q2). |
| 4f | n/a | TODO left in place (AUTHOR_QUESTIONS Q1). |

**Integrity check (`verify.py`):**
- 04: number `50` removed, `52.4` added (taken from Table 13 and 10:L36); ref `tab:speed_benchmark` added.
- 07: numbers `1` and `10` added (as K=1 and K=10, the Table 7 rows).
- 09: ref `subsec:inference_tuning` added twice.
- No cite or label changes. All protected blocks are byte-identical.

**Build:** exit 0, 53 pages, 0 undefined references or citations. Figure, table and algorithm numbering is identical to the baseline. Warnings are the same as the baseline: algorithm.sty fonts, the rerun note, and 3 pre-existing BibTeX "empty volume" warnings in the protected `.bib`.

## Section 1: Introduction (`sections_rewritten/01_introduction.tex`, lines 1–26), pending approval

- Running words: 778 → 760 (−2.3%). Sentences: 40 → 44. Mean length: 19.4 → 17.1. Longest: 47 → 37. Sentences over 35 words: 4 → 2. Banned-pattern hits: 18 → 4 (the 4 left are the class description "severe structural compression", the cited "load collapse", the class description "structural collapse", and "first" used as an ordinal). Em dashes: 2 → 0.
- Integrity: numbers, cite keys, ref keys and labels are identical to the original. Protected blocks are byte-identical.
- Build: exit 0, **52 pages** (was 53; the shorter text moved floats up). No undefined references. Numbering is identical to the baseline. Warnings are the same as the baseline.

**Softened or deleted statements (item 4g):**

| Line | Original | Now |
|---|---|---|
| L4 | "operate under unforgiving operational constraints"; "quality assurance is paramount"; "introduce severe liabilities" | Deleted as padding. The concrete consequences that follow are kept. |
| L4 | "An unsealed container leads to liquid spillage, contamination, and potential pneumatic jamming" (U1, no citation) | "can spill and contaminate product, and may jam downstream pneumatic machinery" |
| L4 | "demand near-zero defect escape rates" | "need very low defect escape rates" |
| L6 | "Deep learning has established remarkable success" | "has been applied successfully" |
| L6 | "economically prohibitive and disrupts live production"; "lines frequently introduce new container geometries" (U2) | "is costly and interrupts production"; "lines also introduce…" |
| L10 | "Standard RPNs … fail to generate candidate anchors" (U10, not measured) | "An RPN trained mostly on larger objects may fail to propose anchors" |
| L11 | "Standard cross-entropy objectives collapse decision boundaries" (U11) | "a standard cross-entropy objective may not separate such classes reliably" |
| L12 | "exhibits acute volatility"; "rapidly overwrites" | "results depend strongly on which support instances are selected"; "can quickly overwrite" |
| L15 | "critical hyperparameters remain undefined and the framework has never been examined" | "several hyperparameters are not specified and, to our knowledge, the method has not been evaluated" |
| L21 | "providing the first cross-paradigm comparison on this industrial task" | Deleted (priority claim with no support). |

**Other changes:**
- "pristine" → "defect-free" (×3).
- RPN is now defined at first use (L10).
- mAP is defined at its first use in the body (L23).
- Contribution labels are in sentence case.
- The section roadmap is condensed.
- Two sentences over 45 words are split.
- Kept on purpose (item 4h): "45–60%" (U47) and "fully supervised YOLO baselines" (U48).

## Section 2: Related Work (`sections_rewritten/02_related_work.tex`, lines 1–34), pending approval

- Running words: 717 → 704 (−1.8%). Sentences: 38 → 37. Mean length: 18.9 → 19.0. Longest: 60 → 44. Sentences over 35 words: 3 → 3. Banned-pattern hits: 6 → 2. Em dashes: 2 → 0.
- The two remaining banned words are both inside descriptions of cited papers and are kept under the rule "do not alter another paper's description": "pioneered" (koch2015siamese) and "eliminates" (cosine similarity, wang2020/zhang2024). Both are flagged as C1 and C5. "solved" (lin2017focal) and "substantially outperformed" (wang2020) are kept for the same reason.
- Integrity: numbers, cite keys, ref keys and labels are identical to the original. Protected blocks are byte-identical. Build: exit 0, 52 pages, numbering unchanged, warnings as baseline.

**Softened or deleted statements (item 4g):**

| Line | Original | Now |
|---|---|---|
| L8 | "Despite conceptual elegance, episodic formulations exhibited instability when scaled to complex spatial tasks." (U12, no citation) | "Episodic formulations, however, can become unstable when scaled to complex spatial tasks." |
| L8 | "This Two-Stage Fine-Tuning Approach (TFA) established the dominant baseline paradigm." | "this approach, TFA, became a widely used baseline" (TFA is no longer redefined) |
| L20 | "Deep metric learning structures latent representations geometrically." | Deleted (padding) |
| L24 | "constitutes a fundamental pillar of industrial smart manufacturing"; "catalyzed" | "is a core part of smart manufacturing"; "spurred" |
| L26 | "Whole-image reconstruction methods fail to localize co-occurring anomalies…, reinforcing the necessity of instance-level detectors." (U14) | "…may not localize such co-occurring anomalies…, which favors instance-level detectors." |
| L30 | "behavior under extreme low-data regimes remains constrained… lack decoupled RoI mechanisms…, making them susceptible to overfitting" (U13) | "may be limited with very few labels… have no decoupled RoI stage for metric learning and distillation to act on, and may overfit sparse support instances." |
| L34 | "a prominent gap persists: (i) … has never been adapted or validated…, with crucial hyperparameters undocumented; … intolerable defect escape rates…; (iii) prior work rarely compares…"; "fully reproducible" | "(i) To our knowledge, … has not been adapted to or evaluated on…"; "escape rates that a production line would not accept"; "(iii) In the work reviewed here, few-shot detectors are rarely compared…"; "reproducible" |

**Other changes:**
- FSOD and TFA are no longer redefined.
- RoI is defined at first use (L12).
- NMS is spelled out (L30).
- The research gap's one 60-word sentence is split into four.
- Tenses in the survey are consistent (past tense for what each paper did).
- Kept for the pending U48 decision: "fully supervised YOLO baselines" (L34).

## Pending proposals (not applied; awaiting approval)

**U47 (01:L10)**
> …spans hundreds of pixels and ~~covers $45$--$60\%$ of the image area~~ **has a median relative area of $61.1\%$**. A missing closure…

Numbers: −45, −60, +61.1 (Table 3, *crumbled* row). The not-crumbled value (45.1%) is not needed in this sentence and is not added.

**U48 (YOLO "fully supervised" vs Table 6 "Limited Data")**
- 01:L21: "…episodic meta-learning, and ~~fully supervised~~ **limited-data** YOLO baselines on this task."
- 02:L34: "…rarely compared directly with ~~fully supervised~~ YOLO baselines."
- 10:L36: "~~supervised~~ YOLO detectors achieve…" (applied in the Section 10 pass, if approved).
- Kept: 02:L30 "low latency under full supervision" describes YOLO models in general, not our baselines.

**Q5 (one symbol pair, λ_d / λ_t, matching Eq. 18 `eq:total_loss`)**

| # | Location | Current | Proposed |
|---|---|---|---|
| 1 | 01:L20 (prose, inline math) | `$\lambda_{\mathrm{hint}} = 10.0$, $\lambda_{\mathrm{tri}} = 0.5$` | `$\lambda_d = 10.0$, $\lambda_t = 0.5$` |
| 2 | 04:L258 (prose, inline math) | `where $\lambda_d = 10.0$ (also denoted as distillation weight $\lambda_{\mathrm{hint}}$) and $\lambda_t = 0.5$ (metric triplet weight $\lambda_{\mathrm{tri}}$)` | `where $\lambda_d = 10.0$ (distillation weight) and $\lambda_t = 0.5$ (triplet weight)` (applied in the Section 4 pass) |
| 3 | 06:L28 (**`equation` environment, protected**) | `\lambda_{\mathrm{hint}} = 10.0, \quad \lambda_{\mathrm{tri}} = 0.5, \quad m = 0.3, \quad s = 20.0` | `\lambda_d = 10.0, \quad \lambda_t = 0.5, \quad m = 0.3, \quad s = 20.0`. **Needs an explicit exception to the protected-math rule.** Values are unchanged. |

All other occurrences (more than 20 in prose, captions, the Table 11 cell and the figure sources) already use λ_d / λ_t. No figure source uses λ_hint/λ_tri. `figures/src/notation.tex` already defines `\lambdad` and `\lambdat`, but nothing uses them. Plain `\lambda_d`/`\lambda_t` is recommended over new macros, because it leaves every other occurrence byte-identical.

## Round 4: approved changes applied (2026-11-09), commit `2501131`

| Item | Location | Before | After |
|---|---|---|---|
| Q7 (approved protected-math exception) | 06:L28 `equation` | `\lambda_{\mathrm{hint}} = 10.0, \quad \lambda_{\mathrm{tri}} = 0.5, \quad m = 0.3, \quad s = 20.0` | `\lambda_d = 10.0, \quad \lambda_t = 0.5, \quad m = 0.3, \quad s = 20.0` |
| Q5a | 01:L20 | `($\lambda_{\mathrm{hint}} = 10.0$, $\lambda_{\mathrm{tri}} = 0.5$, $m = 0.3$)` | `($\lambda_d = 10.0$, $\lambda_t = 0.5$, $m = 0.3$)` |
| Q5b | 04:L258 | `(also denoted as distillation weight $\lambda_{\mathrm{hint}}$) … (metric triplet weight $\lambda_{\mathrm{tri}}$)` | `(distillation weight) … (metric triplet weight)` |
| U48 | 01:L21 | "fully supervised YOLO baselines" | "limited-data YOLO baselines" |
| U48 | 02:L34 | "fully supervised YOLO baselines" | "YOLO baselines" |

Values unchanged. `verify.py` records Q7 as a named exception (hash pair); every other protected block is still byte-identical.
Not yet applied: U47 (waiting for approval of the clean sentence), U48 at 10:L36 (Section 10 pass), and the version/TensorRT list (waiting for author input).

## Section 3: Problem Formulation (`sections_rewritten/03_problem_formulation.tex`, lines 1–65), pending approval

- Running words: 790 → 664 (−15.9%). Sentences: 35 → 40. Mean length: 22.5 → 16.5. Longest: 49 → 49 (the class-definition list, kept). Sentences over 35 words: 2 → 1. Banned-pattern hits: 11 → 3, all justified: "severe … collapse" in the *crumbled* class definition, and "stricter" in the technical sense (IoU threshold).
- Integrity: cite keys, ref keys and labels are unchanged; protected blocks are byte-identical. Numbers removed: `681`, `3` (|C_base| = 3), `20`, `97.1%` and two `50`s (`ResNet-50`, `bAP_{50}`). All six come from the duplicated lifecycle recap. The full statement remains at **04:L324** (Fig. 10 walkthrough: "681 frames, |C_base| = 3", "ResNet-50-FPN v2 … for 20 epochs", "bAP50 = 97.1%"). The Table 6 and Section 6 values are also unchanged.
- Build: exit 0, 52 pages, numbering unchanged, no undefined references, warnings as baseline.

**Lifecycle duplicate.** The full statement is kept in Section 4 (04:L324, subsection `lifecycle_overview`). That paragraph sits next to Fig. 10, and it is the only one that also gives Phases 3–6 and the outcome. Section 3 now has a two-sentence pointer: the decision-gate criterion and the 17.9% baseline that motivates adaptation, which Section 3 needs to set up the problem. The Fig. 10 walkthrough in Section 4 will be shortened in that pass, but these numbers stay there.

**Triplet-related sentence kept verbatim:** 03:L37, "Because the unadapted baseline yields $17.9\%$ escapes, execution transitions to few-shot adaptation with balanced support pooling, multi-scale hint distillation, and metric margin separation, driving final deployment under real-time line qualification." It names "metric margin separation" (the triplet loss), so it is unchanged under instruction A1. Section 3 contains no other sentence about the triplet loss or its mining.

**Softened or deleted statements (item 4g):**

| Line | Original | Now |
|---|---|---|
| L29 | "Crucially, following rigorous FSOD standards, all … annotations … are strictly expunged" | "As is standard in FSOD, all ground-truth boxes of novel classes … are removed" |
| L34 | "Enforcing balanced sampling … is essential: training solely upon novel instances triggers catastrophic representational drift and rapid forgetting" (U15, no citation) | "Base classes are included because training on novel instances alone can cause representational drift and catastrophic forgetting of base classes." |
| L34 | "to yield the final deployed model" | "giving the final model" (deployment is not validated) |
| L37 | "formalised … orchestrates the progression…"; "Specifically, base pre-training ingests …" (duplicate) | Replaced by a pointer to Fig. 10 / Section 4 (see above) |
| L41 | "fails to capture the operational realities…"; "must fulfill dual operational objectives…"; "multi-tiered evaluation protocol" | "does not capture what matters on a high-speed line"; "has two operational goals"; "four metrics" |
| L54 | "From an operational safety perspective, a missed defect represents a critical product escape." | "On the line, a missed defect is a product escape." |
| L65 | "This evaluation suite guarantees that models are assessed for both spatial bounding-box precision and practical manufacturing safety." | "Together, these metrics cover bounding-box precision and the screening errors that affect a production line." |

**Other changes:**
- `FNR_def` → `FNR_defects` in prose (03:L37, approved standardization; value unchanged).
- "pristine" → removed (03:L63); "compliant" → "defect-free" (L41).
- RPN is no longer redefined.
- Metric labels are in sentence case.
- "formalised" (British) is gone.
- Kept as written (open flags): "acquired by fixed industrial line-scan or high-speed area cameras under controlled illumination" (U46); "$\le 10\%$" gate (U3); the FAR_img definition (U21, never reported).

## Version proposals (item 4e; not applied, awaiting the Q2 answers)

Only version numbers and the TensorRT statement change. The GPU model appears as "NVIDIA Tesla GPU" at 06:L43; adding "T4" there is listed separately (V2) so you can decide.

| # | Location | Before | After, variant (a): original runtime | After, variant (b): later session |
|---|---|---|---|---|
| V1 | 06:L43 (Section 6.4) | "native PyTorch 2.12.0, Torchvision 0.17.0, and PyCOCOTools" | "native PyTorch 2.11.0, Torchvision 0.26.0 (CUDA 12.8), and PyCOCOTools" | "PyTorch 2.11.0 and Torchvision 0.26.0 (Google Colab runtime, [month year]; CUDA 12.8), and PyCOCOTools" |
| V2 | 06:L43 (Section 6.4) | "on an NVIDIA Tesla GPU with 16 GB VRAM" | "on an NVIDIA Tesla T4 GPU with 16 GB VRAM" | same |
| V3 | 10:L33 (Table 13 note) | "measured on NVIDIA Tesla T4 GPU with PyTorch 2.12 / TensorRT at batch size 1." | TensorRT **no**: "measured on NVIDIA Tesla T4 GPU with PyTorch 2.11 at batch size 1." TensorRT **yes**: "measured on NVIDIA Tesla T4 GPU with PyTorch 2.11 and TensorRT [version] at batch size 1." | same, with the variant (b) wording if you want the runtime qualifier repeated |

The Torchvision 0.17.0 instance is V1 (06:L43, its only occurrence).

If TensorRT = **no**: Section 11 has no TensorRT or version statement, so it needs no change. 10:L36, 10:L40 and 04:L326 present TensorRT as a future option, which is then consistent and unchanged.
If TensorRT = **yes**: 10:L36 ("requires either multi-GPU pipelining or TensorRT acceleration"), 10:L40 ("would require multi-GPU pipelining, TensorRT optimization, or a reduced line speed") and 04:L326 ("requires hardware pipelining across multiple GPUs or TensorRT acceleration") would then conflict, because the 46.8 ms would already include TensorRT. Before/after for those three lines will be drafted once you answer.

## C1–C8 candidates (not applied; all "unverified, author to check")

No original text of any of these papers is in the project. `paper analysis/*.pdf` and `Extreme RCNN Analysis/*.pdf` are third-party summaries that do not cover these details. The "what the paper says" column comes from my general knowledge of the literature, not from project material, so treat it as a lead to check.

| ID | Before (02:line) | What the cited paper says (general knowledge) | Candidate after |
|---|---|---|---|
| C1 | L6 "Siamese Neural Networks~\citep{koch2015siamese} pioneered pairwise verification using two weight-sharing branches optimized with a contrastive loss." | Koch et al. (ICML Deep Learning Workshop 2015) applied Siamese CNNs to one-shot image recognition. They trained with a regularized binary cross-entropy on pair similarity, not a contrastive loss. Siamese networks themselves date from Bromley et al. (1993). | "Siamese Neural Networks~\citep{koch2015siamese} applied pairwise verification with two weight-sharing branches to one-shot recognition." |
| C2 | L12 "Early architectures adapted Faster R-CNN … and FPN … into episodic or two-stream networks. FSRW~\citep{kang2019few} used a support reweighting module…" | FSRW (Kang et al., ICCV 2019) builds on YOLOv2, not Faster R-CNN. | "…two-stream networks. FSRW~\citep{kang2019few}, built on a single-stage detector, used a support reweighting module…" |
| C3 | L12 FSOD challenges cited to carion2020detr | DETR (Carion et al., ECCV 2020) is a general transformer detector, not an FSOD paper. | Keep the sentence. Authors to decide whether `carion2020detr` belongs here. Removing a citation key would break the integrity rule, so it needs your explicit instruction. |
| C4 | L20 "FaceNet~\citep{schroff2015facenet} introduced the triplet loss" | FaceNet (Schroff et al., CVPR 2015) trained face embeddings with a triplet loss and online triplet mining; triplet-based metric learning predates it (e.g., Weinberger and Saul's LMNN, 2009). | "FaceNet~\citep{schroff2015facenet} trained embeddings with a triplet loss, …" *(Note: this sentence is also on the frozen triplet list OT1; editing it needs your explicit OK.)* |
| C5 | L20 "Cosine similarity … eliminates the scale variance induced by varying bounding-box dimensions~\citep{wang2020frustratingly,zhang2024extreme}." | TFA motivates its cosine classifier by reduced intra-class variance and better-calibrated novel-class scores. I do not recall it linking this to bounding-box size. I cannot speak for zhang2024extreme. | "Cosine similarity, which projects representations onto the unit hypersphere, removes the dependence of classification scores on feature magnitude~\citep{…}." (authors to confirm against both sources) |
| C6 | L30 "Focal Loss and RetinaNet~\citep{lin2017focal} solved the foreground-background imbalance" | Lin et al. (ICCV 2017) proposed focal loss to address extreme foreground-background class imbalance in dense detectors. | "…addressed the foreground-background class imbalance of dense detectors, enabling real-time deployment." |
| C7 | L30 YOLOv9, YOLOv10 and YOLO11 jointly "combine spatial pyramid pooling, multi-scale feature fusion, and dual label assignments … on industrial edge workstations" | Consistent dual label assignment is YOLOv10's contribution (NMS-free training). YOLOv9's is programmable gradient information and GELAN. None of the cited papers is about industrial edge workstations. | "…YOLO11~\citep{jocher2024yolo11}) use spatial pyramid pooling and multi-scale feature fusion, and YOLOv10 adds dual label assignments for NMS-free training; all target high throughput." |
| C8 | L18 zhang2024extreme (hint distillation "on base-class images only"); jain2022synthetic ("prevent overfitting on surface defects"); L26 zhou2019bottle (vibration, reflections, speed) | I cannot recall these papers' specific claims reliably. | No candidate. Authors to check. |

## Round 5: approved items applied (2026-11-09), commit `145f8ca`

| Item | Location | Before | After |
|---|---|---|---|
| U47 | 01:L10 | "covers $45$--$60\%$ of the image area. … under 32 pixels wide" | "has a median relative area of $61.1\%$. … under 32 pixels" (Table 3; `\%` escaped) |
| V2 | 06:L43 | "an NVIDIA Tesla GPU with 16 GB VRAM" | "an NVIDIA Tesla T4 GPU with 16 GB VRAM" |
| C1 | 02:L6 | "pioneered pairwise verification using two weight-sharing branches optimized with a contrastive loss." | "applied pairwise verification with two weight-sharing branches to one-shot recognition." |
| C2 | 02:L12 | "FSRW~\citep{kang2019few} used a support reweighting module" | "FSRW~\citep{kang2019few}, built on a single-stage detector, used a support reweighting module" |
| C4 | 02:L20 | "FaceNet … introduced the triplet loss," | "FaceNet … trained embeddings with a triplet loss," (author-approved exception to OT1: describes FaceNet, not our loss) |
| C5 | 02:L20 | "eliminates the scale variance induced by varying bounding-box dimensions" | "removes the dependence of classification scores on feature magnitude" |
| C6 | 02:L30 | "solved the foreground-background imbalance" | "addressed the foreground-background class imbalance of dense detectors" |
| C7 | 02:L30 | "combine spatial pyramid pooling, multi-scale feature fusion, and dual label assignments for high throughput on industrial edge workstations." | "use spatial pyramid pooling and multi-scale feature fusion, and YOLOv10 adds dual label assignments for NMS-free training; all target high throughput." |

Integrity: U47 changes numbers as approved (−45, −60%, +61.1%). Nothing else changes numbers, cite keys, refs or labels. Not applied (author answers blank): V1, V3, Q8.

## Section 4, sub-pass 4a: Sections 4.1–4.3 (`04_proposed_methodology.tex`, lines 1–64), commit `fc7cb28`, pending approval

- Running words (lines 1–64, prose excluding captions): 1,457 → 1,189 (−18.4%). Sentences: 59 → 52. Mean: 24.5 → 22.6. Over 35 words: 7 → 2. Both remaining long sentences are verbatim triplet sentences: L36 (56 words) and L36's preceding sentence was split. Banned hits: 15 → 4: "first" (ordinal) ×2; "strictly" in the verbatim C4 item (L58) and in the verbatim U21 sentence (L64). Figure-narration verbs ("delineates/depicts/illustrated"): 4 → 0.
- Integrity: cite keys, labels and numbers unchanged (only the earlier approved 4d changes show). The ref multiset is unchanged: `fig:change_map` was dropped by mistake and restored at L53. Protected blocks are byte-identical. Captions (L11, L32, L49) and the figure environments are untouched (captions are a later pass).
- Build: exit 0, 51 pages (was 52), numbering unchanged, no undefined references.
- `\textbf{}` on figure-box names: kept for every box still named in the prose. Bold labels for boxes no longer named in the shortened walkthroughs were dropped: Fig. 1 "Input Image", "Faster R-CNN baseline"; Fig. 2 "Input Image", "Teacher FPN", "Student FPN".
- 4d latency correction: not in 4.1–4.3 (it is at L315, sub-pass 4c); untouched.

**Triplet-loss sentences kept verbatim (OT1):**
- L27 "Originally designed for generic computer vision benchmarks such as PASCAL VOC and MS COCO, Extreme R-CNN introduces intermediate feature hint distillation, decoupled detection heads, and Siamese metric clustering."
- L36 "Rather than using a shared predictor, these regional features diverge into isolated **Decoupled Heads**: the **FC Head** computes hyperspherical cosine categorical scores … and supervises the semi-hard **Triplet Loss** (margin $m = 0.3$, weight $\lambda_t = 0.5$) across anchor, positive, and negative defect tokens, while the **Conv Head** predicts bounding-box adjustments $b_i$."
- L40 "By routing classification through a TwoMLP block paired with cosine hyperspherical normalization and metric triplet learning, …, Extreme R-CNN ensures orthogonal gradient propagation and sharp categorical boundaries." **Conflict:** this sentence also carries the untested decoupled-head claim ("ensures orthogonal gradient propagation"). It stays unchanged under OT1. Flagged as U16b.
- L58 (C4 item, whole item): "…we integrate an online semi-hard cosine triplet metric loss ($m=0.3$, $\lambda_t = 0.5$) to enforce margin separation between visually confusable defect states."
- L64 "By decoupling heads (C3) and introducing metric clustering (C4), the network acquires the requisite sensitivity to resolve fine-grained anomalies without destabilizing shared representations." **Conflict:** an untested causal claim inside a frozen sentence (U16b).
- Caption L32 (Fig. 2) contains "regularized by Siamese cosine triplet loss"; captions are untouched in this pass.

**Also kept verbatim:** L64 U21 sentence (item 7, no edits): "Concurrently, base-gated hint distillation (C5) and staged optimization (C6) prevent catastrophic degradation of base-class packaging accuracy, ensuring that false rejection of compliant containers remains strictly controlled." L23 "missing closure threads" and L64 "missing closure thread" (Q8 pending).

**Softened or deleted causal and inflated statements (4g / Section 4 rule):**

| Line | Original | Now |
|---|---|---|
| L6 | "we establish the baseline detection framework upon which all empirical comparisons and progressive ablations are conducted… The structural topology of this baseline is illustrated in Figure" | "We first describe the baseline used for all comparisons and ablations… (Fig.~\ref{})" |
| L15 | 9-box walkthrough with "depicts", "enclosed within the Faster R-CNN baseline container" | 3 sentences keeping C2–C5, P2–P6, dense anchors, 256×7×7, shared box head, p_i(c), b_i |
| L21 | "updating strictly the final linear…" | "updates only the final linear…" |
| L23 | "require specialized … feature selectivity that pre-trained base filters cannot provide" | "may need … selectivity that filters learned on base classes do not provide" |
| L23 | "Consequently, freezing the backbone forces the linear classifier to operate on suboptimal, unadapted feature embeddings, resulting in poor discriminability" | "With a frozen backbone, the linear classifier must work on features that were not adapted to these defects, which may limit how well it separates intact from defective components." |
| L23 | "As established in Section 7, this limitation causes the TFA baseline to suffer an unacceptable … 17.9% …, substantially exceeding the required 10% industrial safety threshold and necessitating…" | "This limitation is one possible explanation for the TFA baseline's … 17.9% … (Section~\ref{}), which exceeds the required 10% industrial safety threshold and motivates the adaptations below." ("required 10% industrial safety threshold" kept; U3 open) |
| L27 | "To overcome the representational rigidity… we systematically adapt and calibrate these mechanisms to meet the demanding reliability…" | "To let the frozen-backbone baseline adapt further… We adapt and calibrate these mechanisms for the reliability and latency requirements…" |
| L36 | 15-box walkthrough with "delineates" | Shortened; keeps the shared grid layout, synthesis on a zero-padded canvas, teacher/student backbones and FPNs, the hint loss with ‖·‖²_F and λ_d = 10.0, the RPN→RoI path, the verbatim head/triplet sentence, and the C1–C5, C7 / C6 pointers |
| L38 | "directly addresses"; "effectively anchoring … and preventing representational drift"; "allows … without overwriting"; "forcing … representations that generalize across conveyor line variations" | "targets"; "meant to anchor … and limit representational drift"; "so that it can adapt … while keeping"; "encouraging … representations that are intended to generalize" |
| L40 | "Furthermore, decoupling the detection heads resolves the fundamental task conflict"; "this parameter sharing induces severe gradient competition, degrading … and triggering misclassifications" (U16) | "Decoupling the detection heads addresses the conflict"; "this sharing may cause gradient competition that degrades … and leads to misclassifications" |
| L44 | "To provide transparent, rigorous, and verifiable architectural traceability…"; "foundational components are preserved intact" | "Fig.~\ref{} maps each baseline block…"; "which components are kept" |
| L53 | "Figure~\ref{} systematically aligns each operational component … Seven synchronized adaptation vectors are formalized:" | "The seven changes in Fig.~\ref{fig:change_map} are:" |
| L55–61 | "employs/utilizes"; "In our adaptation, we instantiate/institute"; "directly targeting industrial container integrity verification" | "uses"; "We use/add/split"; final clause deleted (padding) |
| L64 | "The engineering rationale … stems from the unique operating demands…"; "Single-stage fine-tuning and shared heads fail because…" (causal, untested); "under 32 pixels in width" | "These changes follow from the defects found on bottling lines…"; "This is a possible reason that single-stage fine-tuning and shared heads are insufficient here."; "under 32 pixels" (same correction as U47, matching the Table 3 label) |

## Sub-passes 4b and 4c: Sections 4.4–4.10 (commit `110b4b8`), and Sections 5–12, captions, abstract (commits `6ae4b88` … `5207a4f`)

The author approved 4a and asked for the rest of the paper to be finished in one pass ("Approved and finish the paper", 2026-11-09). Each section was still verified and committed separately.

### Word counts (running prose, captions excluded)

| Sec | Before | After | Change | Sentences > 35 words | Banned hits | Em dashes |
|---|---|---|---|---|---|---|
| 1 | 778 | 758 | −2.6% | 4 → 2 | 18 → 4 | 2 → 0 |
| 2 | 717 | 715 | −0.3% | 3 → 3 | 6 → 1 | 2 → 0 |
| 3 | 790 | 664 | −15.9% | 2 → 1 | 11 → 3 | 0 → 0 |
| 4 | 4,497 | 3,815 | −15.2% | 26 → 15 | 49 → 10 | 2 → 0 |
| 5 | 1,021 | 888 | −13.0% | 1 → 3 | 8 → 2 | 0 → 0 |
| 6 | 728 | 678 | −6.9% | 2 → 0 | 3 → 0 | 0 → 0 |
| 7 | 1,382 | 1,207 | −12.7% | 8 → 9 | 14 → 2 | 1 → 0 |
| 8 | 873 | 775 | −11.2% | 5 → 5 | 9 → 4 | 0 → 0 |
| 9 | 962 | 773 | −19.6% | 5 → 3 | 16 → 5 | 1 → 0 |
| 10 | 488 | 484 | −0.8% | 2 → 1 | 4 → 1 | 0 → 0 |
| 11 | 227 | 228 | +0.4% | 2 → 3 | 2 → 1 | 0 → 0 |
| 12 | 257 | 253 | −1.6% | 2 → 2 | 2 → 0 | 0 → 0 |
| **All** | **12,720** | **11,238** | **−11.7%** | 62 → 47 | 142 → 33 | 8 → 0 |

Abstract: 178 → 175 words. Captions: 945 → 896 words. Build: 53 → 47 pages. Figure, table, algorithm and equation numbering is identical to the baseline throughout.

### Remaining banned-pattern hits (33), all justified
- **Inside frozen triplet sentences (OT1):** "strictly" (04:L58, L220), "guaranteeing" (04:L220), "collapse" (04:L238, "representation collapse"), "systematic" (04:L258), "Substantial" (04:L92), "pristine" and "substantial" (08:L63), "Siamese … prevents extreme collapse" (07:L144), "consistently"/"effectively" (07:L83).
- **Inside the U21 sentence, which item 7 says stays verbatim:** "strictly" (04:L64).
- **Ordinals:** "first" ×5 (04:L6, L36, L264; 11:L4 "First,"; 01:L8 "first learns").
- **Literal or technical uses:** "severe … collapse" in the *crumbled* class definition (01:L4, 03:L23), "stricter" (IoU threshold, 03:L48), "never seen" (the teacher literally never saw novel defects, 04:L198), "load collapse" (cited, 01:L4), "structural collapse" (class description).
- **Inside descriptions of cited papers:** "substantially outperformed" (wang2020, 02:L8).

### Numbers removed from duplicated recaps (integrity log)

| File | Removed | Where the full statement remains |
|---|---|---|
| 03 | 681, 3, 20, 97.1%, 50 ×2 | 04:L324 (Fig. 10 walkthrough) |
| 07 | 3 (second "N=3") | 07:L146, same sentence |
| 08 | 10 (restated K=10) | 08:L6 |
| 09 | 8 ×2, 2, 18 (not-crumbled breakdown at L94) | 09:L68 |
| 09 | 17.9% (deleted "hundreds of unsealed containers daily" sentence) | 09:L68 (17.86%), 07:L42 |
| 10 | 600, 100, 46.8, 3 ×2, 140.4 (L40 duplicate) | 10:L36 |

Notation-only changes (values unchanged): 04 "1.2%" → "1.2 percentage points"; 0.842/0.826 → 84.2%/82.6% (approved); `nAP_{50}` symbol added where the text said "novel accuracy" (07 ×3, 08 ×3); `FNR_def` → `FNR_defects` in prose (approved). Approved additions: 52.4 (4d), K=1/K=10 (4a), 61.1% (U47). Refs added: `tab:speed_benchmark` (4d), `subsec:inference_tuning` ×1 (4b; one of the two original additions was removed with the duplicate at 09:L94). No cite or label changes. Protected blocks are byte-identical apart from the approved Q7 equation.

### Softened or deleted statements (4g), Sections 4.4–12

| Location | Original | Now |
|---|---|---|
| 04:L68 | "detection performance collapses"; "To enforce strict context invariance" (U17) | "degrades when illumination or conveyor position changes"; "intended to make detection less dependent on context" |
| 04:L92 | "compels … to rely exclusively"; "provides strong regularizing gradients, preventing … collapsing"; "due to the domain gap" | "can only use"; "is intended to regularize"; "a possible cause is the domain gap" |
| 04:L96 | "Sharing parameters … induces severe feature interference" | "can therefore cause feature interference" |
| 04:L167 | "this head configuration prevents the severe localization degradation observed in unified-head baselines" (U16) | "A possible benefit … is less localization degradation …; our ablation does not isolate this effect." |
| 04:L171 | "inevitably risks"; "operationally catastrophic"; "hundreds of compliant products will be erroneously ejected" (U4); "resolves this challenge" | "risks"; "could divert compliant products"; "addresses this" |
| 04:L198 | "is vital"; "base representations remain firmly anchored, while novel defect instances generate uninhibited adaptation gradients" | "The gate is meant to keep the student plastic"; "is intended to anchor … ; our ablation does not test the gate on its own." |
| 04:L202 | "develop significantly larger ℓ2-norms" (U19); "strongly bias …, triggering excessive false negative escapes" | "can develop larger ℓ2-norms"; "biases … and can cause missed novel defects" |
| 04:L260 | "To ensure stable convergence and prevent gradient competition … carefully calibrated"; "avoiding catastrophic filter disruption"; "immutable" | "with the aim of stable convergence"; "allows only gentle refinement"; "stays fixed as the representational anchor" |
| 04:L264 | "rigorous"; "fundamentally prevents catastrophic gradient interference"; "guarantees … fully stabilized … optimal balance" | "Separating them is intended to keep … from interfering" |
| 04:L311 | "guarantees verifiable production robustness against catastrophic forgetting" | "Checkpoints are logged based on the harmonic mean…" (U23 substance kept) |
| 04:L324 | "Phase 6 deploys the detector on the conveyor…"; "Production Audit confirms 21.4 FPS … 7.1%" | "Phase 6 is the proposed conveyor deployment …, which has not yet been validated on a line"; "reports … from our offline measurements" |
| 04:L326 | "is designed to eliminate spurious optical false alarms" (U7) | "is intended to reduce" (TensorRT clause and 0.5% target kept; V3 and U7 open) |
| 05:L72 | "massive spatial targets"; "Crucially"; "This geometric disparity explains why … requiring…" (U24) | "large targets"; removed; "may explain why … suggests that they need…" |
| 05:L76 | "notorious vulnerability"; "is inevitable"; "merely memorizes" | "are prone to"; "test accuracy is inflated"; "can memorize" |
| 05:L78 | "systematic"; "This confirms that all reported test numbers represent genuine out-of-distribution visual generalization." | "so the reported test results are not inflated by near-duplicate frames" |
| 05:L84, L88 | "guarantees"; "Every result in this paper is reported as … ensuring complete transparency" | "thus"; "Few-shot results are reported as …" (YOLO and full-data rows are single runs; Table 6 note) |
| 05:L117 | "strict 100 ms conveyor cycle windows" (U9) | "within 100 ms conveyor cycle windows" |
| 06:L18 | "To prevent destructive gradient surges from destabilizing pre-trained low-level edge filters" | "To protect the pre-trained low-level edge filters from large gradient updates" |
| 06:L34, L39 | "profoundly impact"; "To ensure rigorous, unbiased evaluation"; "strictly unpolluted" | "affect"; "We therefore calibrate inference on the validation split"; "the test set is not used for hyperparameter selection" |
| 07:L40 | "consistently outperforms the evaluated comparative architectures … the highest … substantially outperforming" | "Among the few-shot and limited-data methods …, the highest …"; added "The full-data upper bound remains higher on both metrics" (Table 6: 0.952 > 0.924, 0.962 > 0.951) |
| 07:L42 | "Critically"; "establishing the lowest FNR" (full-data is lower, 0.036); "Single-stage … lack … required to resolve …, leading to severe proposal suppression" (U13) | "also has the lowest FNR_defects of these methods"; "A possible explanation for the YOLO results is that … may suppress proposals" |
| 07:L83 | "exhibit severe instability"; "plateaus severely"; "a consequence of retraining…" | "perform poorly and vary across seeds"; "plateaus"; "possibly because…" (final sentence frozen, U25) |
| 07:L115 | "achieves leading performance on both" (the full-data upper bound is higher: 0.948/0.956) | "Among the few-shot and YOLO models, Extreme R-CNN performs best on both" |
| 07:L116 | "remain thoroughly protected …, demonstrating that hint distillation preserves" (U27) | "keep high AP …, which is consistent with hint distillation preserving…" (see F1 for the numbers) |
| 07:L144 | "demonstrates high robustness"; "consistently exceeding 90%" | "Results are similar across the three random support draws"; "stays above 90% on all seeds" (Table 9: 0.950/0.904/0.918) |
| 07:L176 | "demonstrates robust cross-dataset generalizability"; "leading"; "solid"; "retains strong feature representations"; "confirming the efficacy of multi-scale metric distillation and sample synthesis"; repeated baseline disclaimer | Neutral report of the Table 10 values; the efficacy claim and the duplicate disclaimer are deleted |
| 08:L6, L12 | "To rigorously isolate … systematic configurations"; "establishes a crucial experimental control" | "To estimate the contribution"; "is a control" |
| 08:L49 | "Integrating masked hint distillation restores stability"; "sharp reduction"; "industrial-grade minimum" | "lowers it to 14.3%"; "reaches 7.1% ± 3.6%, with a minimum of 3.6% on Seed 0" |
| 08:L54 | "This behavior stems directly from…"; "induces a subtle domain gap" | "A possible explanation lies in…"; "may create a domain gap" (rotation claim kept, U29) |
| 08:L57 | "triggers severe performance degradation"; "collapses"; "plummets" (U37); "causes catastrophic over-adaptation: low-level edge filters drift…" (U30); "This control validates…" | "lowers performance"; "drops"; "declines" (claim kept, U37 open); "may over-adapt …; one possible mechanism is…"; "In our experiments, unfreezing capacity without regularization did not help" |
| 08:L60 | "stabilizes the optimization trajectory … preventing … drifting arbitrarily"; "firmly restored" | "recovers part of the loss"; "rises to 95.8%" |
| 08 headings | "The Double-Edged Nature of…", "The Peril of…", "The Regularizing Anchor of…" | "Effect of zero-padded synthesis", "Effect of unconstrained backbone fine-tuning", "Effect of hint distillation" (sentence case per template; the triplet heading is frozen) |
| 09:L68 | "near-zero defect escape rate"; "In stark contrast"; "would allow hundreds of unsealed containers into the commercial supply chain daily" (U5); "a trade-off that industrial operators generally accept, since the cost … is negligible" (U6) | Measured counts only; the U5 sentence is deleted; U6 → "Whether this trade-off is acceptable depends on the relative costs …, which we did not measure." |
| 09:L71 | "misses 4 of 15 … because missing closures occupy…" | "Missing closures have … which may make them hard for the baseline to propose." (rest frozen) |
| 09:L98, L107–L120 | "strictly verified"; "clear qualitative divergence"; "pronounced false negative escapes"; "high white true-positive fidelity"; "further highlights the discriminative stability"; "confirm three operational advantages … confirming that multi-scale hint distillation prevents catastrophic feature drift" (U33); a 120-word sentence | Plain descriptions; the last item → "consistent with hint distillation limiting feature drift …; four images cannot establish this on their own" |
| 10:L8 | "to eliminate ambient noise" (U7); "ensuring"; "canonical" | "suppress ambient light"; "so that"; "which is intended to maximize" |
| 10:L36 | "supervised YOLO detectors" (U48, approved); "executes comfortably" | "the YOLO detectors"; "fits within" |
| 10:L52 | "proposed to eliminate transient false alarms" | "proposed to reduce"; "its effect on the false alarm rate has not yet been measured" |
| 11:L4 | "establishes a strong benchmark"; "due to reflection artifacts" (U34); "would mitigate"; "the aggressive defect-catching threshold requires calibration for production-grade pristine container throughput" (same issue as U39) | "Several limitations remain"; "possibly because of"; "could reduce"; "at the operating threshold, which was selected to maximize macro F1 on the novel classes; the threshold needs calibration…" |
| 12:L4–L8 | "production analysis"; "delivers leading defect-escape prevention"; "Crucially, masked hint distillation prevents catastrophic forgetting" (U35); "due to conservative defect-catching thresholds" (U39); "actionable blueprint … pending empirical field validation" | "evaluated it against … baselines"; measured values only; distillation attribution removed; "at the selected operating threshold"; "design proposals that still need field validation"; added what was not evaluated and the next steps (all from Sections 10–11). The frozen triplet sentences at L4 and L8 keep "resolves … without costly retraining" and "confirmed … overcomes" (OT1). |
| Abstract | "In this work, we present an empirical adaptation and deployment analysis"; "attains"; "However, … degrades … in isolation, and executing … requires" | "We adapt … and analyze its deployment"; "reaches"; "Two limitations remain: … lowers small-closure precision when used alone, and multi-frame consensus … would need…" (triplet sentence frozen) |

**Abbreviations defined at first use:** BPM (04:L315), PLC (10:L36), LED (10:L8), TTA (06:L36), ReLU (04:L117). FPN and RPN are no longer redefined.
**Captions** (light edits): Figs. 1, 3, 4, 6, 9, 10, 11, 12, 14, 15, 16; Tables 6, 9, 11, 12 (inflated title words removed). Untouched (frozen triplet content): Figs. 2, 5, 7, 8, 13 and the Algorithm 1 caption. Table notes edited: Table 2 (05:L42), Table 5 (05:L140, wording only), Table 9 (07:L141). The notes for Tables 6, 7, 10 and 13 are unchanged (Table 7: triplet; Table 10: U38; Table 13: V3 pending).
