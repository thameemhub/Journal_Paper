"""Round 12, Step 3: the proposed text edits (Section 4.2, Fig. 2 and Fig. 3 captions).
Usage: python step3_text_edits.py <manuscript_root> check|apply
check: confirms that every 'before' string occurs exactly once and prints the pairs.
apply: writes the edits byte-safely (CRLF/LF kept) to <manuscript_root>/sections_rewritten/04_proposed_methodology.tex."""
import os, re, sys

EDITS = [
    ('S3-1', 'Fig. 2 caption, last sentence (deleted)',
     r' Red markers (\textsf{C1}--\textsf{C7}) denote specific adaptation mechanisms relative to the baseline.}',
     r'}'),
    ('S3-2', 'Section 4.2, second paragraph, last sentence',
     r'Red markers \textsf{C1}--\textsf{C5} and \textsf{C7} indicate our changes to the baseline; the two-stage training schedule (\textsf{C6}) is described in Section~\ref{subsec:training_schedule} and Fig.~\ref{fig:training_schedule}.',
     r'Fig.~\ref{fig:change_map} compares these components with their baseline counterparts, and the two-stage training schedule is described in Section~\ref{subsec:training_schedule} and Fig.~\ref{fig:training_schedule}.'),
    ('S3-3', 'Fig. 3 caption',
     r'\caption{Architectural change map aligning baseline Faster R-CNN modules (top row) with the corresponding Extreme R-CNN modules (bottom row). Change markers \textsf{C1} through \textsf{C7} indicate modified blocks and newly introduced loss objectives.}',
     r'\caption{Baseline Faster R-CNN modules (top row) aligned with the corresponding Extreme R-CNN modules (bottom row). Solid connectors mark modified blocks, and dashed connectors mark new modules.}'),
    ('S3-4', 'Section 4.2, last sentence (calibrated wording)',
     r'By routing classification through a TwoMLP block paired with cosine hyperspherical normalization and metric triplet learning, while assigning regression to a dedicated four-layer convolutional sub-network, Extreme R-CNN ensures orthogonal gradient propagation and sharp categorical boundaries.',
     r'Extreme R-CNN routes classification through a TwoMLP block paired with cosine hyperspherical normalization and metric triplet learning, and assigns regression to a dedicated four-layer convolutional sub-network. This split is intended to provide orthogonal gradient propagation and sharp categorical boundaries.'),
]

if __name__ == '__main__':
    root, mode = sys.argv[1], sys.argv[2]
    p = os.path.join(root, 'sections_rewritten', '04_proposed_methodology.tex')
    data = open(p, 'rb').read()
    for k, where, a, b in EDITS:
        n = data.count(a.encode('utf-8'))
        print('%s %-48s occurrences: %d' % (k, where, n))
        assert n == 1, k
        if mode == 'apply':
            data = data.replace(a.encode('utf-8'), b.encode('utf-8'), 1)
    if mode == 'apply':
        open(p, 'wb').write(data)
        print('applied to', p)
