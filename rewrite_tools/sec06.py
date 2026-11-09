import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\06_implementation_details.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


V8 = grab(8, r'An ImageNet-only initialized adaptation benchmark', r'pre-training\}}).')  # contains protected \texttt
NEW = {
6: ('The visual feature extractor',
    r'The feature extractor is the PyTorch/torchvision Faster R-CNN with a ResNet-50-FPN~v2 backbone. The FPN produces multi-scale feature maps at strides of $4, 8, 16, 32$, and $64$ pixels, each with 256 feature channels.'),
8: ('\\noindent\\textbf{Potential Representation Leakage Disclosure:}',
    r'\noindent\textbf{Potential Representation Leakage Disclosure:} The backbone is initialized with torchvision''s default MS COCO pre-trained weights. MS COCO contains the \textit{bottle} category (class index 39/44), so the early convolutional filters already encode edge and shape features of container boundaries. Industrial conveyor line-scan images differ from COCO photographs in lighting, perspective, and resolution, but under formal few-shot benchmark protocols this initialization is a potential source of categorical representation leakage. ' + V8),
10: ('During Stage 1 base pre-training',
     r'Stage~1 trains only on the 681 base images, with all novel defect annotations removed. To counter class imbalance among base components, we apply Repeat Factor Sampling (RFS)~\citep{wang2020frustratingly} with repeat factor threshold $t = 0.5$, which oversamples images containing rarer components according to the repeat factors:'),
14: ('yielding empirical repeat multipliers',
     r'which here gives repeat multipliers of $1.00\times$ for \textit{label}, $1.00\times$ for \textit{cap}, and $1.00\times$ for \textit{not-crumbled}. Base training runs for 20 epochs with a mini-batch size of 4, an initial learning rate of $\eta_{\mathrm{base}} = 0.005$, and early stopping with a patience of 6 epochs on validation mAP. We optimize with AdamW (weight decay $10^{-4}$) and cosine learning-rate annealing. Multi-scale training resizes the shorter image side to a random value in $\{640, 704, 768, 832, 896\}$ pixels, with a maximum side of 1333 pixels. Automatic Mixed Precision (AMP) and a model Exponential Moving Average (EMA) with decay rate $\beta_{\mathrm{EMA}} = 0.999$ are used throughout base training.'),
18: ('During Stage 2 few-shot adaptation',
     r'Stage~2 starts from the converged Stage~1 base teacher weights. For Extreme R-CNN and its unfrozen ablations, the entire ResNet backbone (all 5 residual stages), the FPN lateral connections, the RPN heads, and the decoupled RoI heads (Section~\ref{subsec:head_architecture}) are trainable. To protect the pre-trained low-level edge filters from large gradient updates, the backbone uses a fractional learning rate multiplier:'),
22: ('while the decoupled RoI heads',
     r'while the decoupled RoI heads and projection layers (Section~\ref{subsec:head_architecture}) use the base rate $\eta_{\mathrm{head}} = 0.001$.'),
24: ('Few-shot fine-tuning runs for a maximum',
     r'Few-shot fine-tuning runs for at most 60 epochs with a mini-batch size of 4. The support set $\mathcal{D}_{\mathrm{support}}$ contains only 50 instances at $K=10$, so each epoch makes 2 passes over it ($\mathrm{repeat} = 2$), about 25 optimization steps. Validation runs every 5 epochs ($\mathrm{eval\_every} = 5$), and early stopping ends training if validation $\mathrm{mAP}_{50}$ does not improve for 6 consecutive evaluations (patience 6).'),
26: ('The loss balancing hyperparameters',
     r'The loss weights and margins are fixed across all runs:'),
30: ('The sample synthesis replacement probability',
     r'The sample synthesis replacement probability is $p_{\mathrm{syn}} = 0.5$. The photometric noise is bounded as follows: Gaussian noise standard deviation $\sigma \in [0.0, 0.06]$, salt-and-pepper noise fraction $\beta \in [0.0, 0.02]$, and per-channel gain $\alpha_c \in [0.8, 1.2]$.'),
34: ('In high-speed production environments',
     r'Post-processing thresholds affect operating efficiency on a production line, and a fixed, arbitrary confidence threshold can give a poor trade-off. We therefore calibrate inference on the validation split:'),
36: ('    \\item \\textbf{Resolution and TTA Calibration:}',
     r'    \item \textbf{Resolution and TTA Calibration:} For each converged checkpoint, we measure inference latency and validation $\mathrm{mAP}_{50}$ at short-side resolutions $\{896, 1024\}$ pixels, with and without horizontal-flip test-time augmentation (TTA; $\{\text{False}, \text{True}\}$). The configuration with the highest validation $\mathrm{mAP}_{50}$ is fixed for the final test evaluation.'),
37: ('    \\item \\textbf{Operational Confidence Selection:}',
     r'    \item \textbf{Operational Confidence Selection:} On the validation set, we evaluate precision-recall curves at candidate thresholds $\gamma_{\mathrm{conf}} \in [0.30, 0.90]$ in steps of $0.05$. The operating threshold $\gamma_{\mathrm{conf}}^*$ is the one that maximizes the macro $\mathrm{F}_1$-score across novel defect classes while constraining false alarms on base classes.'),
39: ('This calibrated configuration',
     r'The calibrated configuration is then applied once to the held-out test split, so the test set is not used for hyperparameter selection.'),
43: ('All experiments were implemented',
     r'All experiments were implemented in Python 3.10 with native PyTorch 2.12.0, Torchvision 0.17.0, and PyCOCOTools, and run on an NVIDIA Tesla T4 GPU with 16 GB VRAM and 2 dedicated CPU worker threads. Base pre-training took about 13.5 minutes (wall-clock) for 20 epochs. Each $K=10$ few-shot adaptation run took between 8.8 and 12.3 minutes, depending on the active ablation modules and when early stopping triggered. The full-data detector has 43.28 million parameters in total and the decoupled-head base model 57.16 million; unfrozen few-shot adaptation trains 48.63 million parameters, and the linear predictor-only baselines train 30,744.'),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
