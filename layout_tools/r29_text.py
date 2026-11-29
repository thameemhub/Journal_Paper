"""Round 29: remove the external dataset (E2) from manuscript_r29_DRAFT (copy of r28). Numbers of the primary dataset untouched."""
import io, os, sys

M = r'C:\Journal_Paper\manuscript_r29_DRAFT'
S = os.path.join(M, 'sections_rewritten')
log = []


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, t):
    io.open(p, 'w', encoding='utf-8', newline='').write(t)


def rep(path, old, new, tag):
    t = rd(path)
    n = t.count(old)
    if n != 1:
        sys.exit('FAIL %s: found %d times' % (tag, n))
    wr(path, t.replace(old, new))
    log.append('%s: replaced %d chars with %d chars' % (tag, len(old), len(new)))


def cut_from(path, start, tag):
    """Delete from `start` (exact, unique) to end of file, keeping one trailing newline."""
    t = rd(path)
    if t.count(start) != 1:
        sys.exit('FAIL %s: start found %d times' % (tag, t.count(start)))
    i = t.index(start)
    nl = '\r\n' if '\r\n' in t else '\n'
    new = t[:i].rstrip() + nl
    wr(path, new)
    log.append('%s: removed %d chars (to end of file)' % (tag, len(t) - len(new)))


# 1 abstract
rep(os.path.join(M, 'main_ijprai_rewritten.tex'),
    r"On an external dataset of plastic water bottles (53 test images, five seeds), Extreme R-CNN reached a higher $n\mathrm{AP}_{50}$ than TFA with a cosine classifier ($0.495$ against $0.353$; paired 95\% interval of the difference $[+0.0005, +0.229]$), but neither method learned to detect one of the two novel classes (\textit{Dirt}). ",
    '', 'A1 abstract E2 sentence')

# 2 Section 5: External Dataset subsection + Table 5
cut_from(os.path.join(S, '05_dataset_experimental_design.tex'), r'\subsection{External Dataset}', 'A2 Sec 5 external subsection + table')

# 3 Section 7: external results subsection + table
cut_from(os.path.join(S, '07_results_comparative_analysis.tex'), r'\subsection{Generalization to an External Dataset}', 'A3 Sec 7 external subsection + table')

# 4 limitations, fifth item
rep(os.path.join(S, '11_limitations_future_work.tex'),
    r"Fifth, generalization beyond the primary dataset was evaluated on one small external dataset only (53 test images, five seeds, $V0$ and $V4$ only; Table~\ref{tab:external_e_fewshot}), where neither method learned the \textit{Dirt} class; evaluation on further external datasets and with the other baselines remains future work.",
    r"Fifth, all results come from a single dataset of one bottling line; generalization to other production lines, brands and container types was not evaluated and remains future work.",
    'A4 limitation 5')

# 5 conclusion
c = os.path.join(S, '12_conclusion.tex')
rep(c, r" With few-shot adaptation on one small external dataset, Extreme R-CNN reached a higher $n\mathrm{AP}_{50}$ than TFA with a cosine classifier ($0.495$ against $0.353$), but neither method learned the \textit{Dirt} class.",
    '', 'A5a conclusion E2 sentence')
rep(c, r"The deployment design, the image-level false alarm rate, and the Faster R-CNN and Meta R-CNN baselines on the external dataset were not evaluated in this study; testing them, and evaluating Extreme R-CNN at other shot counts, are the next steps.",
    r"The deployment design and the image-level false alarm rate were not evaluated in this study, and all results come from a single dataset; testing them, and evaluating Extreme R-CNN on other datasets and at other shot counts, are the next steps.",
    'A5b conclusion next steps')

# 6 data availability
d = os.path.join(S, '13_declarations.tex')
rep(d, r"comprise the Primary Dataset and one external dataset, publicly accessible under the CC BY 4.0 licence.",
    r"comprise the Primary Dataset, publicly accessible under the CC BY 4.0 licence.", 'A6a data availability')
rep(d, r" The external dataset is the Roboflow Universe project ``bottle defect detection'' (\texttt{bottle-tcgya/bottle-defect-detection-0xnye}, version~1) created by the Roboflow workspace ``bottle'' and released under the CC~BY~4.0 licence~\cite{bottle2024defectE}.",
    '', 'A6b data availability E2 source')

print('\n'.join(log))
