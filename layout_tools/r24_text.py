"""Round 24: put the External Dataset E (E2) few-shot result into the paper copy manuscript_r24_DRAFT.
Source of all wording and numbers: external_eval_DRAFT/wording_E2_DRAFT/PAPER_WORDING_E2_DRAFT.md (A1-A4, B1-B6, B9;
section 0 resolved with the CSV-exact wording; A3 option (a); B7 and B8 not applied).
Exact replacements, each old string must occur once. Line endings of each file are kept."""
import os
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r24_DRAFT')
S = 'sections_rewritten/'
TABLE_SRC = os.path.join(ROOT, r'external_eval_DRAFT\wording_E2_DRAFT\table_E2_DRAFT.tex')

A1 = r"""In addition, we ran few-shot adaptation with both $V0$ (TFA with a cosine classifier) and $V4$ (Extreme R-CNN) on one further external dataset, External Dataset E~\cite{bottle2024defectE}: 531 images ($640\times640$ pixels) of plastic water bottles of one brand and bottle design, published on Roboflow Universe by the workspace ``bottle'' (version~1) under the CC~BY~4.0 licence. It has eight annotated classes. We kept its official split of 373 training, 105 validation and 53 test images. A difference-hash check (256 bits, Hamming distance $\le 10$) found no near-duplicate between the test split and the training or validation splits, and none between this dataset and the primary dataset. The novel classes were fixed before any run by one rule: of the classes that denote a defect, the two with the fewest training boxes are novel (\textit{Defective\_cap}, 38 boxes, and \textit{Dirt}, 53 boxes); the other six classes are base classes. The base model was trained once (seed~0) on the training split with the novel boxes removed and was shared by $V0$ and $V4$. Few-shot adaptation used $K{=}10$ instances for each of the eight classes and five support seeds ($\mathcal{S}\in\{0,\dots,4\}$); for each seed both methods received the same support set. All training settings were those used for the primary dataset, without tuning for this dataset. Early stopping, the inference size, flip test-time augmentation and the confidence threshold were chosen on the validation split, and the test split was evaluated once per run. This protocol was written down and fixed before the first run."""

A2_PARA = r"""Table~\ref{tab:external_e_fewshot} reports External Dataset E, whose test split has 53 images with 18 novel-class boxes (5 \textit{Defective\_cap}, 13 \textit{Dirt}), so all intervals are wide. $V4$ reached a higher $n\mathrm{AP}_{50}$ than $V0$ in all five seeds ($0.495 \pm 0.019$ against $0.353 \pm 0.074$); the paired difference is $+0.142$ with a 95\% interval of $[+0.0005, +0.229]$, whose lower end is close to zero. About three quarters of this difference comes from \textit{Defective\_cap}, a class with 5 test boxes: both methods detected all 5 boxes at the operating threshold in every run, and the difference in its $\mathrm{AP}_{50}$ ($+0.217$, interval $[-0.067, +0.360]$) comes from false positives rather than misses (3--6 false positives per run with $V4$ against 5--10 with $V0$). Neither method learned to detect \textit{Dirt} reliably: $V0$ detected none of the 13 \textit{Dirt} boxes in any run, $V4$ detected at most 2 of them, and \textit{Dirt} $\mathrm{AP}_{50}$ was $0.005$ for $V0$ and $0.071$ for $V4$. Base-class $\mathrm{AP}_{50}$ was slightly lower with $V4$ (difference $-0.011$, interval $[-0.018, -0.004]$). The differences in $\mathrm{mAP}@0.5$, $\mathrm{mAP}@0.5{:}0.95$ and the novel-class false negative rate have 95\% intervals that include zero. These results come from one small dataset of a single brand and do not show that either method generalizes to other datasets, brands or bottle types."""

A3 = r""" External Dataset E is the Roboflow Universe project ``bottle defect detection'' (\texttt{bottle-tcgya/bottle-defect-detection-0xnye}, version~1) created by the Roboflow workspace ``bottle'' and released under the CC~BY~4.0 licence~\cite{bottle2024defectE}."""

A4 = r"""
% 40. External Dataset E (Roboflow Universe)
@misc{bottle2024defectE,
  author       = {{bottle}},
  title        = {bottle defect detection dataset, version 1 ({Roboflow Universe})},
  howpublished = {\url{https://universe.roboflow.com/bottle-tcgya/bottle-defect-detection-0xnye}},
  year         = {2024},
  month        = mar,
  note         = {Dataset under CC BY 4.0 licence, accessed 18 November 2026}
}
"""


def table_text():
    t = open(TABLE_SRC, encoding='utf-8').read()
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('% PROPOSAL ONLY'))
    # the header row ends with a single backslash in the proposal file (row break lost); restore "\\"
    assert t.count('(paired) \\\n') == 1
    t = t.replace('(paired) \\\n', '(paired) \\\\\n')
    # layout only: column widths 346 pt -> 341 pt so the table fits the 360 pt text width
    assert t.count('{T{92pt} T{82pt} T{82pt} T{90pt}}') == 1
    t = t.replace('{T{92pt} T{82pt} T{82pt} T{90pt}}', '{T{90pt} T{81pt} T{81pt} T{89pt}}')
    return t.strip()


# (file, id, old, new, source)
E = [
 (S + '05_dataset_experimental_design.tex', 'B1',
  r'inspection benchmarks, External Datasets A, B, C, and D. All are publicly available',
  r'inspection benchmarks, External Datasets A, B, C, and D, without target training, and run few-shot adaptation on a fifth, External Dataset E. External Datasets A--D are publicly available',
  'PAPER_WORDING B1 (+ "All are" -> "External Datasets A--D are", since E was not checked for COCO JSON format)'),
 (S + '05_dataset_experimental_design.tex', 'B2+A1',
  r'container imaging distributions without target-domain retraining.',
  r'container imaging distributions (External Datasets A--D) without target-domain retraining.' + '\n\n' + A1,
  'PAPER_WORDING B2, A1'),
 (S + '07_results_comparative_analysis.tex', 'B3',
  r'were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), so we make no cross-dataset comparison with them.',
  r'were evaluated only on the primary dataset (Table~\ref{tab:main_comparison}), except that $V0$ (TFA with a cosine classifier) was also run on External Dataset E; we make no other cross-dataset comparison with them.',
  'PAPER_WORDING B3'),
 (S + '07_results_comparative_analysis.tex', 'B4+A2',
  r'whether few-shot target adaptation would close this gap was not tested.',
  r'few-shot target adaptation was tested only on External Dataset E (below).' + '\n\n@@TABLE@@\n\n' + A2_PARA,
  'PAPER_WORDING B4, A2 table and A2-1..A2-7'),
 (S + '11_limitations_future_work.tex', 'B5',
  r'Fifth, cross-dataset transfer was evaluated for Extreme R-CNN only and only without target training (one run, no seeds), with $\mathrm{mAP}@0.5$ between $0.089$ and $0.456$ (Table~\ref{tab:cross_dataset_transfer}); evaluating few-shot target adaptation and the baselines on the external domains remains future work.',
  r'Fifth, on External Datasets A--D transfer was evaluated for Extreme R-CNN only and without target training (one run, no seeds), with $\mathrm{mAP}@0.5$ between $0.089$ and $0.456$ (Table~\ref{tab:cross_dataset_transfer}); few-shot adaptation was run on one small external dataset (External Dataset E, 53 test images), where neither method learned the \textit{Dirt} class, so evaluation on further external datasets remains future work.',
  'PAPER_WORDING B5'),
 (S + '12_conclusion.tex', 'B6',
  r'and the baselines on the external datasets were not evaluated in this study;',
  r'and the baselines on External Datasets A--D were not evaluated in this study;',
  'PAPER_WORDING B6'),
 (S + '13_declarations.tex', 'B9+A3',
  r'the Primary Dataset and four external transfer corpora (External Datasets A, B, C, and D), publicly accessible',
  r'the Primary Dataset and five external corpora (External Datasets A--E), publicly accessible',
  'PAPER_WORDING B9'),
 (S + '13_declarations.tex', 'A3',
  r'are available from the corresponding author upon reasonable academic request.',
  r'are available from the corresponding author upon reasonable academic request.' + A3,
  'PAPER_WORDING A3 option (a)'),
]


def resolved():
    """E with the table inserted and newlines converted to each file's line ending."""
    out = []
    tab = table_text()
    for f, i, old, new, src in E:
        out.append((f, i, old, new.replace('@@TABLE@@', tab), src))
    return out


def apply_to(base):
    for f, i, old, new, src in resolved():
        p = os.path.join(base, f)
        s = open(p, 'rb').read().decode('utf-8')
        assert s.count(old) == 1, (f, i)
        pos = s.index(old)
        eol = '\r\n' if s[pos:].split('\n', 1)[0].endswith('\r') else '\n'
        s = s.replace(old, new.replace('\n', eol))
        open(p, 'wb').write(s.encode('utf-8'))
    p = os.path.join(base, 'references.bib')
    s = open(p, 'rb').read().decode('utf-8')
    assert 'bottle2024defectE' not in s
    eol = '\r\n' if '\r\n' in s else '\n'
    open(p, 'wb').write((s.rstrip() + eol + A4.replace('\n', eol)).encode('utf-8'))


if __name__ == '__main__':
    apply_to(M)
    print('%d text edits + 1 bib entry applied' % len(E))
