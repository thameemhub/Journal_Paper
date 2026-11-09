import io
B = 'C:\\Journal_Paper\\manuscript\\sections_rewritten\\'


def apply(fn, NEW):
    p = B + fn
    L = io.open(p, encoding='utf-8', newline='').read().split('\n')
    for n, (start, new) in NEW.items():
        new = new(L) if callable(new) else new
        assert L[n - 1].startswith(start), (fn, n, L[n - 1][:70])
        L[n - 1] = new
    io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
    print('ok', fn, len(NEW))


def grab(L, n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


apply('10_deployment_considerations.tex', {
    6: ('Deploying detectors to automated bottling lines',
        r'Automated bottling lines impose strict operational constraints on a detector~\citep{zhou2019bottle}. Commercial conveyors move containers at $v \in [1.5, 2.5]\,\mathrm{m/s}$ (600--1,000~BPM); at the benchmark rate of 600~BPM, each container passes the optical inspection station within a $100\,\mathrm{ms}$ cycle window.'),
    8: ('Reliable inspection requires',
        r'Reliable inspection also needs (i)~\textbf{controlled illumination}, with pulsed light-emitting diode (LED) ring lights that suppress ambient light and freeze motion blur, and (ii)~\textbf{photoelectric triggering} with through-beam sensors and rotary encoders, so that each container appears in the central third of the frame, which is intended to maximize neck and cap resolution.'),
    12: ('To evaluate operational feasibility',
         r'We measured inference latency, throughput, and parameter count for all evaluated methods on an NVIDIA GPU workstation (Table~\ref{tab:speed_benchmark}).'),
    36: ('As documented in Table~\\ref{tab:speed_benchmark}',
         r'In Table~\ref{tab:speed_benchmark}, the YOLO detectors run at $14$--$23\,\mathrm{ms}$ latency ($44$--$70\,\mathrm{FPS}$). Extreme R-CNN has a mean latency of $46.8\,\mathrm{ms}$ ($21.4\,\mathrm{FPS}$) and a p95 tail latency of $52.4\,\mathrm{ms}$. Single-frame inspection therefore fits within the $100\,\mathrm{ms}$ cycle at 600~BPM, leaving a ${\sim}53.2\,\mathrm{ms}$ margin for programmable logic controller (PLC) routing and pneumatic actuation. Sequential 3-frame processing on a single GPU, however, would take $3 \times 46.8 = 140.4\,\mathrm{ms}$, more than the $100\,\mathrm{ms}$ budget, so multi-frame consensus requires either multi-GPU pipelining or TensorRT acceleration to meet real-time constraints (see Section~\ref{subsec:pneumatic_rejection}).'),
    40: ('Triggering rejection from an isolated frame',
         r'Triggering rejection from a single frame risks spurious diversions caused by transient vibration or dust. As a deployment design proposal that we have not yet validated experimentally, Extreme R-CNN could be combined with multi-frame temporal voting (Fig.~\ref{fig:rejection_pipeline}). Because three sequential inferences exceed the cycle budget (see above), practical deployment of this scheme would require multi-GPU pipelining, TensorRT optimization, or a reduced line speed.'),
    49: ('Figure~\\ref{fig:rejection_pipeline} delineates',
         r'The proposed architecture in Fig.~\ref{fig:rejection_pipeline} has three functional stations:'),
    51: ('    \\item \\textbf{Physical Sensing Station:}',
         r'    \item \textbf{Physical Sensing Station:} \textbf{Conveyor Kinematics} ($v = 1.5$--$2.5\,\mathrm{m/s}$, 600~BPM, $100\,\mathrm{ms}$ cycle). An \textbf{Optical Enclosure} with pulsed LED strobes freezes motion blur, and a \textbf{Hardware Trigger} (photoelectric sensors and rotary encoders) synchronizes multi-frame acquisition at $t_1, t_2, t_3$.'),
    52: ('    \\item \\textbf{Edge AI Inference \\& Consensus:}',
         r'    \item \textbf{Edge AI Inference \& Consensus:} \textbf{Extreme R-CNN Inference} runs at $896 \times 896$ resolution (mean $46.8\,\mathrm{ms}$, p95 $52.4\,\mathrm{ms} < 100\,\mathrm{ms}$), and \textbf{Operational Thresholding} ($\gamma_{\mathrm{conf}}^* = 0.60$) screens the predictions. A \textbf{Multi-Frame Consensus Filter} with 2-of-3 majority voting is proposed to reduce transient false alarms; its effect on the false alarm rate has not yet been measured.'),
    53: ('    \\item \\textbf{Actuation \\& Quality Assurance:}',
         r'    \item \textbf{Actuation \& Quality Assurance:} When a defect is confirmed, an \textbf{Industrial PLC Controller} computes the transit delay $t_{\mathrm{delay}} = d / v(t)$ from the continuous encoder velocity and triggers a \textbf{Pneumatic Reject Arm} at the arrival window. A \textbf{Fail-Safe Interlock} watchdog diverts containers if latency exceeds $80\,\mathrm{ms}$.'),
})

apply('11_limitations_future_work.tex', {
    4: ('While the adapted Extreme R-CNN establishes',
        r'Several limitations remain. First, small-closure detection is sensitive to support composition: \textit{no-cap} $\mathrm{AP}_{50}$ ranged from $94.6\%$ (Seed~0) to $88.4\%$ (Seed~1; Table~\ref{tab:per_seed_extreme}), possibly because of reflection artifacts in small 20--30 pixel crops; active support selection is one possible remedy. Second, zero-padded canvas synthesis ($\widetilde{X} = \mathbf{0}$) removes the background context around neck crops; context-aware blending could improve synthesis fidelity. Third, full frames are processed with single-stage RoIAlign; a two-stage cascade that first localizes the bottle and then inspects the 30-pixel neck region could reduce the scale disparity with 500-pixel bodies. Fourth, evaluations were restricted to $K=10$ across three seeds; future directions include $K \in \{1, 3, 5, 15, 30\}$, tuning the margin $m \in [0.1, 0.5]$ and the distillation weight $\lambda_d \in [1.0, 20.0]$, and DINOv2 backbones. Fifth, cross-dataset transfer was evaluated under few-shot target adaptation ($K=10$) for Extreme R-CNN only; evaluating the baselines on the external domains and extending to zero-shot ($K=0$) transfer remain future work. Sixth, multi-frame 2-of-3 consensus voting and the image-level false alarm rate ($\mathrm{FAR}_{\mathrm{img}}$) were proposed as deployment designs but have not been validated experimentally; measuring their effect on the production reject stream requires field trials. Seventh, the \textit{not-crumbled} class had low discrete instance recall ($44.4\%$ on Seed~0) at the operating threshold, which was selected to maximize macro $\mathrm{F}_1$ on the novel classes; the threshold needs calibration for production throughput of defect-free containers.'),
})


def concl4(L):
    v = grab(L, 4, 'By augmenting TFA on ResNet-50-FPN~v2', 'compromising base verification.')
    return r'We adapted Extreme R-CNN to few-shot container defect inspection on bottling lines and evaluated it against transfer-learning, meta-learning, and YOLO baselines. ' + v


def concl8(L):
    v = grab(L, 8, 'Ablations confirmed that while Siamese metric learning', 'distillation and triplet regularization.')
    return v + r' With a mean GPU latency of $46.8\,\mathrm{ms}$, Extreme R-CNN meets the $100\,\mathrm{ms}$ budget of a 600~BPM bottling line for single-frame inference. The multi-frame consensus logic and pneumatic fail-safe actuation are design proposals that still need field validation. The deployment design, the image-level false alarm rate, and the baselines on the external datasets were not evaluated in this study; testing them, and evaluating Extreme R-CNN at other shot counts, are the next steps.'


apply('12_conclusion.tex', {
    4: ('This paper presented an empirical adaptation', concl4),
    6: ('Evaluated on an industrial dataset across five categories',
        r'On an industrial dataset with five categories, Extreme R-CNN reached an average defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0), a novel $n\mathrm{AP}_{50}$ of $92.4\% \pm 2.4\%$, and $93.4\% \pm 1.8\%$ AP on structural buckles. The baselines reached $74.8\%$--$77.2\%$ (single-stage YOLO), $79.4\%$ (episodic Meta R-CNN), and $67.2\%$ (Faster R-CNN with linear fine-tuning). Base-component $b\mathrm{AP}_{50}$ stayed at $97.1\% \pm 1.5\%$, but discrete \textit{not-crumbled} instance recall was only $44.4\%$ on Seed~0 at the selected operating threshold.'),
    8: ('Ablations confirmed that while Siamese metric learning', concl8),
})
