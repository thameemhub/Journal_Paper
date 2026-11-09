import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\08_ablation_study.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


V12 = grab(12, 'In this unfrozen baseline', 'under low-shot supervision.')
V14 = grab(14, 'Multi-scale FPN feature representations are regularized', '($\\lambda_t = 0$).')

NEW = {
6: ('To rigorously isolate',
    r'To estimate the contribution of each mechanism in Extreme R-CNN, we run a progressive ablation with five configurations, each at $K=10$ support instances per category and three independent support seeds ($\mathcal{S} \in \{0, 1, 2\}$).'),
8: ('The investigation begins with the foundational',
    r'The first configuration is the TFA baseline ($V0$). The ResNet-50-FPN backbone and RPN stay frozen after Stage~1 base pre-training, and adaptation fine-tunes only the final linear classification and regression layers on the $K=10$ support set with the cosine classifier ($s=20.0$), updating $30,744$ parameters.'),
10: ('Building upon the TFA baseline, the second configuration',
     r'The second configuration ($V1$) adds instance-level sample synthesis to measure its effect on its own. Photometric perturbations and zero-padded canvas pasting ($p_{\mathrm{syn}} = 0.5$) are applied during support fine-tuning, while the backbone and RPN stay frozen.'),
12: ('The third configuration establishes a crucial experimental control',
     r'The third configuration ($V2$) is a control that separates the effect of unfreezing network capacity from the effect of distillation. ' + V12),
14: ('The fourth configuration introduces feature-level hint distillation',
     r'The fourth configuration ($V3$) adds feature-level hint distillation to the unfrozen network. ' + V14),
20: ('The quantitative performance across all five',
     r'Table~\ref{tab:ablation_matrix} gives the results of the five configurations, and Fig.~\ref{fig:fnr_ablation} shows their defect escape rates.'),
49: ('Figure~\\ref{fig:fnr_ablation} compares',
     r'In Fig.~\ref{fig:fnr_ablation}, the TFA baseline has a defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $17.9\%$. Sample synthesis lowers it slightly to $16.7\%$, but unconstrained backbone unfreezing brings it back to $17.9\%$. Adding base-gated hint distillation lowers it to $14.3\%$, and the complete Extreme R-CNN reaches $7.1\% \pm 3.6\%$, with a minimum of $3.6\%$ on Seed~0.'),
51: ('Detailed analysis of Table~\\ref{tab:ablation_matrix}',
     r'We discuss each step of Table~\ref{tab:ablation_matrix} and Fig.~\ref{fig:fnr_ablation} below.'),
54: ('Adding instance-level sample synthesis to a frozen predictor',
     r'Adding sample synthesis to a frozen predictor lowers the defect escape rate from $17.9\%$ to $16.7\%$, but lowers $n\mathrm{AP}_{50}$ from $84.2\%$ to $82.6\%$. A possible explanation lies in the visual nature of the task. For large structural buckles (\textit{crumbled}), pasting transformed crops at arbitrary canvas positions forces the detector to learn rotation- and translation-invariant deformities. For small closures (\textit{no-cap}), however, an isolated neck crop pasted onto a black, zero-padded canvas loses the cylindrical body context below the neck, and the artificial rectangular black borders may create a domain gap between synthetic support images and natural conveyor test scenes.'),
57: ('Unfreezing 48.63 million backbone parameters',
     r'Unfreezing 48.63 million backbone parameters without distillation lowers performance: $n\mathrm{AP}_{50}$ drops by $4.2$ percentage points (from $82.6\%$ to $78.4\%$), and closure defect detection declines. With only 50 support bounding boxes, unconstrained backpropagation into deep convolutional layers may over-adapt the network; one possible mechanism is that low-level edge filters drift toward the background textures of the support set and degrade the general proposal mechanism. In our experiments, unfreezing capacity without regularization did not help in this few-shot setting.'),
60: ('Introducing masked feature hint distillation stabilizes',
     r'Adding base-gated hint distillation, which penalizes divergence of the multi-scale FPN features from the teacher, recovers part of the loss. $b\mathrm{AP}_{50}$ rises to $95.8\%$, $n\mathrm{AP}_{50}$ to $81.2\%$, and the defect false negative rate falls from $17.9\%$ to $14.3\%$.'),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
