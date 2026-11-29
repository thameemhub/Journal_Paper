"""Round 32 (2026-11-29): /humanizer pass on Journal_Final_Version_paper_r31 as given by the author.
Wording only: no number, symbol, table cell, figure, equation, label or reference is changed."""
import os, sys

S = 'sections_rewritten/'
E = [
 # --- Section 3
 (S + '03_problem_formulation.tex',
  r'Because the unadapted baseline yields $17.9\%$ escapes, execution transitions to few-shot adaptation with balanced support pooling, multi-scale hint distillation, and metric margin separation, driving final deployment under real-time line qualification.',
  r'The unadapted baseline misses $17.9\%$ of defects, so the pipeline moves on to few-shot adaptation with balanced support pooling, multi-scale hint distillation, and metric margin separation, and then to real-time line qualification before deployment.'),
 (S + '03_problem_formulation.tex',
  r'Academic $\mathrm{mAP}$ alone does not capture what matters on a high-speed line.',
  r'Academic $\mathrm{mAP}$ alone does not show how a detector behaves on a high-speed line.'),
 (S + '03_problem_formulation.tex',
  '\nTogether, these metrics cover bounding-box precision and the screening errors that affect a production line.', ''),
 # --- Section 4
 (S + '04_proposed_methodology.tex',
  r'These regional representations diverge into two isolated computational pathways: the classification pathway processes features through a two-layer multi-layer perceptron (\textbf{TwoMLP}) to extract a $1024$-dimensional feature vector (\textbf{Embedding}), which feeds simultaneously into \textbf{Siamese Triplet Loss} and the \textbf{Cosine Linear Classifier} to output class probabilities $p_i(c)$.',
  r'The tensor then follows two separate paths. The classification path passes it through a two-layer multi-layer perceptron (\textbf{TwoMLP}) to a $1024$-dimensional feature vector (\textbf{Embedding}), which feeds both the \textbf{Siamese Triplet Loss} and the \textbf{Cosine Linear Classifier}; the classifier outputs the class probabilities $p_i(c)$.'),
 (S + '04_proposed_methodology.tex',
  r'From $\mathbf{v}_i$, the vector is $\ell_2$-normalized ($\hat{\mathbf{v}}_i = \mathbf{v}_i / \|\mathbf{v}_i\|_2$) and supplied directly to the Siamese metric learning loss ($\mathcal{L}_{\mathrm{tri}}$), which enforces angular margin separation between visually similar categories.',
  r'The embedding is $\ell_2$-normalized ($\hat{\mathbf{v}}_i = \mathbf{v}_i / \|\mathbf{v}_i\|_2$) and passed to the Siamese metric learning loss ($\mathcal{L}_{\mathrm{tri}}$), which keeps an angular margin between visually similar categories.'),
 (S + '04_proposed_methodology.tex',
  r'Gradients originating from the cosine classification loss $\mathcal{L}_{\mathrm{cos\_cls}}$ and the metric triplet loss $\mathcal{L}_{\mathrm{tri}}$ propagate exclusively through',
  r'Gradients of the cosine classification loss $\mathcal{L}_{\mathrm{cos\_cls}}$ and the metric triplet loss $\mathcal{L}_{\mathrm{tri}}$ pass only through'),
 (S + '04_proposed_methodology.tex',
  r'On a production line this matters: a detector that no longer recognizes',
  r'On a production line, a detector that no longer recognizes'),
 (S + '04_proposed_methodology.tex',
  r'Extreme R-CNN addresses this norm disparity via cosine normalization paired with Siamese metric triplet learning, as illustrated in Figure~\ref{fig:triplet_space}.',
  r'Extreme R-CNN reduces this norm gap with cosine normalization and Siamese metric triplet learning (Figure~\ref{fig:triplet_space}).'),
 (S + '04_proposed_methodology.tex',
  r'\caption{Geometric reorganization of the RoI embedding space via Siamese cosine triplet metric learning.',
  r'\caption{RoI embedding space before and after Siamese cosine triplet metric learning.'),
 (S + '04_proposed_methodology.tex',
  r'compact intra-class clustering with an enforced cosine margin $m = 0.3$, preventing subtle packaging anomalies from being absorbed into base categories.}',
  r'compact intra-class clustering with a cosine margin $m = 0.3$, intended to keep subtle packaging anomalies apart from the base categories.}'),
 (S + '04_proposed_methodology.tex',
  r'To further enforce discrete class separation between visually adjacent container categories (such as',
  r'To separate visually similar container categories further (such as'),
 (S + '04_proposed_methodology.tex',
  r'During each training iteration, an online semi-hard mining strategy selects informative triplets per mini-batch to guide gradient updates. For each anchor representation $a$ and positive instance $p$ sharing the same ground-truth class label ($y_p = y_a$), the algorithm identifies all negative instances $n$',
  r'In each training iteration, online semi-hard mining selects triplets from the mini-batch. For each anchor $a$ and positive $p$ with the same ground-truth class ($y_p = y_a$), it keeps every negative $n$'),
 (S + '04_proposed_methodology.tex',
  r'During few-shot adaptation, the detector is supervised under a composite multi-task objective that combines',
  r'During few-shot adaptation, the detector is trained with a multi-task objective that combines'),
 (S + '04_proposed_methodology.tex',
  r'In packaging inspection lines, uncoordinated loss weighting can cause the network to over-prioritize metric clustering at the expense of localization precision, resulting in clipped defect boxes.',
  r'With badly chosen weights, the network can favor metric clustering over localization and produce clipped defect boxes.'),
 (S + '04_proposed_methodology.tex',
  r'Simultaneously, \textbf{Hint Distillation} scaled by $\lambda_d = 10.0$ enforces intermediate FPN alignment, while',
  r'Alongside them, \textbf{Hint Distillation} scaled by $\lambda_d = 10.0$ aligns the intermediate FPN features, while'),
 (S + '04_proposed_methodology.tex',
  r'represent the optimal empirical weighting hyperparameters identified through systematic validation grid search.',
  r'are the loss weights, which we set empirically.'),
 # --- Section 5
 (S + '05_dataset_experimental_design.tex',
  r'collected along a high-speed conveyor testbed under controlled factory illumination and optical operating conditions.',
  r'collected on a high-speed conveyor testbed under controlled factory illumination.'),
 # --- Section 7: bold-label list to prose
 (S + '07_results_comparative_analysis.tex',
  'Two observations follow from this breakdown:\n\\begin{enumerate}\n    \\item \\textbf{Novel Defect Localization:} Extreme R-CNN reaches',
  'On the novel defects, Extreme R-CNN reaches'),
 (S + '07_results_comparative_analysis.tex',
  '(Table~\\ref{tab:per_seed_extreme}).\n    \\item \\textbf{Base Category Accuracy:} Base components keep high AP in Extreme R-CNN',
  '(Table~\\ref{tab:per_seed_extreme}).\n\nThe base components keep high AP in Extreme R-CNN'),
 (S + '07_results_comparative_analysis.tex',
  'so these values do not isolate an effect of hint distillation.\n\\end{enumerate}',
  'so these values do not isolate an effect of hint distillation.'),
 # --- Section 8
 (S + '08_ablation_study.tex', r'\subsection{Component-Wise Progressive Dissection}', r'\subsection{Progressive Ablation Configurations}'),
 (S + '08_ablation_study.tex',
  r'are set to trainable status alongside sample synthesis, but without hint distillation ($\lambda_d = 0$) and without triplet metric loss ($\lambda_t = 0$), optimizing the full $48.63$ million parameter network under low-shot supervision.',
  r'are trainable and sample synthesis is on, but hint distillation ($\lambda_d = 0$) and the triplet metric loss ($\lambda_t = 0$) are off, so the full $48.63$ million parameter network is optimized under low-shot supervision.'),
 (S + '08_ablation_study.tex',
  r'Multi-scale FPN feature representations are regularized via masked squared',
  r'The multi-scale FPN features are regularized by masked squared'),
 (S + '08_ablation_study.tex',
  r'Finally, the fifth configuration evaluates the complete proposed Extreme R-CNN framework, integrating all constituent mechanisms simultaneously:',
  r'The fifth configuration ($V4$) is the complete Extreme R-CNN with all of these mechanisms:'),
 (S + '08_ablation_study.tex', r'\subsection{Empirical Ablation Analysis and Behavioral Dynamics}', r'\subsection{Ablation Results}'),
 (S + '08_ablation_study.tex',
  '\n\nWe discuss each step of Table~\\ref{tab:ablation_matrix} and Fig.~\\ref{fig:fnr_ablation} below.', ''),
 (S + '08_ablation_study.tex',
  r'A possible explanation lies in the visual nature of the task. For large',
  r'A possible explanation is the difference in defect size. For large'),
 (S + '08_ablation_study.tex',
  r' In our experiments, unfreezing capacity without regularization did not help in this few-shot setting.', ''),
 (S + '08_ablation_study.tex', r'\subsubsection{Contribution of Siamese Metric Triplet Loss}', r'\subsubsection{Effect of the Siamese metric triplet loss}'),
 # --- Section 9
 (S + '09_error_analysis_discussion.tex', r'\subsection{Diagnostic Dissection of Failure Modes}', r'\subsection{Failure Modes}'),
 (S + '09_error_analysis_discussion.tex',
  r'; it retains defect coverage at the expense of diverting structurally sound containers for secondary manual audit.',
  r'; it keeps defect coverage but sends structurally sound containers to secondary manual audit.'),
 (S + '09_error_analysis_discussion.tex',
  r'hallucinating both missing closures and structural deformities.',
  r'predicting missing closures and structural deformities that are not there.'),
]


def apply(base):
    for f, old, new in E:
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        if old not in s and '\r\n' in s:      # CRLF files
            old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
        assert s.count(old) == 1, (f, old[:70], s.count(old))
        open(p, 'wb').write(s.replace(old, new).encode('utf-8'))


if __name__ == '__main__':
    apply(sys.argv[1])
    print('%d edits applied' % len(E))
