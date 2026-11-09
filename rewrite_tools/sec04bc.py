"""Sub-passes 4b + 4c: Sections 4.4-4.10 prose. Triplet sentences copied verbatim via grab()."""
import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]
    i = s.index(start)
    j = s.index(end, i) + len(end)
    return s[i:j]


# ---------- verbatim (OT1 triplet; frozen) ----------
V92 = grab(92, 'Substantial performance gains from synthesis', 'metric separation.')
V114 = grab(114, 'These regional representations diverge', 'output class probabilities $p_i(c)$.')
V122 = grab(122, 'From $\\mathbf{v}_i$, the vector is', 'between visually similar categories.')
V165 = grab(165, 'Gradients originating from the cosine classification loss', 'without entering the convolutional regression layers.')
V202 = grab(202, 'Extreme R-CNN addresses this norm disparity', 'Figure~\\ref{fig:triplet_space}.')
V242 = grab(242, 'During few-shot adaptation, the detector is supervised', 'resulting in clipped defect boxes.')
V251 = grab(251, 'Simultaneously, \\textbf{Hint Distillation}', 'penalizes metric margin violations.')
V8_todo = None

NEW = {
68: ('In standard few-shot object detection benchmarks',
     r'On few-shot benchmarks, detectors often overfit to background context, because novel categories appear in only a few training scenes. On a bottling line, the corresponding risk is that the detector associates defect classes with particular conveyor belt segments, guide rails, or lighting reflections rather than with the defect geometry, and then degrades when illumination or conveyor position changes. Extreme R-CNN counters this with instance-level sample synthesis (Fig.~\ref{fig:sample_synthesis}), which is intended to make detection less dependent on context.'),
86: ('Figure~\\ref{fig:sample_synthesis} delineates',
     r'The synthesis procedure in Fig.~\ref{fig:sample_synthesis} has six steps. Each annotated defect $(b_i, c_i)$ in a \textbf{1. Support Sample} is cut out with a tight rectangular crop (\textbf{2. Instance Crop}). To discourage the network from memorizing fixed color distributions and sensor noise, the crop receives random \textbf{3. Photometric Perturbations}: channel permutation ($p_{\mathrm{perm}} = 0.3$), uniform gain scaling $\alpha_c \sim \mathcal{U}(0.8, 1.2)$, Gaussian noise $\sigma \sim \mathcal{U}(0.0, 0.06)$, and salt-and-pepper noise $\beta \sim \mathcal{U}(0.0, 0.02)$, which give the \textbf{4. Transformed Crop}. \textbf{5. Spatial Placement} then starts from an all-zero canvas $\widetilde{X} = \mathbf{0} \in \mathbb{R}^{H \times W \times 3}$ and places the transformed crops by rejection sampling so that they do not overlap:'),
90: ('If placement constraints cannot be satisfied',
     r'A crop that cannot be placed within 30 attempts is discarded. The resulting multi-instance composite (\textbf{6. Synthesized}) is injected into the training stream with probability $p_{\mathrm{syn}} = 0.5$.'),
92: ('Synthesizing defect instances against',
     r'A zero-padded canvas has no contextual cues, so the RPN and RoI heads can only use the morphology and texture of the defect itself, not landmarks such as conveyor edges or bottle guides. Alternating real line frames with synthesized canvases during Stage~2 is intended to regularize the student backbone against low-shot context overfitting. In the ablation (Section~\ref{sec:ablation_study}), synthesis alone lowers the defect false negative rate by 1.2 percentage points ($17.9\% \to 16.7\%$) but also lowers $n\mathrm{AP}_{50}$ from $84.2\%$ to $82.6\%$; a possible cause is the domain gap created by removing the surrounding container context on black canvases. ' + V92),
96: ('In two-stage object detection frameworks',
     r'In a two-stage detector, the detection \textit{head} is the predictor sub-network after RoI pooling that maps regional features to class probabilities and box coordinates. Standard Faster R-CNN uses one shared representation for both tasks, but \citet{qiao2021defrcn} and \citet{zhang2024extreme} showed that classification needs translation-invariant representations, whereas bounding-box regression needs translation-covariant ones. Sharing parameters between the two objectives can therefore cause feature interference under low-shot supervision, and Extreme R-CNN uses decoupled detection heads to reduce it (Fig.~\ref{fig:head_architecture}).'),
114: ('Figure~\\ref{fig:head_architecture} depicts',
     r'In Fig.~\ref{fig:head_architecture}, RoIAlign samples the FPN feature maps into a $256 \times 7 \times 7$ tensor (\textbf{RoI}) for each candidate proposal. ' + V114 + r' The regression pathway passes the same tensor through a four-layer convolutional block (\textbf{Conv-4}) and a linear projection (\textbf{Flatten \& Linear FC}) to a localization vector (\textbf{Reg Vector}), from which the \textbf{Bounding Box Regressor} outputs the coordinate offsets $b_i$.'),
117: ('The classification pathway maps',
     r'The classification pathway applies two fully connected layers with rectified linear units (ReLU):'),
122: ('producing a compact $1024$-dimensional',
     r'which gives a compact $1024$-dimensional embedding $\mathbf{v}_i$. ' + V122 + r' The same embedding also goes to the cosine linear classifier, which scores the $|\mathcal{C}| + 1 = 6$ classes (including background) with normalized weight vectors and inverse temperature scaling $s = 20.0$ to give the probabilities $p_i(c)$.'),
125: ('In contrast to the fully connected classification branch',
     r'The regression pathway instead keeps the spatial layout. It passes the $256 \times 7 \times 7$ RoI feature map through a four-layer convolutional sub-network adapted from the torchvision ResNet-50-FPN~v2 box head. Each convolutional block is:'),
129: ('with $256$ input and output channels',
     r'with $256$ input and output channels, $3 \times 3$ kernels, stride 1, and padding 1. Keeping spatial feature maps through the convolutions is intended to retain the edge and boundary information that box localization needs. After the four blocks, the tensor is flattened and projected by a linear layer with ReLU to a $1024$-dimensional regression representation $\mathbf{r}_i$, and a final fully connected layer outputs the parameterized coordinate offsets $b_i$.'),
132: ('The complete layer specifications',
     r'Table~\ref{tab:head_layer_config} lists the layers of both heads with their tensor dimensions and fine-tuning states.'),
162: ('As detailed in Table~\\ref{tab:head_layer_config}',
     r'Which parameters are trained depends on the stage (Table~\ref{tab:head_layer_config}). In Stage~1, both decoupled branches are optimized jointly on base classes. In Stage~2, the TFA baseline ($V0$) and the sample synthesis variant ($V1$) freeze the backbone, FPN, RPN, and the feature-extraction heads (\texttt{cls\_head} and \texttt{reg\_head}), and update only the final predictor layers (\texttt{cls\_score} and \texttt{bbox\_pred}), $30,744$ parameters in total. Extreme R-CNN ($V4$) and its unfrozen ablations ($V2, V3$) instead train both heads together with the FPN and the deeper backbone stages.'),
165: ('Gradient propagation through the decoupled heads',
     r'The two heads have separate backward paths. ' + V165 + r' Gradients from the Smooth $L_1$ bounding-box regression loss $\mathcal{L}_{\mathrm{box\_reg}}$ flow only through the Conv-4 regression head (\texttt{reg\_head}). The two streams meet at the RoIAlign pooling boundary, below which backpropagation updates the shared FPN feature maps and ResNet backbone at the fractional body learning rate ($\eta_{\mathrm{body}} = 0.1 \times \eta_{\mathrm{head}}$).'),
167: ('Conceptually, the foundational principle',
     r'The idea of decoupling classification and regression comes from the FSOD literature, in particular the gradient-decoupled architecture of \citet{qiao2021defrcn} and the metric-distillation framework of \citet{zhang2024extreme}. The specific combination used here, a TwoMLP classification head with cosine normalization alongside a pre-trained four-layer convolutional regression head with batch normalization and separate gradient paths, is our own implementation in PyTorch/torchvision for container inspection. A possible benefit of separating spatial from categorical gradient updates is less localization degradation than in unified-head baselines fine-tuned on scarce defect annotations; our ablation does not isolate this effect.'),
171: ('When adapting an object detector',
     r'Updating deep convolutional parameters on sparse support data risks catastrophic forgetting of previously learned base features. On a production line this matters: a detector that no longer recognizes intact caps, valid labels, or undamaged container bodies could divert compliant products from the conveyor. Extreme R-CNN addresses this with feature-level hint distillation~\citep{romero2015fitnets}, which anchors the intermediate representations of the student to a frozen teacher model (Fig.~\ref{fig:hint_distillation_flow}).'),
189: ('Figure~\\ref{fig:hint_distillation_flow} illustrates',
     r'In Fig.~\ref{fig:hint_distillation_flow}, each image passes through the frozen \textbf{Teacher Backbone} and the trainable \textbf{Student Backbone}, which give pyramid features $P_2^T$--$P_6^T$ and $P_2^S$--$P_6^S$. Corresponding levels are subtracted ($\ominus$) and penalized with the squared Frobenius norm (\textbf{Feature Loss}, $\|\cdot\|_F^2$). The binary \textbf{Base Gate} $\mathbf{1}_{\mathrm{base}}(X)$ then multiplies this term ($\otimes$), so the final \textbf{Hint Loss} applies only to training frames that contain base-class packaging instances.'),
191: ('Mathematically, the base-gated',
     r'Over a batch and the pyramid levels, the base-gated hint distillation loss is:'),
196: ('where $B$ denotes batch size',
     r'where $B$ is the batch size, $L=5$ is the number of active FPN levels ($P_2$ to $P_6$), and $C_l, H_l, W_l$ are the channel and spatial dimensions of level $l$. The indicator $\mathbf{1}_{\mathrm{base}}(X_b) \in \{0, 1\}$ equals 1 if image $X_b$ contains at least one ground-truth annotation from $\mathcal{C}_{\mathrm{base}}$, and 0 otherwise.'),
198: ('Gating distillation strictly to base-class samples',
     r'The gate is meant to keep the student plastic. If hint distillation also covered frames with novel defects, the frozen teacher, which has never seen these defects, would penalize the student for learning defect-specific representations. Restricting distillation to base-class instances is intended to anchor base representations while leaving the gradients from novel defects unconstrained; our ablation does not test the gate on its own. The weight $\lambda_d = 10.0$ balances intermediate feature preservation against the detection objectives.'),
202: ('In addition to intermediate feature stabilization',
     r'Few-shot classification also suffers from class imbalance at the decision boundary. Base categories have hundreds of training examples and novel categories only $K=10$ support instances, so the weights of a standard linear classifier can develop larger $\ell_2$-norms for base classes than for novel ones. At inference, such a norm gap biases dot-product classifiers toward base classes and can cause missed novel defects. ' + V202),
223: ('To eliminate magnitude bias',
     r'To remove this magnitude bias, the cosine linear classifier projects both the proposal embeddings $\mathbf{v}_i$ and the class weight vectors $\mathbf{w}_c$ onto the unit hypersphere:'),
228: ('where $\\cos(\\mathbf{u}, \\mathbf{w})',
     r'where $\cos(\mathbf{u}, \mathbf{w}) = \frac{\mathbf{u}^\top \mathbf{w}}{\|\mathbf{u}\|_2 \|\mathbf{w}\|_2}$, and $s = 20.0$ is a fixed inverse temperature that sharpens the softmax over categories. The index $k \in \{0, 1, \dots, |\mathcal{C}|\}$ runs over $|\mathcal{C}|+1$ categories: index $0$ is background and indices $1 \le k \le |\mathcal{C}|$ are the foreground packaging and defect categories ($|\mathcal{C}| = |\mathcal{C}_{\mathrm{base}}| + |\mathcal{C}_{\mathrm{novel}}| = 5$). Because both feature vectors and weight vectors are normalized, the classification decision depends only on angular alignment, not on the magnitudes that weights accumulate across training epochs.'),
242: ('During few-shot adaptation, the detector is supervised',
     V242 + r' Fig.~\ref{fig:loss_flow} shows how the loss terms are combined and how their gradients flow.'),
251: ('Figure~\\ref{fig:loss_flow} illustrates',
     r'In Fig.~\ref{fig:loss_flow}, four detection sub-losses (proposal classification $\mathcal{L}_{\mathrm{rpn\_cls}}$, proposal regression $\mathcal{L}_{\mathrm{rpn\_reg}}$, cosine classification $\mathcal{L}_{\mathrm{cos\_cls}}$, and bounding-box regression $\mathcal{L}_{\mathrm{box\_reg}}$) form the standard detection loss $\mathcal{L}_{\mathrm{FasterRCNN}}$. ' + V251 + r' All terms are summed at $\sum \mathcal{L}_{\mathrm{total}}$, and backpropagation from there uses different learning rates for different modules.'),
253: ('Formally, the total adaptation objective',
     r'The total adaptation objective is:'),
260: ('To ensure stable convergence',
     r'We use different learning rates for different sub-modules, with the aim of stable convergence under this multi-task objective. The decoupled classification and regression heads use the primary rate $\eta_{\mathrm{head}} = 0.001$ so that they can adapt quickly to the defect classes. The student backbone and FPN use a fractional rate $\eta_{\mathrm{body}} = 0.0001$ ($0.1\times$), which allows only gentle refinement of the convolutional features. The teacher receives no gradient updates ($0\times$) and stays fixed as the representational anchor throughout adaptation.'),
264: ('The global execution timeline',
     r'Training has two sequential phases, base pre-training and few-shot adaptation. Separating them is intended to keep the data-rich base components and the data-sparse novel defects from interfering during optimization: common packaging features are learned first, before the detector sees rare anomalies. Fig.~\ref{fig:training_schedule} shows which components are frozen or trained in each phase.'),
273: ('Figure~\\ref{fig:training_schedule} delineates',
     r'In \textbf{Stage~1: Base Pre-Training} (Fig.~\ref{fig:training_schedule}), the backbone (ResNet-50) and RoI heads are trained (\tikzFlame[0.08]) on the base corpus $\mathcal{D}_{\mathrm{base}}$ (681 images), giving the frozen teacher $\theta_{\mathrm{base}}$ (\tikzSnowflake[0.08]). After head surgery extends the predictor to $|\mathcal{C}|+1 = 6$ classes, \textbf{Stage~2: Few-Shot Adaptation} adapts the model on the balanced $K=10$ support set. The teacher stays frozen (\tikzSnowflake[0.08]), the student updates at a fractional learning rate ($0.1\times$), and the decoupled heads train at the full rate ($1.0\times$), with the hint loss ($\lambda_d = 10.0$) as regularizer, to give the final adapted detector.'),
275: ('The algorithmic execution',
     r'Algorithm~\ref{alg:extreme_rcnn} gives the full adaptation procedure.'),
311: ('As formalized in Algorithm~\\ref{alg:extreme_rcnn}',
     r'During few-shot adaptation, Algorithm~\ref{alg:extreme_rcnn} evaluates both novel-category $n\mathrm{AP}_{50}$ and base-category $b\mathrm{AP}_{50}$ every 5 epochs. Early stopping with a patience of 6 validation checks halts Stage~2 fine-tuning when validation novel AP stops improving, to avoid late-stage memorization of the sparse support instances. Checkpoints are logged based on the harmonic mean of base retention and novel detection accuracy.'),
315: ('Translating the trained few-shot object detector',
     r'Moving the detector from an offline PyTorch environment to an inline inspection station means coupling it to reject actuation. At a conveyor speed of $v = 1.5\,\mathrm{m/s}$ (600~bottles per minute, BPM; $100\,\mathrm{ms}$ per-bottle cycle window), inference must fit within that window (measured p95 of $52.4\,\mathrm{ms}$; Table~\ref{tab:speed_benchmark}), and pneumatic rejection must be synchronized so that defective containers are removed without disrupting throughput or blocking the line. Fig.~\ref{fig:pipeline_overview} shows the full lifecycle, from base pre-training to the proposed inline deployment.'),
324: ('Figure~\\ref{fig:pipeline_overview} delineates',
     r'Panel~(a) of Fig.~\ref{fig:pipeline_overview} covers base pre-training and qualification. \textbf{Phase~0} takes the base corpus (681 frames, $|\mathcal{C}_{\mathrm{base}}| = 3$) with novel defect annotations removed. \textbf{Phase~1} trains the ResNet-50-FPN~v2 architecture for 20 epochs to obtain the frozen \textbf{Teacher $\theta_{\mathrm{base}}$} ($b\mathrm{AP}_{50} = 97.1\%$). \textbf{Phase~2} evaluates the TFA baseline on $K=10$ support instances, and the \textbf{Decision Gate} checks whether the defect false negative rate satisfies $\mathrm{FNR}_{\mathrm{defects}} \le 10\%$. The baseline misses $17.9\%$ of defects, so the process continues to panel~(b). There, \textbf{Phase~3} pools balanced $K=10$ support shots across three seeds ($50$ instances), \textbf{Phase~4} runs the full Extreme R-CNN adaptation ($\lambda_d = 10.0$, $\lambda_t = 0.5$, $p_{\mathrm{syn}} = 0.5$), and \textbf{Phase~5} calibrates the operating confidence threshold ($\gamma_{\mathrm{conf}}^* = 0.60$). \textbf{Phase~6} is the proposed conveyor deployment with multi-frame 2-of-3 consensus and pneumatic ejection, which has not yet been validated on a line. The final \textbf{Production Audit} box reports 21.4~FPS throughput and $\mathrm{FNR}_{\mathrm{defects}} = 7.1\%$ from our offline measurements.'),
326: ('The multi-frame consensus mechanism deployed in Phase~6',
     r'The multi-frame consensus proposed for Phase~6 is intended to reduce spurious optical false alarms, for example from airborne dust, container condensation, or specular conveyor reflections. Three consecutive frames are captured per bottle as it passes through the line-scan inspection tunnel, and pneumatic rejection triggers only when at least two frames show the anomaly. Single-frame inference meets the line cycle time at 21.4~FPS ($46.8\,\mathrm{ms} < 100\,\mathrm{ms}$), but running multi-frame consensus at 600~BPM requires hardware pipelining across multiple GPUs or TensorRT acceleration to target an operational false alarm rate below $0.5\%$ (Section~\ref{sec:deployment_considerations}).'),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
