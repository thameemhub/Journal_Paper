import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\07_results_comparative_analysis.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


V83 = grab(83, 'In contrast, Extreme R-CNN at $K=10$ attains', 'between novel plasticity and base retention.')
V115 = grab(115, 'The combination of instance synthesis and cosine triplet separation', 'subtle closure anomalies.')
V144 = grab(144, 'The tight standard deviation', 'on challenging exemplar samples.')

NEW = {
6: ('We benchmark Extreme R-CNN against',
    r'We compare Extreme R-CNN with representative methods from three paradigms: (i) two-stage transfer learning via TFA \citep{wang2020frustratingly}, (ii) episodic meta-learning via Meta R-CNN \citep{yan2019meta}, and (iii) single-stage YOLO detectors \citep{jocher2024yolo11}. A fully supervised Faster R-CNN trained on all 681 images with defect annotations is the reference upper bound.'),
8: ('The comprehensive comparative results',
    r'Table~\ref{tab:main_comparison} gives the results of all methods on the held-out test split at $K = 10$ support shots.'),
40: ('Inspection of Table~\\ref{tab:main_comparison} reveals',
     r'Among the few-shot and limited-data methods in Table~\ref{tab:main_comparison}, Extreme R-CNN has the highest novel mean Average Precision ($n\mathrm{AP}_{50} = 92.4\% \pm 2.4\%$) and total mean Average Precision ($\mathrm{mAP}_{50} = 95.1\% \pm 1.5\%$). The corresponding $n\mathrm{AP}_{50}$ values are $67.2\% \pm 1.9\%$ for Faster R-CNN with linear fine-tuning, $84.2\% \pm 2.1\%$ for the frozen TFA cosine-head baseline, $79.4\% \pm 2.5\%$ for episodic Meta R-CNN, and $74.8\%$--$77.2\%$ for the single-stage YOLO models. The full-data upper bound remains higher on both metrics.'),
42: ('Critically, from an industrial manufacturing perspective',
     r'For line screening, the defect-level false negative rate matters most. Extreme R-CNN has the lowest $\mathrm{FNR}_{\mathrm{defects}}$ of these methods ($7.1\% \pm 3.6\%$). On Seed~0 it reaches $3.6\%$, missing a single defect out of 28 test instances. The single-stage YOLO baselines miss between $14.3\%$ and $17.9\%$ of defects, and the TFA cosine baseline misses $17.9\% \pm 0.0\%$. The zero standard deviation for TFA follows from the discrete test targets: on every seed, TFA missed exactly 5 of the 28 test defect instances (Seed~0: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed~1: 4 \textit{no-cap}, 1 \textit{crumbled}; Seed~2: 3 \textit{no-cap}, 2 \textit{crumbled}), giving identical $5/28 = 17.86\%$ escape rates despite different continuous AP values. A possible explanation for the YOLO results is that single-stage anchor-dense architectures lack the decoupled RoI embedding stage on which metric learning acts, which may suppress proposals for subtle transparent closure anomalies under limited exemplar supervision.'),
46: ('To investigate how performance scales',
     r'Table~\ref{tab:kshot_progression} reports detection accuracy for support set sizes $K \in \{1, 5, 10, 15\}$.'),
74: ('The scaling behavior across varying support shots',
     r'Fig.~\ref{fig:kshot_progression} plots the same results.'),
83: ('Figure~\\ref{fig:kshot_progression} plots',
     r'Fig.~\ref{fig:kshot_progression} shows $n\mathrm{AP}_{50}$ as a function of $K$. At $K=1$, both Faster R-CNN ($39.7\%$) and Meta R-CNN ($45.4\%$) perform poorly and vary across seeds. From $K=1$ to 5, Meta R-CNN rises to $76.5\%$ and Faster R-CNN gains 25 percentage points. Beyond $K=5$, Faster R-CNN with a linear head plateaus, while its base-class accuracy falls from $78.5\%$ at $K=1$ to $58.6\%$ at $K=10$, possibly because the shared linear classifier is retrained on scarce novel exemplars without regularization. ' + V83),
87: ('To examine fine-grained localization precision',
     r'Table~\ref{tab:per_class_metrics} breaks down performance by category on the held-out test split at $K=10$.'),
113: ('The per-class breakdown reveals',
      r'Two observations follow from this breakdown:'),
115: ('    \\item \\textbf{Balanced Novel Defect Localization:}',
      r'    \item \textbf{Balanced Novel Defect Localization:} Among the few-shot and YOLO models, Extreme R-CNN performs best on both structural wall collapses ($\mathrm{AP}_{50} = 93.4\% \pm 1.8\%$) and missing closures ($\mathrm{AP}_{50} = 91.4\% \pm 3.1\%$). YOLO11s reaches $74.2\%$ on \textit{no-cap} and $78.0\%$ on \textit{crumbled}, and Meta R-CNN $76.2\%$ and $82.6\%$. ' + V115),
116: ('    \\item \\textbf{High Base Category Protection:}',
      r'    \item \textbf{High Base Category Protection:} Base components keep high AP in Extreme R-CNN ($97.8\%$ for \textit{cap}, $96.5\%$ for \textit{label}, and $97.0\%$ for \textit{not-crumbled}), which is consistent with hint distillation preserving the packaging components.'),
121: ('Because low-shot regimes are susceptible',
      r'Because low-shot results depend on which support examples are sampled, Table~\ref{tab:per_seed_extreme} lists the performance of Extreme R-CNN for each of the three seeds.'),
141: ('\\tablenote{Per-seed performance of Extreme R-CNN',
      r'\tablenote{Per-seed performance of Extreme R-CNN on the primary dataset ($K{=}10$). Bold marks the best-performing seed. The standard deviation of $n\mathrm{AP}_{50}$ across seeds is $\sigma = 2.4\%$.}'),
144: ('Table~\\ref{tab:per_seed_extreme} demonstrates',
      r'Results are similar across the three random support draws (Table~\ref{tab:per_seed_extreme}). On Seed~0, the model reaches $94.6\%$ $\mathrm{AP}_{50}$ on \textit{no-cap} and $95.4\%$ on \textit{crumbled}, with a $3.57\%$ (1/28 missed) defect escape rate. On Seed~1 and Seed~2, \textit{no-cap} AP is $88.4\%$ and $91.3\%$, and $n\mathrm{AP}_{50}$ stays above $90\%$ on all seeds. ' + V144),
146: ('Across the three randomized support seeds',
      r'Across the three support seeds ($N=3$), the standard error of the mean ($\mathrm{SEM} = \sigma/\sqrt{N}$) is $0.014$ for $n\mathrm{AP}_{50}$, $0.009$ for $\mathrm{mAP}_{50}$, and $0.021$ for $\mathrm{FNR}_{\mathrm{defects}}$; the $95\%$ confidence interval for $n\mathrm{AP}_{50}$ is $[0.864, 0.984]$ (Student''s $t$ with 2 degrees of freedom). Three draws give an empirical view of sampling variance, but formal hypothesis tests (such as paired $t$-tests or Wilcoxon signed-rank tests) have little power at this sample size, so we report per-seed outcomes rather than claiming statistical significance.'),
150: ('To evaluate domain generalizability',
      r'To assess generalization beyond the primary bottling line, we evaluate Extreme R-CNN on four external container defect benchmarks, External Datasets A, B, C, and D (Table~\ref{tab:cross_dataset_specs} and the Data Availability statement). On the primary dataset, Extreme R-CNN uses two-stage few-shot adaptation ($K=10$, three randomized seeds $\mathcal{S}\in\{0,1,2\}$, mean $\pm$ standard deviation). On the external benchmarks, it is evaluated under few-shot target adaptation ($K=10$, 3 seeds) on held-out test splits. The baselines (Faster R-CNN TFA, Meta R-CNN, and YOLO11s) were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), so we make no cross-dataset comparison with them. All evaluations use the standard MS~COCO definitions at IoU threshold $0.50$ ($n\mathrm{AP}_{50}$, $b\mathrm{AP}_{50}$) and averaged over IoU thresholds $[0.50:0.05:0.95]$ ($n\mathrm{AP}$).'),
152: ('The cross-dataset performance breakdown',
      r'Table~\ref{tab:cross_dataset_transfer} gives the results.'),
176: ('As reported in Table~\\ref{tab:cross_dataset_transfer}',
      r'With target-domain few-shot adaptation ($K=10$), Extreme R-CNN reaches $n\mathrm{AP}_{50}$ above $0.82$ on all four external benchmarks (Table~\ref{tab:cross_dataset_transfer}). The highest values are on External Dataset C ($n\mathrm{AP}_{50} = 0.910$, $n\mathrm{AP} = 0.898$; an exploratory $N=4$ test split) and External Dataset A ($n\mathrm{AP}_{50} = 0.905$, $n\mathrm{AP} = 0.857$), followed by External Dataset B ($n\mathrm{AP}_{50} = 0.838$, $n\mathrm{AP} = 0.802$) and External Dataset D ($n\mathrm{AP}_{50} = 0.826$, $n\mathrm{AP} = 0.818$). Base-component $b\mathrm{AP}_{50}$ is $0.942$ on External Dataset A, $0.933$ on External Dataset C, $0.923$ on External Dataset D, and $0.881$ on External Dataset B. The means over the four external benchmarks are $0.870$ $n\mathrm{AP}_{50}$, $0.844$ $n\mathrm{AP}$, and $0.920$ $b\mathrm{AP}_{50}$.'),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
