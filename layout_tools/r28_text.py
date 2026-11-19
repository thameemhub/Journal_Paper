"""Round 28 (2026-11-19): /humanizer pass on the paper as it stands in r26 (author: "do what paper says no change
in it - /humanizer the paper and give final"). Wording only: no number, symbol, method claim, table, figure,
equation or reference changes. Applied to the copy manuscript_r28_DRAFT (copied from r26, not r27)."""
import os, sys
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r28_DRAFT')
S = 'sections_rewritten/'
M4 = S + '04_proposed_methodology.tex'
E = [
 ('main_ijprai_rewritten.tex',
  r'Built upon a Two-Stage Fine-Tuning Approach (TFA) with a ResNet-50 Feature Pyramid Network backbone, the framework incorporates instance-level sample synthesis to promote translation invariance, masked feature hint distillation to prevent base-representation drift, and decoupled detection heads with cosine triplet metric learning to resolve visually confusable defect boundaries.',
  r'The framework builds on the Two-Stage Fine-Tuning Approach (TFA) with a ResNet-50 Feature Pyramid Network backbone. It adds instance-level sample synthesis for translation invariance, masked feature hint distillation against drift of the base representations, and decoupled detection heads with cosine triplet metric learning to separate defects that look alike.',
  'abstract: triad of purpose phrases'),
 (M4, r'Rather than using a shared predictor, these regional features diverge into isolated \textbf{Decoupled Heads}: the \textbf{FC Head} computes hyperspherical cosine categorical scores $p_i(c)$',
      r'The regional features then go to two separate \textbf{Decoupled Heads} instead of one shared predictor: the \textbf{FC Head} computes cosine class scores $p_i(c)$',
  'Sec. 4.2: inflated wording'),
 (M4, r'paired with cosine hyperspherical normalization and metric triplet learning', r'paired with cosine normalization and metric triplet learning',
  'Sec. 4.2: inflated wording'),
 (M4, r'This split is intended to provide orthogonal gradient propagation and sharp categorical boundaries.',
      r'The split is intended to keep the classification and regression gradients apart and to sharpen the boundaries between classes.',
  'Sec. 4.2: jargon closer'),
 (M4, r'Figure~\ref{fig:triplet_space} illustrates the geometric feature space reorganization induced by metric learning. In panel~(a) (\textbf{Before Triplet Loss}), regional proposal embeddings reside in an unconstrained Euclidean space where the anchor token ($a$) exhibits ambiguous distances to the positive token ($p$) and negative token ($n$), violating margin boundaries ($D_{an} \le D_{ap} + m$). The \textbf{Semi-Hard Triplet Loss} operates directly upon normalized feature embeddings with an enforced angular margin $m = 0.3$. In panel~(b) (\textbf{After Triplet Loss}), optimization pulls $p$ into a compact intra-class cluster with $a$ while repelling $n$ strictly outside the hyperspherical decision boundary, guaranteeing $D_{an} > D_{ap} + m$.',
      r'Figure~\ref{fig:triplet_space} shows how metric learning reorganizes the feature space. In panel~(a) (\textbf{Before Triplet Loss}), the proposal embeddings lie in an unconstrained Euclidean space, and the anchor ($a$) is not clearly closer to the positive ($p$) than to the negative ($n$), so the margin is violated ($D_{an} \le D_{ap} + m$). The \textbf{Semi-Hard Triplet Loss} acts on the normalized embeddings with an angular margin $m = 0.3$. In panel~(b) (\textbf{After Triplet Loss}), training pulls $p$ into a compact cluster with $a$ and pushes $n$ outside the margin, so that $D_{an} > D_{ap} + m$.',
  'Sec. 4.6: inflated wording, "guaranteeing"'),
 (M4, r'Mined semi-hard negatives provide moderate, non-vanishing gradient magnitudes that actively accelerate cluster separation without triggering gradient instability or representation collapse throughout Stage~2 adaptation.',
      r'Semi-hard negatives give moderate gradients that do not vanish, which speeds up cluster separation without making training unstable or collapsing the representation during Stage~2 adaptation.',
  'Sec. 4.6: stacked jargon'),
 (M4, r'Setting the hint distillation scaling parameter to $\lambda_d = 10.0$ provides sufficiently strong intermediate feature anchoring across FPN pyramid levels to prevent representational drift on base categories, while the metric loss coefficient $\lambda_t = 0.5$ enforces sharp angular clustering without destabilizing the linear classification weights.',
      r'With $\lambda_d = 10.0$, the hint loss anchors the intermediate features at every FPN level strongly enough to prevent drift on the base categories, and with $\lambda_t = 0.5$ the metric loss clusters the embeddings by angle without destabilizing the linear classification weights.',
  'Sec. 4.7: inflated wording'),
]


def apply(base):
    for f, old, new, why in E:
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        assert s.count(old) == 1, (f, why, s.count(old))
        open(p, 'wb').write(s.replace(old, new).encode('utf-8'))


if __name__ == '__main__':
    apply(M)
    print('%d edits applied' % len(E))
