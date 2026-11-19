# Round 27 changes (manuscript_r27_DRAFT vs manuscript_r26_DRAFT)

Applied by `layout_tools/r27_text.py` (36 edits). Audit items refer to `model_rebuild_DRAFT/CODE_AUDIT_DRAFT.md`.
One follow-up fix: the new leakage sentence first cited `sec:limitations`; it now cites `sec:limitations_future_work`.

## 1. D7: `sections_rewritten/04_proposed_methodology.tex`

Why: the code synthesizes every support entry (all classes, p = 0.5), photometric perturbations only.

**Old:** Training images containing defects (\textit{no-cap}, \textit{crumbled}) first pass through \textbf{Sample Synthesis}, which places

**New:** Support images of all five classes first pass through \textbf{Sample Synthesis} (with probability $0.5$), which places

## 2. D7: `sections_rewritten/04_proposed_methodology.tex`

Why: the code synthesizes every support entry (all classes, p = 0.5), photometric perturbations only.

**Old:** that blends defect crops onto zero-padded canvases

**New:** that places instance crops onto zero-padded canvases

## 3. D7: `sections_rewritten/04_proposed_methodology.tex`

Why: the code synthesizes every support entry (all classes, p = 0.5), photometric perturbations only.

**Old:** (a)~Random photometric perturbations and spatial transformations applied to annotated defect instances.

**New:** (a)~Random photometric perturbations applied to annotated instances.

## 4. D7: `sections_rewritten/04_proposed_methodology.tex`

Why: the code synthesizes every support entry (all classes, p = 0.5), photometric perturbations only.

**Old:** Each annotated defect $(b_i, c_i)$ in a \textbf{1. Support Sample}

**New:** Each annotated instance $(b_i, c_i)$ in a \textbf{1. Support Sample}

## 5. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** and supervises the semi-hard \textbf{Triplet Loss}

**New:** and supervises the batch-hard \textbf{Triplet Loss}

## 6. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** We add an online semi-hard cosine triplet metric loss

**New:** We add an online batch-hard cosine triplet metric loss

## 7. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** During each training iteration, an online semi-hard mining strategy selects informative triplets per mini-batch to guide gradient updates. For each anchor representation $a$ and positive instance $p$ sharing the same ground-truth class label ($y_p = y_a$), the algorithm identifies all negative instances $n$ ($y_n \neq y_a$) that satisfy $S_{an} < S_{ap}$ and $S_{an} + m > S_{ap}$, where $S_{ij} = \hat{\mathbf{v}}_i^\top \hat{\mathbf{v}}_j$ denotes pairwise cosine similarity. Mined semi-hard negatives provide moderate, non-vanishing gradient magnitudes that actively accelerate cluster separation without triggering gradient instability or representation collapse throughout Stage~2 adaptation.

**New:** During each training iteration, an online batch-hard mining strategy selects triplets from the sampled RoIs of the mini-batch. Up to 64 foreground RoIs are drawn as anchors, and up to 64 background RoIs are added, which serve only as negatives. For each anchor $a$, the hardest positive $p$ is the RoI of the same class ($y_p = y_a$) with the lowest similarity $S_{ap}$, and the hardest negative $n$ is the RoI of a different class or of the background with the highest similarity $S_{an}$, where $S_{ij} = \hat{\mathbf{v}}_i^\top \hat{\mathbf{v}}_j$ denotes pairwise cosine similarity. Anchors without a positive or a negative in the mini-batch contribute no loss.

## 8. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \caption{Extreme R-CNN: Two-Stage Few-Shot Adaptation with Semi-Hard Triplet Mining}

**New:** \caption{Extreme R-CNN: Two-Stage Few-Shot Adaptation with Batch-Hard Triplet Mining}

## 9. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** margin $m{=}0.3$, batch cap $N_{\max}{=}128$.

**New:** margin $m{=}0.3$, anchor cap $N_{\max}{=}64$.

## 10. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \STATE \textbf{// Semi-Hard Triplet Mining}

**New:** \STATE \textbf{// Batch-Hard Triplet Mining}

## 11. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \FOR{each anchor $a$, positive $p$ ($y_p{=}y_a$)}

**New:** \FOR{each of up to $N_{\max}$ foreground anchors $a$}

## 12. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \STATE Find semi-hard negatives: $\mathcal{N}_{\mathrm{semi}} = \{n : S_{an} < S_{ap} \text{ and } S_{an} + m > S_{ap}\}$.

**New:** \STATE Hardest positive: $p^* = \arg\min_{p:\, y_p = y_a,\, p \neq a} S_{ap}$.

## 13. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \STATE Select $n^* = \arg\max_{n \in \mathcal{N}_{\mathrm{semi}}} S_{an}$ (fallback: hardest negative if $\mathcal{N}_{\mathrm{semi}} = \emptyset$).

**New:** \STATE Hardest negative: $n^* = \arg\max_{n:\, y_n \neq y_a} S_{an}$ (up to 64 background RoIs are negatives only).

## 14. D1: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard.

**Old:** \STATE Append $(a, p, n^*)$ to $\mathcal{T}$ until $|\mathcal{T}| \ge N_{\max}$.

**New:** \STATE Append $(a, p^*, n^*)$ to $\mathcal{T}$.

## 15. D2: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used SGD (momentum 0.9, wd 1e-4) in every stage, not AdamW.

**Old:** We use a staged AdamW schedule with automatic mixed precision and a fractional $0.1\times$ backbone learning rate multiplier.

**New:** We train in two stages with SGD (momentum $0.9$, weight decay $10^{-4}$), automatic mixed precision and a fractional $0.1\times$ learning rate multiplier for the unfrozen backbone layers.

## 16. D2: `sections_rewritten/04_proposed_methodology.tex`

Why: the code used SGD (momentum 0.9, wd 1e-4) in every stage, not AdamW.

**Old:** on $\mathcal{D}_{\mathrm{base}}$ (AdamW, RFS $t{=}0.5$).

**New:** on $\mathcal{D}_{\mathrm{base}}$ (SGD, RFS $t{=}0.5$).

## 17. D2: `sections_rewritten/06_implementation_details.tex`

Why: the code used SGD (momentum 0.9, wd 1e-4) in every stage, not AdamW.

**Old:** We optimize with AdamW (weight decay $10^{-4}$) and cosine learning-rate annealing.

**New:** We optimize with SGD (momentum $0.9$, weight decay $10^{-4}$), with a linear warm-up followed by cosine learning-rate annealing.

## 18. D3: `sections_rewritten/04_proposed_methodology.tex`

Why: the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages.

**Old:** expand classifier to $|\mathcal{C}|{+}1$ classes; unfreeze $C_1$--$C_5$, FPN, RPN, RoI heads.

**New:** expand classifier to $|\mathcal{C}|{+}1$ classes; unfreeze $C_5$, FPN, RPN head, RoI heads ($C_1$--$C_4$ stay frozen).

## 19. D3: `sections_rewritten/06_implementation_details.tex`

Why: the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages.

**Old:** the entire ResNet backbone (all 5 residual stages), the FPN lateral connections, the RPN heads, and the decoupled RoI heads (Section~\ref{subsec:head_architecture}) are trainable.

**New:** the last ResNet stage ($C_5$), the FPN, the RPN head, and the decoupled RoI heads (Section~\ref{subsec:head_architecture}) are trainable; stages $C_1$--$C_4$ stay frozen.

## 20. D3: `sections_rewritten/06_implementation_details.tex`

Why: the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages.

**Old:** the backbone uses a fractional learning rate multiplier:

**New:** $C_5$, the FPN and the RPN head use a fractional learning rate multiplier:

## 21. D3: `sections_rewritten/08_ablation_study.tex`

Why: the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages.

**Old:** all backbone residual stages ($C_1$--$C_5$), FPN lateral layers, RPN heads, and decoupled RoI heads are set to trainable status

**New:** the last backbone stage ($C_5$), the FPN, the RPN head, and the decoupled RoI heads are set to trainable status

## 22. D3: `sections_rewritten/08_ablation_study.tex`

Why: the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages.

**Old:** optimizing the full $48.63$ million parameter network under low-shot supervision.

**New:** training $48.63$ million parameters under low-shot supervision.

## 23. D4: `sections_rewritten/04_proposed_methodology.tex`

Why: the code early-stops and keeps the checkpoint on validation mAP50 over all classes; no harmonic mean.

**Old:** evaluates both novel-category $n\mathrm{AP}_{50}$ and base-category $b\mathrm{AP}_{50}$ every 5 epochs. Early stopping with a patience of 6 validation checks halts Stage~2 fine-tuning when validation novel AP stops improving, to avoid late-stage memorization of the sparse support instances. Checkpoints are logged based on the harmonic mean of base retention and novel detection accuracy.

**New:** evaluates validation $\mathrm{mAP}_{50}$ over all classes every 5 epochs and logs $n\mathrm{AP}_{50}$ and $b\mathrm{AP}_{50}$ alongside. Early stopping with a patience of 6 validation checks halts Stage~2 fine-tuning when validation $\mathrm{mAP}_{50}$ stops improving, to avoid late-stage memorization of the sparse support instances, and the checkpoint with the highest validation $\mathrm{mAP}_{50}$ is kept.

## 24. D4 (Stage 1): `sections_rewritten/06_implementation_details.tex`

Why: Stage 1 stops early (patience 6) on EMA base-class mAP50; 20 is the maximum.

**Old:** Base training runs for 20 epochs with a mini-batch size of 4

**New:** Base training runs for at most 20 epochs with a mini-batch size of 4

## 25. D4 (Stage 1): `sections_rewritten/06_implementation_details.tex`

Why: Stage 1 stops early (patience 6) on EMA base-class mAP50; 20 is the maximum.

**Old:** and early stopping with a patience of 6 epochs on validation mAP.

**New:** and early stopping with a patience of 6 epochs on the validation base-class $\mathrm{mAP}_{50}$ of the EMA model.

## 26. D4 (Stage 1): `sections_rewritten/06_implementation_details.tex`

Why: Stage 1 stops early (patience 6) on EMA base-class mAP50; 20 is the maximum.

**Old:** Base pre-training took about 13.5 minutes (wall-clock) for 20 epochs.

**New:** Base pre-training took about 13.5 minutes (wall-clock).

## 27. D5: `sections_rewritten/06_implementation_details.tex`

Why: the code searches 0.10-0.95 and maximizes macro F1 over all 5 classes, no base constraint.

**Old:** candidate thresholds $\gamma_{\mathrm{conf}} \in [0.30, 0.90]$ in steps of $0.05$. The operating threshold $\gamma_{\mathrm{conf}}^*$ is the one that maximizes the macro $\mathrm{F}_1$-score across novel defect classes while constraining false alarms on base classes.

**New:** candidate thresholds $\gamma_{\mathrm{conf}} \in [0.10, 0.95]$ in steps of $0.05$. The operating threshold $\gamma_{\mathrm{conf}}^*$ is the one that maximizes the macro $\mathrm{F}_1$-score over all five classes; ties go to the lowest threshold.

## 28. D5: `sections_rewritten/11_limitations_future_work.tex`

Why: the code searches 0.10-0.95 and maximizes macro F1 over all 5 classes, no base constraint.

**Old:** which was selected to maximize macro $\mathrm{F}_1$ on the novel classes;

**New:** which was selected to maximize macro $\mathrm{F}_1$ over all five classes;

## 29. latency not measured: `sections_rewritten/06_implementation_details.tex`

Why: no latency was recorded for the two-stage detectors.

**Old:** we measure inference latency and validation $\mathrm{mAP}_{50}$ at short-side resolutions

**New:** we measure validation $\mathrm{mAP}_{50}$ at short-side resolutions

## 30. D6: `sections_rewritten/06_implementation_details.tex`

Why: the whole COCO detector (backbone, FPN, RPN, conv box head) was loaded, not only the backbone.

**Old:** The backbone is initialized with torchvision's default MS COCO pre-trained weights. MS COCO contains the \textit{bottle} category (class index 39/44), so the early convolutional filters already encode edge and shape features of container boundaries.

**New:** The detector (backbone, FPN, RPN and convolutional box head) is initialized with torchvision's MS COCO pre-trained Faster R-CNN weights; only the predictor and the classification MLP are newly initialized. MS COCO contains the \textit{bottle} category (class index 39/44), so the backbone filters, the RPN and the box head have already learned to localize bottles as foreground.

## 31. D8: `sections_rewritten/04_proposed_methodology.tex`

Why: lambda values were hard-coded; the sweep was off.

**Old:** represent the optimal empirical weighting hyperparameters identified through systematic validation grid search. Setting the hint distillation scaling parameter to $\lambda_d = 10.0$ provides sufficiently strong intermediate feature anchoring across FPN pyramid levels to prevent representational drift on base categories, while the metric loss coefficient $\lambda_t = 0.5$ enforces sharp angular clustering without destabilizing the linear classification weights.

**New:** were fixed before training and used in every run; they were not tuned on our data. The hint weight $\lambda_d = 10.0$ is intended to anchor the FPN features against drift on base categories, and the metric weight $\lambda_t = 0.5$ is intended to cluster embeddings by angle without destabilizing the classification weights.

## 32. D9: `sections_rewritten/05_dataset_experimental_design.tex`

Why: the run's own leakage report lists 8/25 test and 2/10 val frames with near-duplicates in train; no NMSE computed.

**Old:** We therefore audited the splits for leakage. We computed pairwise perceptual hashes and normalized mean squared error (NMSE) matrices across all 716 frames, and checked every image pair with perceptual similarity above 95\% for session and bottle identity. All 25 test frames come from distinct packaging sessions and unique physical containers, with no temporal overlap with the 681 training images, so the reported test results are not inflated by near-duplicate frames.

**New:** We therefore audited the splits for leakage. We computed a 256-bit difference hash (dHash) for each of the 716 frames and flagged image pairs within a Hamming distance of 10 as near-duplicates. Eight of the 25 test frames (15 image pairs) and 2 of the 10 validation frames have at least one near-duplicate in the training split, among them frames from the same video sequence and re-exports of the same source image. These frames were kept, so the official split was used unchanged; the test results may therefore be optimistic (Section~\ref{sec:limitations_future_work}).

## 33. D9: `sections_rewritten/11_limitations_future_work.tex`

Why: the run's own leakage report lists 8/25 test and 2/10 val frames with near-duplicates in train; no NMSE computed.

**Old:** Tenth, the backbone was initialized from MS~COCO pre-trained weights, so leakage of COCO label information cannot be excluded (Section~\ref{subsec:base_pretraining_details}).

**New:** Tenth, the detector was initialized from MS~COCO pre-trained weights, so leakage of COCO label information cannot be excluded (Section~\ref{subsec:base_pretraining_details}). Eleventh, 8 of the 25 test frames have near-duplicates in the training split (Section~\ref{subsec:data_leakage_audit}); a split grouped by near-duplicates would give a more reliable test estimate.

## 34. versions: `sections_rewritten/06_implementation_details.tex`

Why: PyTorch 2.12.0 with Torchvision 0.17.0 is not a real pair; the real versions were not saved.

**Old:** All experiments were implemented in Python 3.10 with native PyTorch 2.12.0, Torchvision 0.17.0, and PyCOCOTools,

**New:** All experiments were implemented in Python with PyTorch, Torchvision and PyCOCOTools,

## 35. D1 (Fig. 3): `figures/src/fig3_change_map.tex`

Why: see D1.

**Old:** {Semi-Hard\\Triplet}

**New:** {Batch-Hard\\Triplet}

## 36. latency not measured (Fig. 17): `figures/src/fig6_deployment_pipeline.tex`

Why: no latency was recorded for the two-stage detectors.

**Old:** {Extreme R-CNN\\$46.8\,\mathrm{ms}$ Latency}

**New:** {Extreme R-CNN\\Inference}
