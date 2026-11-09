import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\09_error_analysis_discussion.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


V71 = grab(71, 'Without synthesis and metric separation', 'confident proposals on 14 of 15 instances.')
V94 = grab(94, 'Extreme R-CNN attains $100\\%$ classification accuracy', 'misassigned to base packaging categories.')

NEW = {
6: ('To uncover structural failure mechanisms',
    r'To study failure modes and confusion between categories, we examine confusion matrices on the held-out test split (25 images, 92 ground-truth instances). An explicit $\mathrm{MISSED}$ column counts objects with no proposal above the calibrated operating confidence threshold $\gamma_{\mathrm{conf}}$.'),
8: ('The granular confusion matrices',
    r'Table~\ref{tab:confusion_matrices} compares the full-data upper bound, the TFA baseline, and Extreme R-CNN on Seed~0.'),
67: ('\\subsubsection{Defect Escape Prevention Versus False Rejections}',
     r'\subsubsection{Defect escapes versus false rejections}'),
68: ('The primary operational achievement',
     r'On Seed~0, Extreme R-CNN misses a single defect in the held-out test split: it localizes 14 of 15 \textit{no-cap} instances and all 13 \textit{crumbled} containers ($\mathrm{FNR}_{\mathrm{defects}} = 3.57\%$). The TFA baseline ($V0$, cosine head) misses 4 \textit{no-cap} closures and 1 \textit{crumbled} bottle ($\mathrm{FNR}_{\mathrm{defects}} = 17.86\%$). Table~\ref{tab:confusion_matrices} also shows the cost on defect-free containers: of the 18 \textit{not-crumbled} ground-truth instances, Extreme R-CNN correctly identifies only 8 ($44.4\%$ recall), misses 8, and misclassifies 2 as \textit{crumbled}. This over-rejection occurs at the operating threshold selected to maximize the macro $\mathrm{F}_1$-score on the validation split (Section~\ref{subsec:inference_tuning}); it retains defect coverage at the expense of diverting structurally sound containers for secondary manual audit. Whether this trade-off is acceptable depends on the relative costs of re-routing a good container and of releasing a defective one, which we did not measure. Note that $b\mathrm{AP}_{50} = 97.1\%$ measures bounding-box localization precision on base classes at IoU $\ge 0.50$, not a discrete instance recall rate.'),
70: ('\\subsubsection{Micro-Scale Closure Anchor Matching}',
     r'\subsubsection{Small-closure anchor matching}'),
71: ('The baseline TFA model misses 4 of 15',
     r'The TFA baseline misses 4 of 15 \textit{no-cap} instances. Missing closures have median dimensions of $117 \times 50$ pixels, and $22.8\%$ are under 32 pixels, which may make them hard for the baseline to propose. ' + V71),
94: ('Figure~\\ref{fig:confusion_plots} visualizes',
     r'Fig.~\ref{fig:confusion_plots} shows the normalized confusion matrices of Extreme R-CNN ($K=10$, Seed~0) and the fully supervised Faster R-CNN upper bound. ' + V94 + r' For defect-free container walls (\textit{not-crumbled}), predictions at the operating threshold disperse toward the background class ($44.4\%$ discrete instance recall, discussed above).'),
98: ('To evaluate localization precision',
     r'Fig.~\ref{fig:qualitative_shaded} shows pixel-level confusion maps for four representative test frames, selected with a fixed class-stratified sampling protocol ($\text{seed}=42$). Each panel labels all $640 \times 640 = 409{,}600$ pixels as true positive, true negative, false positive, or false negative (color coding in the caption), and the four counts sum to $\mathrm{TP} + \mathrm{TN} + \mathrm{FP} + \mathrm{FN} = 409{,}600$ in all sixteen panels.'),
107: ('Inspection of Figure~\\ref{fig:qualitative_shaded}',
      r'On the defect-free container (Row~1 of Fig.~\ref{fig:qualitative_shaded}), standard Faster R-CNN produces false positive regions ($\mathrm{FP} = 44{,}429\,\mathrm{pixels}$), hallucinating both missing closures and structural deformities. Extreme R-CNN produces a larger false positive area on this frame ($\mathrm{FP} = 74{,}131\,\mathrm{pixels}$), from a \textit{crumbled} prediction on the lower wall with confidence $0.57$, and $\mathrm{TN} = 123{,}429\,\mathrm{pixels}$. On the single structural collapse (Row~3), Faster R-CNN and Meta R-CNN leave large false negative areas ($\mathrm{FN} = 46{,}552$ and $46{,}910\,\mathrm{pixels}$, respectively) and do not register the collapsed wall, whereas Extreme R-CNN covers it ($\mathrm{TP} = 46{,}495\,\mathrm{pixels}$, $\mathrm{FN} = 1{,}877\,\mathrm{pixels}$).'),
109: ('The corresponding compound defect scenario',
      r'On the compound defect with simultaneous wall buckling and a missing closure (Row~4), Extreme R-CNN has no false negative pixels ($\mathrm{FN} = 0\,\mathrm{pixels}$, $\mathrm{TP} = 114{,}905\,\mathrm{pixels}$), whereas Meta R-CNN misses the label boundary completely ($\mathrm{FN} = 63{,}399\,\mathrm{pixels}$) and TFA produces duplicate, misaligned bounding boxes.'),
111: ('Figure~\\ref{fig:qualitative_overlay} presents',
      r'Fig.~\ref{fig:qualitative_overlay} overlays the predicted boxes and class-coded masks ($35\%$ alpha fill) on the same four frames, with confidence tags and dashed ground-truth outlines.'),
120: ('The overlay visualizations in Figure~\\ref{fig:qualitative_overlay}',
      r'Three differences are visible in Fig.~\ref{fig:qualitative_overlay}. On the missing closure (Row~2), Extreme R-CNN detects the unsealed neck finish with $0.82$ confidence, while Faster R-CNN and Meta R-CNN miss the thin threaded rim. On the structural buckles (Rows~3 and 4), the decoupled regression head gives tight rectangular boxes close to the ground-truth extents ($0.86$ and $0.92$ confidence). Base components (caps, labels, and upright container bodies) keep confidence scores $\ge 0.84$, which is consistent with hint distillation limiting feature drift during few-shot adaptation; four images cannot establish this on their own.'),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
