"""Round 35 (2026-11-29): /humanizer flag pass on r34. Wording only: no number, symbol, table, figure,
equation, label or reference changes."""
import os, sys

S = 'sections_rewritten/'
M4 = S + '04_proposed_methodology.tex'
E = [
 (M4, r'Fig.~\ref{fig:overall_architecture} gives an overview of the complete framework. In Stage~1,',
      r'Fig.~\ref{fig:overall_architecture} shows the complete framework. In Stage~1,'),
 (M4, r' The following subsections describe each part.', ''),
 (M4, r'\caption{Proposed Extreme R-CNN architecture tailored for high-speed container defect inspection.',
      r'\caption{Proposed Extreme R-CNN architecture for high-speed container defect inspection.'),
 (M4, r'Synthesized training samples enter dual-stream Teacher and Student networks.',
      r'Synthesized training samples enter the Teacher and Student networks.'),
 (M4, r'(b)~Four-layer convolutional regression branch with Batch Normalization preserving spatial feature hierarchies for precise bounding-box parameter estimation.}',
      r'(b)~Four-layer convolutional regression branch with batch normalization, which keeps the spatial layout of the features for bounding-box regression.}'),
 (M4, r'(a)~Two-layer MLP classification branch generating 1024-dimensional normalized embeddings',
      r'(a)~Two-layer MLP classification branch that outputs 1024-dimensional normalized embeddings'),
 (M4, r'Synthesis improves performance substantially only when it is combined with unfrozen backbone fine-tuning, feature hint distillation, and metric separation.',
      r'In the ablation, synthesis helps only in combination with unfrozen backbone fine-tuning, feature hint distillation, and metric separation.'),
 (S + '02_related_work.tex',
  r'addressed the foreground-background class imbalance of dense detectors, enabling real-time deployment.',
  r'addressed the foreground-background class imbalance of dense detectors.'),
 (S + '06_implementation_details.tex',
  'We therefore calibrate inference on the validation split:\n\\begin{enumerate}\n    \\item \\textbf{Resolution and TTA Calibration:} For each converged checkpoint,',
  'We therefore calibrate inference on the validation split in two steps. First, for each converged checkpoint,'),
 (S + '06_implementation_details.tex',
  'is fixed for the final test evaluation.\n    \\item \\textbf{Operational Confidence Selection:} On the validation set, we evaluate',
  'is fixed for the final test evaluation. Second, on the validation set, we evaluate'),
 (S + '06_implementation_details.tex',
  'while constraining false alarms on base classes.\n\\end{enumerate}\n',
  'while constraining false alarms on base classes.\n\n'),
]


def apply(base):
    for f, old, new in E:
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        if old not in s and '\r\n' in s:
            old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
        assert s.count(old) == 1, (f, old[:70], s.count(old))
        open(p, 'wb').write(s.replace(old, new).encode('utf-8'))


if __name__ == '__main__':
    apply(sys.argv[1])
    print('%d edits applied' % len(E))
