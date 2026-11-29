"""Round 34 (2026-11-29): add the overall architecture figure (fig0_overall_architecture.pdf) as Section 4.1.
The paragraph and caption repeat only facts and values already stated in the paper; no result number is added."""
import os, sys, shutil

B = sys.argv[1]
FIG = sys.argv[2]
shutil.copy2(FIG, os.path.join(B, 'figures', 'fig0_overall_architecture.pdf'))
os.makedirs(os.path.join(B, 'figures', 'src'), exist_ok=True)
shutil.copy2(FIG.replace('.pdf', '.tex'), os.path.join(B, 'figures', 'src', 'fig0_overall_architecture.tex'))

NEW = r"""
\subsection{Overall framework}
\label{subsec:overall_framework}
Fig.~\ref{fig:overall_architecture} gives an overview of the complete framework. In Stage~1, a Faster R-CNN detector with a ResNet-50-FPN~v2 backbone, initialized from MS~COCO weights, is trained on the 681 training images with the novel defect annotations removed, which gives the base teacher $\theta_{\mathrm{base}}$. Head surgery then extends the predictor to $|\mathcal{C}|+1 = 6$ classes. In Stage~2, a balanced support set with $K=10$ instances per class is drawn for each of three seeds, and sample synthesis ($p_{\mathrm{syn}} = 0.5$) is applied before the images reach the frozen teacher and the trainable student, both of which start from $\theta_{\mathrm{base}}$. The hint loss ($\lambda_d = 10.0$) ties the student FPN features to those of the teacher on base-class images. The proposals of the student RPN are pooled by RoIAlign and passed to the decoupled heads: the FC head with cosine classification and the triplet loss ($m = 0.3$), and the Conv-4 regression head. The adapted detector $f_{\theta^*}$ is calibrated on the validation split (resolution, test-time augmentation and the confidence threshold $\gamma_{\mathrm{conf}}^*$) and then evaluated once on the held-out test split. Inline deployment is a proposed design that we have not validated (Section~\ref{sec:deployment_considerations}). The following subsections describe each part.

\begin{figure}[!t]
\centering
\includegraphics[width=\textwidth]{figures/fig0_overall_architecture.pdf}
\caption{Overall architecture of the few-shot Extreme R-CNN framework. (a)~Stage~1 base pre-training on the base classes gives the base teacher $\theta_{\mathrm{base}}$, and head surgery extends the predictor to six classes. (b)~Stage~2 few-shot adaptation at $K=10$: sample synthesis, a frozen teacher and a trainable student with masked hint distillation, and decoupled heads with the triplet loss. (c)~Calibration on the validation split, single evaluation on the held-out test split, and the proposed (not validated) deployment.}
\label{fig:overall_architecture}
\end{figure}
"""

p = os.path.join(B, 'sections_rewritten', '04_proposed_methodology.tex')
s = open(p, 'rb').read().decode('utf-8')
anchor = '\\label{sec:proposed_methodology}'
assert s.count(anchor) == 1
eol = '\r\n' if s.find('\r\n') != -1 and s.find('\r\n') == s.find('\n') - 1 else '\n'
i = s.index(anchor) + len(anchor)
i = s.index('\n', i) + 1
s = s[:i] + NEW.lstrip('\n').replace('\n', eol) + eol + s[i:]
open(p, 'wb').write(s.encode('utf-8'))
print('figure and Section 4.1 added (eol %r)' % eol)
