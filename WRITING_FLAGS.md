# Writing flags: content problems noticed but not fixed by the rewrite

Status values: **open** (left as written apart from hype words; authors to decide), **corrected** (settled by the paper's own tables or text and approved by the authors), **pending** (proposed, awaiting approval).
Item IDs follow `WRITING_AUDIT.md` §6.

## Factual corrections pass (2026-11-09)

| ID | Location | Issue | Status |
|---|---|---|---|
| U36 | 07:L83 | "beyond K=5 … base class accuracy collapsing from 78.5% down to 58.6%". In Table 7, 78.5 is the K=1 value. | **corrected** (pending approval): the sentence now states K=1 and K=10. The K=5 value (61.9) is not added. |
| U39 | 09:L68, L90 (caption), L94 | The not-crumbled dispersion is presented as a deliberate, conservative or aggressive threshold. Section 6 (06:L37) says γ_conf was chosen to maximize macro F1 on validation. | **corrected** (pending approval) in Section 9. The same framing remains at **11:L4** ("aggressive defect-catching threshold") and **12:L6** ("conservative defect-catching thresholds"); I will fix those when the rewrite reaches those sections, unless you say otherwise. The cause of the 44.4% recall is still unexplained (open). |
| U40 | 09:L107 (Fig. 15, Row 1) | The text called Faster R-CNN's FP area (44,429 px) "pervasive" and Extreme R-CNN's background suppression "effective", but Extreme R-CNN's FP is larger (74,131 px). `qualitative_counts.csv` also shows Extreme R-CNN with lower TN (123,429) than Faster R-CNN (153,131). | **corrected** (pending approval): the praise is removed and the larger FP area is stated. The deleted sentence was "In high-throughput packaging, this conservative bias protects against escaped defects at the cost of minor secondary manual audit." |
| U40b (new) | 09:L107 | The Row 1 false alarm is a *crumbled* prediction "with confidence 0.57", which is below the stated operating threshold γ* = 0.60 (09:L61, 06:L37). Either the overlay used a lower display threshold, or one of the numbers is wrong. | **open** |
| U41 | 04:L315 | "deterministic sub-50 ms inference latency" vs measured p95 52.4 ms (Table 13). | **corrected** (pending approval): the requirement is now the 100 ms cycle window already named in the same sentence, with the measured p95 and a pointer to Table 13. |
| U42/U43 | Table 13 note (10:L33), 06:L43, 10:L12/L36/L40, 04:L326 | Version and TensorRT inconsistencies. Author supplied PyTorch 2.11.0, Torchvision 0.26.0, CUDA 12.8 and Tesla T4 (2026-11-09). Runtime provenance (a/b) and TensorRT use are still to be confirmed (Q2). Before/after list in REWRITE_CHANGELOG "Version proposals". | **open, proposal pending** |
| U45 | 06:L8 | A visible `\texttt{\textbackslash todo\{RERUN: ImageNet-only pre-training\}}` appears in the PDF. | **open** (AUTHOR_QUESTIONS Q1) |

## Remaining open items (substance unchanged; logged only)

| ID | Location | Issue |
|---|---|---|
| U18 | 04:L258 vs 11:L4 | "Optimal … identified through systematic validation grid search" vs λ_d and m tuning listed as future work. The validation split is 10 images. |
| U21 | 04:L64 | "false rejection of compliant containers remains strictly controlled". FAR_img is never reported. |
| U23 | 04:L311, 06:L14, 06:L24 | Early-stopping and checkpoint criteria are described three different ways. |
| U29 | 08:L54 | "rotation-invariant", but the listed perturbations contain no rotation. |
| U37 | 08:L57 | "closure defect detection plummets". No per-class ablation number exists. |
| U38 | 07:L150 vs 07:L173 note; `dataset_sources.md` | External datasets: text says 3 seeds, note says no multi-seed sampling. `dataset_sources.md` says External A was zero-shot (K=0). |
| U44 | 06:L14 | RFS repeat multipliers are all 1.00×, so RFS had no effect. |
| U46 | 05:L6, 03:L6, Acknowledgment | The primary dataset is described as collected on the authors' conveyor testbed. `dataset_sources.md` and Data Availability identify it as a public Roboflow Universe dataset (CC BY 4.0). Image names in `qualitative_counts.csv` (`vlcsnap-2023-…`, `*.rf.*`) are consistent with a Roboflow export. **Most serious open item.** |
| U47 | 01:L10 vs 05:L72 | crumbled "45–60% of image area" vs median 61.1% in Table 3. **corrected (commit 145f8ca)** |
| U48 | 01:L21, 02:L34, 10:L36 vs Table 6 | YOLO described as "fully supervised". **Corrected in Sections 1 and 2 (commit 2501131); 10:L36 is due in the Section 10 pass.** |
| U49 | 05:L76; 02:L12 | Citations to check: czimmermann2020visual for temporal leakage; carion2020detr for FSOD challenges. |
| U50 | Fig. 2 caption 04:L32 vs 04:L36 | C1–C7 vs C1–C5 and C7. |
| U51 | Table 10 | External C: nAP 0.898 ≈ nAP50 0.910. Worth checking. |

## Table-note checks
(Added as each section's notes are edited. Any note that is wrong for its table is listed here, not rewritten.)
- Table 10 note (07:L173) "without multi-seed sampling" conflicts with 07:L150 (see U38).
- Table 13 note (10:L33) "PyTorch 2.12 / TensorRT" conflicts with 06:L43, with the notebook versions, and with the TensorRT-as-future-work text (U42/U43).

## Section 2: descriptions of cited works to check (left unchanged)

| ID | Location | Claim | Concern |
|---|---|---|---|
| C1 | 02:L6 | koch2015siamese "pioneered pairwise verification… optimized with a contrastive loss" | Siamese networks predate Koch et al. (Bromley et al., 1993). Koch et al. trained with a regularized cross-entropy (logistic) loss, not a contrastive loss. |
| C2 | 02:L12 | "Early architectures adapted Faster R-CNN and FPN…", followed directly by FSRW~\citep{kang2019few} | FSRW is built on YOLOv2, not Faster R-CNN. The sentence order implies otherwise. |
| C3 | 02:L12 | FSOD challenges cited to carion2020detr | DETR is not an FSOD paper (U49). |
| C4 | 02:L20 | FaceNet "introduced the triplet loss" | Triplet-based metric learning predates FaceNet (e.g., Weinberger and Saul, LMNN); FaceNet popularized it for embeddings. |
| C5 | 02:L20 | Cosine similarity "eliminates the scale variance induced by varying bounding-box dimensions" (wang2020, zhang2024) | TFA motivates its cosine classifier by reduced intra-class variance, not bounding-box size. Check that both sources say this. |
| C6 | 02:L30 | lin2017focal "solved the foreground-background imbalance" | "addressed" is the usual wording; kept because it describes another paper's result. |
| C7 | 02:L30 | YOLOv9, YOLOv10 and YOLO11 jointly "combine … dual label assignments … on industrial edge workstations" | Dual label assignment is specific to YOLOv10. "Industrial edge workstations" is not from the cited papers. |
| C8 | 02:L18, L26 | zhang2024extreme (hint distillation "on base-class images only"), jain2022synthetic, zhou2019bottle | Not verifiable here: none of these papers' text is in the project (`working/reference_paper.txt` is a different paper). |

## Triplet loss wording (frozen by author decision, 2026-11-09)

T1/T2 were withdrawn by author decision (Q6 dropped). Triplet-loss wording, Algorithm 1, the Table 11 label and figure labels stay as written. The list of locations is AUTHOR_QUESTIONS OT1.

| ID | Location | Issue |
|---|---|---|
| T3 | figure sources `fig3_loss_flow.tex` ("Siamese"), `fig3_change_map.tex` and `fig_supp3b_triplet_after.tex` ("Semi-Hard"), Fig. 5 box label "Siamese Triplet Loss" | Figure text is TikZ (protected). It is tied to the OT1 resolution. |
| T4 | n/a | Whether the original Extreme R-CNN paper uses "Siamese": the authors will confirm (OT2). |

## C1–C8 status (round 5)

| ID | Status | Source relied on for the candidate wording |
|---|---|---|
| C1 | **applied, author verification pending** (02:L6) | General knowledge of Koch, Zemel and Salakhutdinov, "Siamese Neural Networks for One-shot Image Recognition", ICML Deep Learning Workshop 2015 (loss: regularized cross-entropy on pair similarity). Not from project material. |
| C2 | **applied, author verification pending** (02:L12) | General knowledge of Kang et al., "Few-shot Object Detection via Feature Reweighting", ICCV 2019 (YOLOv2-based meta feature learner). Not from project material. |
| C3 | open, no edit | DETR (Carion et al., ECCV 2020) is a general detector, not FSOD. See AUTHOR_QUESTIONS C3. |
| C4 | **applied, author verification pending** (02:L20); author-approved exception to OT1 | General knowledge of Schroff et al., "FaceNet", CVPR 2015; earlier triplet-based metric learning, e.g., Weinberger and Saul, JMLR 2009 (LMNN). Not from project material. |
| C5 | **applied, author verification pending** (02:L20) | General knowledge of Wang et al., "Frustratingly Simple Few-Shot Object Detection", ICML 2020, Sec. 3 (cosine classifier and reduced intra-class variance). zhang2024extreme not checked. |
| C6 | **applied, author verification pending** (02:L30) | General knowledge of Lin et al., "Focal Loss for Dense Object Detection", ICCV 2017. |
| C7 | **applied, author verification pending** (02:L30) | General knowledge of Wang et al., "YOLOv10", 2024 (consistent dual assignments, NMS-free training) and Wang et al., "YOLOv9", 2024 (PGI, GELAN). |
| C8 | open, no edit | Author to check zhang2024extreme, jain2022synthetic and zhou2019bottle. See AUTHOR_QUESTIONS C8. |

## Section 4 conflicts (sub-pass 4a)

| ID | Location | Issue |
|---|---|---|
| U16b | 04:L40, 04:L64 | The untested decoupled-head claims ("ensures orthogonal gradient propagation and sharp categorical boundaries"; "acquires the requisite sensitivity … without destabilizing shared representations") are inside sentences that also describe the triplet loss. They stay verbatim under OT1. No ablation isolates the decoupled heads. **open** |
| U21 | 04:L64 | "ensuring that false rejection of compliant containers remains strictly controlled": FAR_img is never reported. Verbatim per item 7. **open** |

## Fact-check findings, Sections 7–9 (final pass; numbers left as written)

| ID | Location | Issue | Status |
|---|---|---|---|
| F1 ⚠ | 07:L116 vs Table 8 | The text gives Extreme R-CNN base AP as "97.8% cap, 96.5% label, 97.0% not-crumbled". Table 8 (`tab:per_class_metrics`) gives cap 0.962, label 0.974, not-crumbled 0.978, whose mean of 0.971 matches bAP50. 97.8 matches the Table 8 *not-crumbled* cell; 96.5 and 97.0 match the full-data FRCNN *label* and *cap* cells. The sentence's numbers look transcribed from the wrong cells. **open; author to correct** |
| F2 ⚠ | Table 5 note (05:L140) vs Table 10 | The note says "External Dataset D contains zero base categories", but Table 10 reports $b\mathrm{AP}_{50} = 0.923$ for External Dataset D, and 07:L176 discusses it. **open** |
| F3 ⚠ | 04:L196–L198 | The gate $\mathbf{1}_{\mathrm{base}}(X_b) = 1$ if the image contains *at least one* base annotation. Images with novel defects usually also contain base components (caps, labels, bodies), so the gate may not exclude defect frames as the rationale in L198 assumes. **open** |
| F4 | 09:L6 vs Table 12 note | The text calls the column "MISSED"; the Table 12 note and table use "ESC". **open** (terminology) |
| F5 | 07:L40, L42, L115 | The original claimed the "highest" nAP50/mAP50, the "lowest" FNR, and "leading" per-class AP outright. The full-data FRCNN upper bound is higher (nAP50 0.952, mAP50 0.962, FNR 0.036; no-cap 0.948, crumbled 0.956). Claims are now scoped to the few-shot and limited-data methods. **corrected by scoping (no numbers changed)** |
| F6 | 05:L82 vs 05:L17 | Support sets are drawn "from the base training split" (L82) but "from the training pool" (L17). Novel annotations are removed from the base training set, so novel support boxes must come from the full training split. **open** (wording kept) |
| F7 | 05:L143 (frozen triplet sentence) | "…generalize directly to external … distributions without target-domain retraining" contradicts 07:L150 ("few-shot target adaptation, K=10"). Part of U38. **open** |
| F8 | 10:L33, 04:L324 | Phase 6 / "Production Audit": the 21.4 FPS and 7.1% are offline measurements, not a production audit. The prose now says so; the Fig. 10 box label is unchanged (TikZ). **wording corrected; figure open** |
| F9 | 09:L107 | Verified against `qualitative_counts.csv`: Row 1 FP 44,429 / 74,131, TN 123,429; Row 3 FN 46,552 / 46,910, TP 46,495, FN 1,877; Row 4 TP 114,905, FN 0, Meta FN 63,399. All match. In Row 3, YOLO11s (FN 2,132) also captures the collapse, but the text compares only Faster R-CNN and Meta R-CNN. **noted** |
| F10 | 07:L83, 07:L144, 07:L176 | Verified against Tables 7, 9 and 10: 25 pp gain (0.397 → 0.647); per-seed nAP50 0.950/0.904/0.918 (> 90%); no-cap 0.946/0.884/0.913; external values match. **verified** |
| F11 | 07:L146 | SEM and CI recomputed: σ/√3 gives 0.0139, 0.0087 and 0.0208; with t(2) = 4.303, the CI is 0.924 ± 0.060 = [0.864, 0.984]. **verified** |
| F12 | Fig. 2, 5, 7, 8, 13 captions; Algorithm 1 caption | Untouched under OT1 and still carry "Siamese" and "semi-hard" wording and causal phrasing ("preventing subtle packaging anomalies from being absorbed"). **open, pending OT1/OT2** |
| F13 | 01–12, integers ten and below | Rule 6 asks for integers ten and below to be spelled out. Digits were kept where they are hyperparameters, counts in results, or labels (seeds, phases, rows), because the integrity rule freezes numbers as written. About 40 such digits remain (e.g., "every 5 epochs", "patience of 6", "4 missed"). **author decision** |
