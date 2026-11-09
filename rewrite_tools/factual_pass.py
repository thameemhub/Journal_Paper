"""Factual-corrections pass (items 4a-4d). Exact string replacements; each must match once."""
import io

BASE = r'C:\Journal_Paper\manuscript\sections_rewritten\\'
EDITS = [
    # 4d  latency requirement vs measured p95
    ('04_proposed_methodology.tex',
     r'requires deterministic sub-50~ms inference latency coupled with',
     r'requires inference latency within that window (measured p95 of $52.4\,\mathrm{ms}$; Table~\ref{tab:speed_benchmark}) coupled with'),
    # 4a  78.5% is the K=1 value in Table 7
    ('07_results_comparative_analysis.tex',
     r'with base class accuracy collapsing from $78.5\%$ down to $58.6\%$---',
     r'while its base class accuracy falls from $78.5\%$ at $K=1$ to $58.6\%$ at $K=10$---'),
    # 4b  threshold was chosen to maximize macro F1 (Section 6), not deliberately conservative
    ('09_error_analysis_discussion.tex',
     r'This conservative over-rejection strategy ensures defect coverage',
     r'This over-rejection occurs at the operating threshold selected to maximize the macro $\mathrm{F}_1$-score on the validation split (Section~\ref{subsec:inference_tuning}); it retains defect coverage'),
    ('09_error_analysis_discussion.tex',
     r'reflecting conservative thresholding to eliminate defect escapes.',
     r'at the operating threshold calibrated for macro $\mathrm{F}_1$ on validation.'),
    ('09_error_analysis_discussion.tex',
     r'conservative decision thresholding induces significant dispersion toward the background class',
     r'predictions at the operating threshold show significant dispersion toward the background class'),
    ('09_error_analysis_discussion.tex',
     r'This deliberate bias reflects the aggressive defect-catching operational stance, prioritizing near-zero defect escapes over base-class recall.',
     r'The operating threshold was selected to maximize the macro $\mathrm{F}_1$-score across novel defect classes on the validation split (Section~\ref{subsec:inference_tuning}).'),
    # 4c  Row 1 pixel counts: Extreme R-CNN has the larger FP area on this frame
    ('09_error_analysis_discussion.tex',
     r'standard Faster R-CNN produces pervasive false positive regions ($\mathrm{FP} = 44{,}429\,\mathrm{pixels}$), hallucinating both missing closures and structural deformities. In contrast, Extreme R-CNN achieves effective background suppression across the bottle silhouette ($\mathrm{TN} = 123{,}429\,\mathrm{pixels}$), though it exhibits an over-rejection false alarm on the lower wall ($\mathrm{FP} = 74{,}131\,\mathrm{pixels}$, predicted \textit{crumbled} with confidence $0.57$). In high-throughput packaging, this conservative bias protects against escaped defects at the cost of minor secondary manual audit.',
     r'standard Faster R-CNN produces false positive regions ($\mathrm{FP} = 44{,}429\,\mathrm{pixels}$), hallucinating both missing closures and structural deformities. Extreme R-CNN produces a larger false positive area on this frame ($\mathrm{FP} = 74{,}131\,\mathrm{pixels}$), from a \textit{crumbled} prediction on the lower wall with confidence $0.57$, and $\mathrm{TN} = 123{,}429\,\mathrm{pixels}$.'),
]

for fn, old, new in EDITS:
    p = BASE + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    n = s.count(old)
    assert n == 1, (fn, n, old[:60])
    s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', fn, old[:50])
