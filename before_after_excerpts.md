# Before/after excerpts

LaTeX source as it appears in the original (`manuscript/sections/`, `main_ijprai.tex`) and in the working copy (`manuscript/sections_rewritten/`, `main_ijprai_rewritten.tex`).
Sentences that describe the triplet loss are frozen (author decision OT1), so they appear unchanged in both versions.

## Abstract

**Before**

> Automated high-speed container packaging lines require continuous visual inspection to intercept structural deformation and closure defects under scarce sample availability. In this work, we present an empirical adaptation and deployment analysis of Extreme R-CNN for few-shot container inspection on conveyor lines. Built upon a Two-Stage Fine-Tuning Approach (TFA) with a ResNet-50 Feature Pyramid Network backbone, the framework incorporates instance-level sample synthesis to promote translation invariance, masked feature hint distillation to prevent base-representation drift, and decoupled detection heads with cosine triplet metric learning to resolve visually confusable defect boundaries. Evaluated on an industrial bottling dataset of 716 images across five component and defect categories at ten support shots per class across three randomized seeds, Extreme R-CNN attains a novel mean Average Precision ($n\mathrm{AP}_{50}$) of $92.4\% \pm 2.4\%$ and an average defect false negative rate of $7.1\% \pm 3.6\%$, while preserving base packaging accuracy at $97.1\% \pm 1.5\%$. However, zero-padded canvas synthesis induces a context domain gap that degrades micro-scale closure precision in isolation, and executing multi-frame consensus voting at line speeds requires hardware pipelining beyond sequential single-GPU throughput.
>

**After**

> Automated high-speed container packaging lines need continuous visual inspection to catch structural deformation and closure defects, but annotated defect samples are scarce. We adapt Extreme R-CNN to few-shot container inspection on conveyor lines and analyze its deployment. Built upon a Two-Stage Fine-Tuning Approach (TFA) with a ResNet-50 Feature Pyramid Network backbone, the framework incorporates instance-level sample synthesis to promote translation invariance, masked feature hint distillation to prevent base-representation drift, and decoupled detection heads with cosine triplet metric learning to resolve visually confusable defect boundaries. On an industrial bottling dataset of 716 images in five component and defect categories, with ten support shots per class and three randomized seeds, Extreme R-CNN reaches a novel mean Average Precision ($n\mathrm{AP}_{50}$) of $92.4\% \pm 2.4\%$ and an average defect false negative rate of $7.1\% \pm 3.6\%$, while keeping base packaging accuracy at $97.1\% \pm 1.5\%$. Two limitations remain: zero-padded canvas synthesis creates a context domain gap that lowers small-closure precision when used alone, and multi-frame consensus voting at line speed would need hardware pipelining beyond sequential single-GPU throughput.
>

## Introduction, first paragraph

**Before**

> High-throughput industrial bottling facilities operate under unforgiving operational constraints, routinely processing between 30,000 and 60,000 containers per hour along automated conveyor systems~\citep{zhou2019bottle}. Within these environments, quality assurance is paramount: structural container integrity and packaging closure compliance must be verified continuously in real time. Defective containers---bottles missing their closure caps (\textit{no-cap}) or exhibiting severe structural compression (\textit{crumbled})---introduce severe liabilities. An unsealed container leads to liquid spillage, contamination, and potential pneumatic jamming of downstream machinery. Structurally crushed containers compromise pallet stability during warehousing and transit, risking load collapse~\citep{czimmermann2020visual}. Modern inspection systems therefore demand near-zero defect escape rates while preserving low false alarm rates on pristine containers.
>

**After**

> High-throughput bottling lines process between 30,000 and 60,000 containers per hour on automated conveyors~\citep{zhou2019bottle}, so container integrity and closure compliance have to be checked continuously and in real time. This paper deals with two defects: bottles missing their cap (\textit{no-cap}) and bottles with severe structural compression (\textit{crumbled}). An unsealed container can spill and contaminate product, and may jam downstream pneumatic machinery. Crushed containers weaken pallet stability during warehousing and transit, with a risk of load collapse~\citep{czimmermann2020visual}. Inspection systems therefore need very low defect escape rates while keeping false alarms on defect-free containers low.
>

## Results, overall comparison (Section 7.1)

**Before**

> Inspection of Table~\ref{tab:main_comparison} reveals that the proposed Extreme R-CNN adaptation consistently outperforms the evaluated comparative architectures. Extreme R-CNN achieves the highest novel category mean Average Precision ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$) and total mean Average Precision ($\mathrm{mAP}_{50} = 95.1\% \pm 1.5\%$), substantially outperforming standard Faster R-CNN with linear fine-tuning ($67.2\% \pm 1.9\%$), the frozen TFA cosine head baseline ($84.2\% \pm 2.1\%$), episodic Meta R-CNN ($79.4\% \pm 2.5\%$), and the single-stage YOLO models ($74.8\%$--$77.2\%$).
>
> Critically, from an industrial manufacturing perspective, Extreme R-CNN achieves lower defect-escape rates, establishing the lowest defect-level False Negative Rate ($\mathrm{FNR}_{\mathrm{defects}} = 7.1\% \pm 3.6\%$). On Seed 0, the model reaches a $3.6\%$ escape rate, missing only a single challenging defect out of 28 test instances. In comparison, the single-stage YOLO baselines exhibit defect escape rates between $14.3\%$ and $17.9\%$, while the TFA cosine baseline incurs an escape rate of $17.9\% \pm 0.0\%$. Notably, the zero standard deviation for TFA FNR is an arithmetic consequence of discrete test targets: across all three seeds, TFA consistently missed exactly 5 out of the 28 test defect instances (Seed 0: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed 1: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed 2: 3 \textit{no-cap}, 2 \textit{crumbled}), yielding identical $5/28 = 17.86\%$ defect escapes despite differing continuous AP metrics. Single-stage anchor-dense architectures lack the decoupled RoI metric embedding mechanisms required to resolve subtle transparent closure anomalies, leading to severe proposal suppression under limited exemplar supervision.
>

**After**

> Among the few-shot and limited-data methods in Table~\ref{tab:main_comparison}, Extreme R-CNN has the highest novel mean Average Precision ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$) and total mean Average Precision ($\mathrm{mAP}_{50} = 95.1\% \pm 1.5\%$). The corresponding $n\mathrm{AP}_{50}$ values are $67.2\% \pm 1.9\%$ for Faster R-CNN with linear fine-tuning, $84.2\% \pm 2.1\%$ for the frozen TFA cosine-head baseline, $79.4\% \pm 2.5\%$ for episodic Meta R-CNN, and $74.8\%$--$77.2\%$ for the single-stage YOLO models. The full-data upper bound remains higher on both metrics.
>
> From a manufacturing perspective, Extreme R-CNN also has the lowest $\mathrm{FNR}_{\mathrm{defects}}$ of these methods ($7.1\% \pm 3.6\%$). On Seed~0 it reaches $3.6\%$, missing a single defect out of 28 test instances. The single-stage YOLO baselines miss between $14.3\%$ and $17.9\%$ of defects, and the TFA cosine baseline misses $17.9\% \pm 0.0\%$. The zero standard deviation for TFA follows from the discrete test targets: on every seed, TFA missed exactly 5 of the 28 test defect instances (Seed~0: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed~1: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed~2: 3 \textit{no-cap}, 2 \textit{crumbled}), giving identical $5/28 = 17.86\%$ escape rates despite different continuous AP values. A possible explanation for the YOLO results is that single-stage anchor-dense architectures lack the decoupled RoI embedding stage on which metric learning acts, which may suppress proposals for subtle transparent closure anomalies under limited exemplar supervision.
>

## Conclusion

**Before**

> This paper presented an empirical adaptation, benchmarking, and production analysis of Extreme R-CNN for few-shot container defect inspection on bottling lines. By augmenting TFA on ResNet-50-FPN~v2 with sample synthesis, masked hint distillation, and Siamese cosine triplet learning, the architecture resolves rare packaging anomaly detection without costly retraining or compromising base verification.
>
> Evaluated on an industrial dataset across five categories, Extreme R-CNN delivers leading defect-escape prevention and localization precision, establishing an average defect-level False Negative Rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0). On novel defects, the architecture achieves a novel $\mathrm{mAP}_{50}$ of $92.4\% \pm 2.4\%$ and structural buckle localization of $93.4\% \pm 1.8\%$, substantially outperforming single-stage YOLO baselines ($74.8\%$--$77.2\%$), episodic Meta R-CNN ($79.4\%$), and standard Faster R-CNN with linear fine-tuning ($67.2\%$). Crucially, masked hint distillation prevents catastrophic forgetting, preserving $97.1\% \pm 1.5\%$ base component $b\mathrm{AP}_{50}$, although discrete not-crumbled instance recall remains lower ($44.4\%$ on Seed~0) due to conservative defect-catching thresholds.
>
> Ablations confirmed that while Siamese metric learning enhances class separation, zero-padded synthesis on closures introduces subtle domain gaps that slightly reduce novel AP in isolation ($V0$: $84.2\%$ to $V1$: $82.6\%$), though the full pipeline ($V4$) overcomes this through distillation and triplet regularization. With an average GPU latency of $46.8\,\mathrm{ms}$, Extreme R-CNN satisfies the $100\,\mathrm{ms}$ budget of 600~BPM bottling lines for single-frame inference. The proposed multi-frame consensus logic and pneumatic fail-safe actuation outline an actionable blueprint for deploying adaptive few-shot vision across modern manufacturing packaging lines, pending empirical field validation.
>

**After**

> We adapted Extreme R-CNN to few-shot container defect inspection on bottling lines and evaluated it against transfer-learning, meta-learning, and YOLO baselines. By augmenting TFA on ResNet-50-FPN~v2 with sample synthesis, masked hint distillation, and Siamese cosine triplet learning, the architecture resolves rare packaging anomaly detection without costly retraining or compromising base verification.
>
> On an industrial dataset with five categories, Extreme R-CNN reached an average defect-level false negative rate ($\mathrm{FNR}_{\mathrm{defects}}$) of $7.1\% \pm 3.6\%$ ($3.6\%$ on Seed~0), a novel $n\mathrm{AP}_{50}$ of $92.4\% \pm 2.4\%$, and $93.4\% \pm 1.8\%$ AP on structural buckles. The baselines reached $74.8\%$--$77.2\%$ (single-stage YOLO), $79.4\%$ (episodic Meta R-CNN), and $67.2\%$ (Faster R-CNN with linear fine-tuning). Base-component $b\mathrm{AP}_{50}$ stayed at $97.1\% \pm 1.5\%$, but discrete \textit{not-crumbled} instance recall was only $44.4\%$ on Seed~0 at the selected operating threshold.
>
> Ablations confirmed that while Siamese metric learning enhances class separation, zero-padded synthesis on closures introduces subtle domain gaps that slightly reduce novel AP in isolation ($V0$: $84.2\%$ to $V1$: $82.6\%$), though the full pipeline ($V4$) overcomes this through distillation and triplet regularization. With a mean GPU latency of $46.8\,\mathrm{ms}$, Extreme R-CNN meets the $100\,\mathrm{ms}$ budget of a 600~BPM bottling line for single-frame inference. The multi-frame consensus logic and pneumatic fail-safe actuation are design proposals that still need field validation. The deployment design, the image-level false alarm rate, and the baselines on the external datasets were not evaluated in this study; testing them, and evaluating Extreme R-CNN at other shot counts, are the next steps.
>
