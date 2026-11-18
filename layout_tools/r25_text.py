"""Round 25: remove Table 10 (zero-shot External Datasets A-D) and every mention of A-D; the few-shot table of the
former External Dataset E takes its place and the dataset is called "the external dataset".
Author's instruction 2026-11-18: "remove table 10, replace with table 11"; answers: drop A-D entirely, name "External Dataset".
Numbers are unchanged from round 24 (frozen E2 CSVs). Exact replacements; block entries replace start..end inclusive."""
import os
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r25_DRAFT')
S = 'sections_rewritten/'

SEC5_NEW = r"""\subsection{External Dataset}
\label{subsec:cross_dataset_benchmarks}
To test the methods beyond the primary dataset, we ran few-shot adaptation with both $V0$ (TFA with a cosine classifier) and $V4$ (Extreme R-CNN) on one external dataset~\cite{bottle2024defectE}: 531 images ($640\times640$ pixels) of plastic water bottles of one brand and bottle design, published on Roboflow Universe by the workspace ``bottle'' (version~1) under the CC~BY~4.0 licence. It has eight annotated classes. We kept its official split of 373 training, 105 validation and 53 test images. A difference-hash check (256 bits, Hamming distance $\le 10$) found no near-duplicate between the test split and the training or validation splits, and none between this dataset and the primary dataset. The novel classes were fixed before any run by one rule: of the classes that denote a defect, the two with the fewest training boxes are novel (\textit{Defective\_cap}, 38 boxes, and \textit{Dirt}, 53 boxes); the other six classes are base classes. The base model was trained once (seed~0) on the training split with the novel boxes removed and was shared by $V0$ and $V4$. Few-shot adaptation used $K{=}10$ instances for each of the eight classes and five support seeds ($\mathcal{S}\in\{0,\dots,4\}$); for each seed both methods received the same support set. All training settings were those used for the primary dataset, without tuning for this dataset. Early stopping, the inference size, flip test-time augmentation and the confidence threshold were chosen on the validation split, and the test split was evaluated once per run. This protocol was written down and fixed before the first run. Table~\ref{tab:cross_dataset_specs} lists the specifications of the external dataset next to those of the primary dataset.

\begin{table}[!t]
\centering
\caption{Primary and External Dataset Specifications}
\label{tab:cross_dataset_specs}
\tablesetupA
\begin{tabularboxA}
\begin{tabular}{l P{104pt} c c r l}
\toprule
\tableheaderfont Dataset & \tableheaderfont \shortstack[l]{Domain /\\Inspection Focus} & \tableheaderfont \shortstack{Base\\Classes} & \tableheaderfont \shortstack{Novel\\Classes} & \tableheaderfont Images & \tableheaderfont License \\
\midrule
\textbf{Primary Line} & Industrial container packaging line & 3 & 2 & 716 & CC BY 4.0 \\
\textbf{External} & Plastic water bottle defect inspection (one brand) & 6 & 2 & 531 & CC BY 4.0 \\
\bottomrule
\end{tabular}
\end{tabularboxA}
\tablenoteA{Images: all annotated images of each dataset. The external dataset keeps its official split of 373 training, 105 validation and 53 test images; its novel classes are \textit{Defective\_cap} and \textit{Dirt}. Full source attributions are provided in the Data Availability statement.}
\end{table}"""

SEC7_NEW = r"""\subsection{Generalization to an External Dataset}
\label{subsec:cross_dataset_transfer}
To assess generalization beyond the primary bottling line, we ran few-shot adaptation with $V0$ (TFA with a cosine classifier) and $V4$ (Extreme R-CNN) on one external dataset of plastic water bottles (Section~\ref{subsec:cross_dataset_benchmarks} and Table~\ref{tab:cross_dataset_specs}), with $K{=}10$ and five support seeds ($\mathcal{S}\in\{0,\dots,4\}$); on the primary dataset three seeds were used. Faster R-CNN and Meta R-CNN were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), so we make no cross-dataset comparison with them.

\begin{table}[!htbp]
\centering
\caption{Few-Shot Adaptation on the External Dataset ($K{=}10$, Five Seeds)}"""

ABS_OLD = r"""Applied without target training to four external datasets, the model reached $\mathrm{mAP}@0.5$ between $0.089$ and $0.456$, so transfer to these domains was weak."""
ABS_NEW = r"""On an external dataset of plastic water bottles (53 test images, five seeds), Extreme R-CNN reached a higher $n\mathrm{AP}_{50}$ than TFA with a cosine classifier ($0.495$ against $0.353$; paired 95\% interval of the difference $[+0.0005, +0.229]$), but neither method learned to detect one of the two novel classes (\textit{Dirt})."""

# (file, id, old, new) ; old may be ('BLOCK', start_marker, end_marker)
E = [
 ('main_ijprai_rewritten.tex', 'abstract', ABS_OLD, ABS_NEW),
 (S + '05_dataset_experimental_design.tex', 'sec5 block',
  ('BLOCK', r'\subsection{Cross-Dataset Generalization Benchmarks}', r'This protocol was written down and fixed before the first run.'),
  SEC5_NEW),
 (S + '07_results_comparative_analysis.tex', 'sec7 block (Table 10 removed)',
  ('BLOCK', r'\subsection{Cross-Dataset Generalization and Domain Transfer}', r'\caption{Few-Shot Adaptation on External Dataset E ($K{=}10$, Five Seeds)}'),
  SEC7_NEW),
 (S + '07_results_comparative_analysis.tex', 'table note',
  r'\tlaynote{External Dataset E, test split of 53 images;',
  r'\tlaynote{External dataset, test split of 53 images;'),
 (S + '07_results_comparative_analysis.tex', 'paragraph',
  r'Table~\ref{tab:external_e_fewshot} reports External Dataset E, whose test split',
  r'Table~\ref{tab:external_e_fewshot} reports the external dataset, whose test split'),
 (S + '11_limitations_future_work.tex', 'fifth limitation',
  ('BLOCK', r'Fifth, on External Datasets A--D transfer', r'so evaluation on further external datasets remains future work.'),
  r'Fifth, generalization beyond the primary dataset was evaluated on one small external dataset only (53 test images, five seeds, $V0$ and $V4$ only; Table~\ref{tab:external_e_fewshot}), where neither method learned the \textit{Dirt} class; evaluation on further external datasets and with the other baselines remains future work.'),
 (S + '12_conclusion.tex', 'conclusion transfer',
  r'Applied without target training, the model transferred poorly to four external datasets ($\mathrm{mAP}@0.5$ between $0.089$ and $0.456$).',
  r'With few-shot adaptation on one small external dataset, Extreme R-CNN reached a higher $n\mathrm{AP}_{50}$ than TFA with a cosine classifier ($0.495$ against $0.353$), but neither method learned the \textit{Dirt} class.'),
 (S + '12_conclusion.tex', 'conclusion baselines',
  r'and the baselines on External Datasets A--D were not evaluated in this study;',
  r'and the Faster R-CNN and Meta R-CNN baselines on the external dataset were not evaluated in this study;'),
 (S + '13_declarations.tex', 'data availability 1',
  r'the Primary Dataset and five external corpora (External Datasets A--E), publicly accessible',
  r'the Primary Dataset and one external dataset, publicly accessible'),
 (S + '13_declarations.tex', 'data availability 2',
  r'External Dataset E is the Roboflow Universe project',
  r'The external dataset is the Roboflow Universe project'),
]


def apply_to(base):
    for f, i, old, new in E:
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        if isinstance(old, tuple):
            _, a, b = old
            assert s.count(a) == 1 and s.count(b) == 1, (f, i)
            ia, ib = s.index(a), s.index(b) + len(b)
            assert ia < ib, (f, i)
            old = s[ia:ib]
        assert s.count(old) == 1, (f, i)
        pos = s.index(old)
        eol = '\r\n' if s[pos:].split('\n', 1)[0].endswith('\r') else '\n'
        open(p, 'wb').write(s.replace(old, new.replace('\r\n', '\n').replace('\n', eol)).encode('utf-8'))


if __name__ == '__main__':
    apply_to(M)
    print('%d edits applied' % len(E))
