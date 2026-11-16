"""Round 22: print Figs. 12 and 13 at 0.8\\linewidth (the size they are now drawn for). Exact replacements."""
import os
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r22_DRAFT')
S = 'sections_rewritten/'
E = [
 (S + '07_results_comparative_analysis.tex', 'Fig. 12 width',
  r'\includegraphics[width=0.46\linewidth]{figures/fsod_kshot_benchmark.png}',
  r'\includegraphics[width=0.8\linewidth]{figures/fsod_kshot_benchmark.png}', 'layout only'),
 (S + '08_ablation_study.tex', 'Fig. 13 width',
  r'\includegraphics[width=0.72\linewidth]{figures/fnr_ablation_comparison.png}',
  r'\includegraphics[width=0.8\linewidth]{figures/fnr_ablation_comparison.png}', 'layout only'),
]
# ------------------------------------------------------------------ apply
if __name__ == '__main__':
    for f, sec, old, new, src in E:
        p = os.path.join(M, f)
        s = open(p, 'rb').read().decode('utf-8')
        assert s.count(old) == 1, (f, old)
        open(p, 'wb').write(s.replace(old, new).encode('utf-8'))
    print('%d edits applied' % len(E))
