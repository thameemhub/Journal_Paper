"""Round 27 (2026-11-19): make the method text describe the code that produced the reported results
(Model_CODE\\Model.ipynb, audited in model_rebuild_DRAFT\\CODE_AUDIT_DRAFT.md, items D1-D9).
Author's instruction: "finish the paper works and send me the draft with previous results".
No number in any table or results sentence changes. Applied to the copy manuscript_r27_DRAFT only.
Each edit: (file, old, new, audit item). Every old string must occur exactly once."""
import os, sys
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r27_DRAFT')
S = 'sections_rewritten/'
E = []
def e(f, old, new, item):
    E.append((f, old, new, item))

M4, M5, M6, M8, M11 = S + '04_proposed_methodology.tex', S + '05_dataset_experimental_design.tex', \
    S + '06_implementation_details.tex', S + '08_ablation_study.tex', S + '11_limitations_future_work.tex'

# ---- D7: synthesis is applied to every support entry, photometric only ----
e(M4, r'Training images containing defects (\textit{no-cap}, \textit{crumbled}) first pass through \textbf{Sample Synthesis}, which places',
      r'Support images of all five classes first pass through \textbf{Sample Synthesis} (with probability $0.5$), which places', 'D7')
e(M4, r'that blends defect crops onto zero-padded canvases', r'that places instance crops onto zero-padded canvases', 'D7')
e(M4, r'(a)~Random photometric perturbations and spatial transformations applied to annotated defect instances.',
      r'(a)~Random photometric perturbations applied to annotated instances.', 'D7')
e(M4, r'Each annotated defect $(b_i, c_i)$ in a \textbf{1. Support Sample}', r'Each annotated instance $(b_i, c_i)$ in a \textbf{1. Support Sample}', 'D7')

# ---- D1: batch-hard triplet mining ----
e(M4, r'and supervises the semi-hard \textbf{Triplet Loss}', r'and supervises the batch-hard \textbf{Triplet Loss}', 'D1')
e(M4, r'We add an online semi-hard cosine triplet metric loss', r'We add an online batch-hard cosine triplet metric loss', 'D1')
e(M4, r'During each training iteration, an online semi-hard mining strategy selects informative triplets per mini-batch to guide gradient updates. For each anchor representation $a$ and positive instance $p$ sharing the same ground-truth class label ($y_p = y_a$), the algorithm identifies all negative instances $n$ ($y_n \neq y_a$) that satisfy $S_{an} < S_{ap}$ and $S_{an} + m > S_{ap}$, where $S_{ij} = \hat{\mathbf{v}}_i^\top \hat{\mathbf{v}}_j$ denotes pairwise cosine similarity. Mined semi-hard negatives provide moderate, non-vanishing gradient magnitudes that actively accelerate cluster separation without triggering gradient instability or representation collapse throughout Stage~2 adaptation.',
      r'During each training iteration, an online batch-hard mining strategy selects triplets from the sampled RoIs of the mini-batch. Up to 64 foreground RoIs are drawn as anchors, and up to 64 background RoIs are added, which serve only as negatives. For each anchor $a$, the hardest positive $p$ is the RoI of the same class ($y_p = y_a$) with the lowest similarity $S_{ap}$, and the hardest negative $n$ is the RoI of a different class or of the background with the highest similarity $S_{an}$, where $S_{ij} = \hat{\mathbf{v}}_i^\top \hat{\mathbf{v}}_j$ denotes pairwise cosine similarity. Anchors without a positive or a negative in the mini-batch contribute no loss.', 'D1')
e(M4, r'\caption{Extreme R-CNN: Two-Stage Few-Shot Adaptation with Semi-Hard Triplet Mining}',
      r'\caption{Extreme R-CNN: Two-Stage Few-Shot Adaptation with Batch-Hard Triplet Mining}', 'D1')
e(M4, r'margin $m{=}0.3$, batch cap $N_{\max}{=}128$.', r'margin $m{=}0.3$, anchor cap $N_{\max}{=}64$.', 'D1')
e(M4, r'\STATE \textbf{// Semi-Hard Triplet Mining}', r'\STATE \textbf{// Batch-Hard Triplet Mining}', 'D1')
e(M4, r'\FOR{each anchor $a$, positive $p$ ($y_p{=}y_a$)}', r'\FOR{each of up to $N_{\max}$ foreground anchors $a$}', 'D1')
e(M4, r'\STATE Find semi-hard negatives: $\mathcal{N}_{\mathrm{semi}} = \{n : S_{an} < S_{ap} \text{ and } S_{an} + m > S_{ap}\}$.',
      r'\STATE Hardest positive: $p^* = \arg\min_{p:\, y_p = y_a,\, p \neq a} S_{ap}$.', 'D1')
e(M4, r'\STATE Select $n^* = \arg\max_{n \in \mathcal{N}_{\mathrm{semi}}} S_{an}$ (fallback: hardest negative if $\mathcal{N}_{\mathrm{semi}} = \emptyset$).',
      r'\STATE Hardest negative: $n^* = \arg\max_{n:\, y_n \neq y_a} S_{an}$ (up to 64 background RoIs are negatives only).', 'D1')
e(M4, r'\STATE Append $(a, p, n^*)$ to $\mathcal{T}$ until $|\mathcal{T}| \ge N_{\max}$.', r'\STATE Append $(a, p^*, n^*)$ to $\mathcal{T}$.', 'D1')

# ---- D2: SGD, not AdamW ----
e(M4, r'We use a staged AdamW schedule with automatic mixed precision and a fractional $0.1\times$ backbone learning rate multiplier.',
      r'We train in two stages with SGD (momentum $0.9$, weight decay $10^{-4}$), automatic mixed precision and a fractional $0.1\times$ learning rate multiplier for the unfrozen backbone layers.', 'D2')
e(M4, r'on $\mathcal{D}_{\mathrm{base}}$ (AdamW, RFS $t{=}0.5$).', r'on $\mathcal{D}_{\mathrm{base}}$ (SGD, RFS $t{=}0.5$).', 'D2')
e(M6, r'We optimize with AdamW (weight decay $10^{-4}$) and cosine learning-rate annealing.',
      r'We optimize with SGD (momentum $0.9$, weight decay $10^{-4}$), with a linear warm-up followed by cosine learning-rate annealing.', 'D2')

# ---- D3: only C5 (layer4) of the backbone is unfrozen ----
e(M4, r'expand classifier to $|\mathcal{C}|{+}1$ classes; unfreeze $C_1$--$C_5$, FPN, RPN, RoI heads.',
      r'expand classifier to $|\mathcal{C}|{+}1$ classes; unfreeze $C_5$, FPN, RPN head, RoI heads ($C_1$--$C_4$ stay frozen).', 'D3')
e(M6, r'the entire ResNet backbone (all 5 residual stages), the FPN lateral connections, the RPN heads, and the decoupled RoI heads (Section~\ref{subsec:head_architecture}) are trainable.',
      r'the last ResNet stage ($C_5$), the FPN, the RPN head, and the decoupled RoI heads (Section~\ref{subsec:head_architecture}) are trainable; stages $C_1$--$C_4$ stay frozen.', 'D3')
e(M6, r'the backbone uses a fractional learning rate multiplier:', r'$C_5$, the FPN and the RPN head use a fractional learning rate multiplier:', 'D3')
e(M8, r'all backbone residual stages ($C_1$--$C_5$), FPN lateral layers, RPN heads, and decoupled RoI heads are set to trainable status',
      r'the last backbone stage ($C_5$), the FPN, the RPN head, and the decoupled RoI heads are set to trainable status', 'D3')
e(M8, r'optimizing the full $48.63$ million parameter network under low-shot supervision.',
      r'training $48.63$ million parameters under low-shot supervision.', 'D3')

# ---- D4: Stage-2 checkpoint / early stopping on validation mAP50 over all classes ----
e(M4, r'evaluates both novel-category $n\mathrm{AP}_{50}$ and base-category $b\mathrm{AP}_{50}$ every 5 epochs. Early stopping with a patience of 6 validation checks halts Stage~2 fine-tuning when validation novel AP stops improving, to avoid late-stage memorization of the sparse support instances. Checkpoints are logged based on the harmonic mean of base retention and novel detection accuracy.',
      r'evaluates validation $\mathrm{mAP}_{50}$ over all classes every 5 epochs and logs $n\mathrm{AP}_{50}$ and $b\mathrm{AP}_{50}$ alongside. Early stopping with a patience of 6 validation checks halts Stage~2 fine-tuning when validation $\mathrm{mAP}_{50}$ stops improving, to avoid late-stage memorization of the sparse support instances, and the checkpoint with the highest validation $\mathrm{mAP}_{50}$ is kept.', 'D4')
e(M6, r'Base training runs for 20 epochs with a mini-batch size of 4', r'Base training runs for at most 20 epochs with a mini-batch size of 4', 'D4 (Stage 1)')
e(M6, r'and early stopping with a patience of 6 epochs on validation mAP.', r'and early stopping with a patience of 6 epochs on the validation base-class $\mathrm{mAP}_{50}$ of the EMA model.', 'D4 (Stage 1)')
e(M6, r'Base pre-training took about 13.5 minutes (wall-clock) for 20 epochs.', r'Base pre-training took about 13.5 minutes (wall-clock).', 'D4 (Stage 1)')

# ---- D5: threshold rule ----
e(M6, r'candidate thresholds $\gamma_{\mathrm{conf}} \in [0.30, 0.90]$ in steps of $0.05$. The operating threshold $\gamma_{\mathrm{conf}}^*$ is the one that maximizes the macro $\mathrm{F}_1$-score across novel defect classes while constraining false alarms on base classes.',
      r'candidate thresholds $\gamma_{\mathrm{conf}} \in [0.10, 0.95]$ in steps of $0.05$. The operating threshold $\gamma_{\mathrm{conf}}^*$ is the one that maximizes the macro $\mathrm{F}_1$-score over all five classes; ties go to the lowest threshold.', 'D5')
e(M11, r'which was selected to maximize macro $\mathrm{F}_1$ on the novel classes;', r'which was selected to maximize macro $\mathrm{F}_1$ over all five classes;', 'D5')
e(M6, r'we measure inference latency and validation $\mathrm{mAP}_{50}$ at short-side resolutions', r'we measure validation $\mathrm{mAP}_{50}$ at short-side resolutions', 'latency not measured')

# ---- D6: COCO initialization covers the whole detector ----
e(M6, r"The backbone is initialized with torchvision's default MS COCO pre-trained weights. MS COCO contains the \textit{bottle} category (class index 39/44), so the early convolutional filters already encode edge and shape features of container boundaries.",
      r"The detector (backbone, FPN, RPN and convolutional box head) is initialized with torchvision's MS COCO pre-trained Faster R-CNN weights; only the predictor and the classification MLP are newly initialized. MS COCO contains the \textit{bottle} category (class index 39/44), so the backbone filters, the RPN and the box head have already learned to localize bottles as foreground.", 'D6')

# ---- D8: lambda values were fixed, not tuned ----
e(M4, r'represent the optimal empirical weighting hyperparameters identified through systematic validation grid search. Setting the hint distillation scaling parameter to $\lambda_d = 10.0$ provides sufficiently strong intermediate feature anchoring across FPN pyramid levels to prevent representational drift on base categories, while the metric loss coefficient $\lambda_t = 0.5$ enforces sharp angular clustering without destabilizing the linear classification weights.',
      r'were fixed before training and used in every run; they were not tuned on our data. The hint weight $\lambda_d = 10.0$ is intended to anchor the FPN features against drift on base categories, and the metric weight $\lambda_t = 0.5$ is intended to cluster embeddings by angle without destabilizing the classification weights.', 'D8')

# ---- D9: leakage audit as run ----
e(M5, r'We therefore audited the splits for leakage. We computed pairwise perceptual hashes and normalized mean squared error (NMSE) matrices across all 716 frames, and checked every image pair with perceptual similarity above 95\% for session and bottle identity. All 25 test frames come from distinct packaging sessions and unique physical containers, with no temporal overlap with the 681 training images, so the reported test results are not inflated by near-duplicate frames.',
      r'We therefore audited the splits for leakage. We computed a 256-bit difference hash (dHash) for each of the 716 frames and flagged image pairs within a Hamming distance of 10 as near-duplicates. Eight of the 25 test frames (15 image pairs) and 2 of the 10 validation frames have at least one near-duplicate in the training split, among them frames from the same video sequence and re-exports of the same source image. These frames were kept, so the official split was used unchanged; the test results may therefore be optimistic (Section~\ref{sec:limitations_future_work}).', 'D9')
e(M11, r'Tenth, the backbone was initialized from MS~COCO pre-trained weights, so leakage of COCO label information cannot be excluded (Section~\ref{subsec:base_pretraining_details}).',
      r'Tenth, the detector was initialized from MS~COCO pre-trained weights, so leakage of COCO label information cannot be excluded (Section~\ref{subsec:base_pretraining_details}). Eleventh, 8 of the 25 test frames have near-duplicates in the training split (Section~\ref{subsec:data_leakage_audit}); a split grouped by near-duplicates would give a more reliable test estimate.', 'D9')

# ---- software versions: the stated pair does not exist ----
e(M6, r'All experiments were implemented in Python 3.10 with native PyTorch 2.12.0, Torchvision 0.17.0, and PyCOCOTools,',
      r'All experiments were implemented in Python with PyTorch, Torchvision and PyCOCOTools,', 'versions')

# ---- figures ----
F3, F6 = 'figures/src/fig3_change_map.tex', 'figures/src/fig6_deployment_pipeline.tex'
e(F3, r'{Semi-Hard\\Triplet}', r'{Batch-Hard\\Triplet}', 'D1 (Fig. 3)')
e(F6, r'{Extreme R-CNN\\$46.8\,\mathrm{ms}$ Latency}', r'{Extreme R-CNN\\Inference}', 'latency not measured (Fig. 17)')


def apply(base, dry=False):
    log = []
    for f, old, new, item in E:
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        n = s.count(old)
        assert n == 1, (f, item, n, old[:80])
        if not dry:
            s = s.replace(old, new)
            open(p, 'wb').write(s.encode('utf-8'))
        log.append((f, item, old, new))
    return log


if __name__ == '__main__':
    log = apply(M, dry='--dry' in sys.argv)
    print('%d edits %s' % (len(log), 'checked' if '--dry' in sys.argv else 'applied'))
