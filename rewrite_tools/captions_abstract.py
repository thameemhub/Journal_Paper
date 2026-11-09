"""Caption pass (light edits) and abstract. Triplet-describing captions untouched (OT1):
04 L32 (Fig. 2), L110 (Fig. 5), L216 (Fig. 7), L247 (Fig. 8), L278 (Algorithm 1), 08 L45 (Fig. 13)."""
import io
B = 'C:\\Journal_Paper\\manuscript\\'


def apply(fn, NEW):
    p = B + fn
    L = io.open(p, encoding='utf-8', newline='').read().split('\n')
    for n, (start, new) in NEW.items():
        if callable(new):
            new = new(L)
        assert L[n - 1].startswith(start), (fn, n, L[n - 1][:70])
        L[n - 1] = new
    io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
    print('ok', fn, len(NEW))


S = 'sections_rewritten\\'
apply(S + '04_proposed_methodology.tex', {
    11: ('\\caption{Standard Faster R-CNN baseline',
         r'\caption{Standard Faster R-CNN baseline under the Two-Stage Fine-Tuning Approach (TFA). A ResNet-50 backbone with Feature Pyramid Network (FPN) feeds the RPN, and a single box head shares parameters between classification and bounding-box regression. Snowflake icons mark modules frozen during Stage~2 adaptation; flame icons mark trainable predictors.}'),
    49: ('\\caption{Topological architectural change map',
         r'\caption{Architectural change map aligning baseline Faster R-CNN modules (top row) with the corresponding Extreme R-CNN modules (bottom row). Change markers \textsf{C1} through \textsf{C7} indicate modified blocks and newly introduced loss objectives.}'),
    82: ('\\caption{Instance-level sample synthesis pipeline.',
         r'\caption{Instance-level sample synthesis pipeline. (a)~Random photometric perturbations and spatial transformations applied to annotated defect instances. (b)~Placement on a zero-padded neutral canvas, giving context-free training instances. Synthesis increases exemplar variety but may introduce a domain gap for small closures, whose body context is absent.}'),
    185: ('\\caption{Feature-level hint distillation mechanism.',
          r'\caption{Feature-level hint distillation. (a)~Multi-scale FPN feature matching between the student and the frozen teacher across levels $P_2$--$P_6$. (b)~Base-gated supervision: the feature divergence is gated by $\mathbf{1}_{\mathrm{base}}$, so distillation acts on base packaging features and is meant not to inhibit novel defect adaptation.}'),
    269: ('\\caption{Two-stage training lifecycle',
          r'\caption{Two-stage training lifecycle and optimization schedules. Stage~1 optimizes base packaging representations on 681 images. After head surgery to $|\mathcal{C}|+1=6$ classes, Stage~2 adapts on balanced $K=10$ support exemplars with frozen-teacher regularization and early stopping, intended to limit catastrophic forgetting.}'),
    320: ('\\caption{Industrial inspection and few-shot adaptation engineering lifecycle.',
          r'\caption{Industrial inspection and few-shot adaptation lifecycle. Panel~(a): offline base pre-training and qualification audit. Panel~(b): support acquisition ($K=10$), Extreme R-CNN adaptation, confidence threshold calibration ($\gamma^* = 0.60$), and the proposed inline conveyor deployment with pneumatic fail-safe actuation.}'),
})
apply(S + '05_dataset_experimental_design.tex', {
    13: ('\\caption{Industrial container inspection dataset partitioning',
         r'\caption{Dataset partitioning and evaluation protocol. The corpus (716 images, 5 classes) is split into base pre-training (681 images), validation (10 images), and held-out test (25 images, 92 ground-truth annotations) sets. Novel defect annotations are removed for base training, following the few-shot evaluation protocol.}'),
})
apply(S + '07_results_comparative_analysis.tex', {
    12: ('\\caption{Comprehensive Detection Performance Matrix}', r'\caption{Detection Performance Comparison}'),
    79: ('\\caption{Few-shot novel defect adaptation trajectory',
         r'\caption{Novel defect $n\mathrm{AP}_{50}$ across support set scales $K \in \{1, 5, 10, 15\}$ (mean over 3 seeds). Faster R-CNN with linear fine-tuning plateaus and loses base accuracy beyond $K=5$; Extreme R-CNN reaches $92.4\%$ at $K=10$ while retaining base accuracy.}'),
    125: ('\\caption{Granular Per-Seed Performance Evaluation}', r'\caption{Per-Seed Performance of Extreme R-CNN}'),
})
apply(S + '08_ablation_study.tex', {
    24: ('\\caption{Progressive Component Ablation Results Matrix}', r'\caption{Progressive Component Ablation Results}'),
})
apply(S + '09_error_analysis_discussion.tex', {
    12: ('\\caption{Discrete Test Confusion Matrices and Escape Audits}', r'\caption{Test Confusion Matrices and Defect Escapes}'),
    90: ('\\caption{Normalized category confusion matrices',
         r'\caption{Normalized category confusion matrices on the 25 held-out test frames (Seed 0). (a)~Extreme R-CNN ($K=10$): $100\%$ accuracy on \textit{crumbled} and $93.3\%$ on \textit{no-cap}; \textit{not-crumbled} predictions disperse ($44.4\%$ discrete recall) at the operating threshold calibrated for macro $\mathrm{F}_1$ on validation. (b)~Full-data Faster R-CNN supervised upper bound.}'),
    103: ('\\caption{Pixel-level shaded spatial error diagnostics',
          r'\caption{Pixel-level error maps for four representative test containers ($640\times 640$ pixels). Pixels are labeled True Positive (white), True Negative (black), False Positive (red), or False Negative (green), with solid cyan ground-truth outlines and dashed amber predicted bounding boxes. Row~1: compliant container; Row~2: missing closure; Row~3: structural collapse; Row~4: compound defect.}'),
    116: ('\\caption{Multi-class bounding box and semi-transparent',
          r'\caption{Multi-class bounding box and semi-transparent segmentation mask overlays for the four test scenarios. Color coding: caps (cornflower blue), labels (neutral gray), undamaged bodies (steel blue), missing closures (coral red), and structural collapses (crimson). Confidence scores are post-calibration.}'),
})


def abstract(L):
    s = L[111]
    v = s[s.index('Built upon a Two-Stage Fine-Tuning Approach'):s.index('visually confusable defect boundaries.') + len('visually confusable defect boundaries.')]
    return ('Automated high-speed container packaging lines need continuous visual inspection to catch structural deformation and closure defects, but annotated defect samples are scarce. '
            'We adapt Extreme R-CNN to few-shot container inspection on conveyor lines and analyze its deployment. ' + v +
            r' On an industrial bottling dataset of 716 images in five component and defect categories, with ten support shots per class and three randomized seeds, Extreme R-CNN reaches a novel mean Average Precision ($n\mathrm{AP}_{50}$) of $92.4\% \pm 2.4\%$ and an average defect false negative rate of $7.1\% \pm 3.6\%$, while keeping base packaging accuracy at $97.1\% \pm 1.5\%$.'
            r' Two limitations remain: zero-padded canvas synthesis creates a context domain gap that lowers small-closure precision when used alone, and multi-frame consensus voting at line speed would need hardware pipelining beyond sequential single-GPU throughput.')


apply('main_ijprai_rewritten.tex', {112: ('Automated high-speed container packaging lines', abstract)})
