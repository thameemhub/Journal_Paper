"""Final spacing nudges: Fig. 8 containers, Figs. 5a/5b RoI token, Fig. 4a box 4 (positions only)."""
import io
SRC = 'C:\\Journal_Paper\\manuscript\\figures\\src\\'


def edit(fn, pairs):
    p = SRC + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a, s.count(a))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', fn)


edit('fig3_loss_flow.tex', [(r'(sum_total) at (6.2, 3.8)', r'(sum_total) at (6.55, 3.8)')])
edit('fig_supp1a_head_cls.tex', [(r'\node[token_in_h] (roi) at (7mm, 28.0mm) {};', r'\node[token_in_h] (roi) at (5.5mm, 28.0mm) {};')])
edit('fig_supp1b_head_reg.tex', [(r'\node[token_in_h] (roi) at (7mm, 33.0mm) {};', r'\node[token_in_h] (roi) at (5.5mm, 33.0mm) {};')])
edit('fig_supp4a_synth_perturb.tex', [(r'(s4) at (63.5mm, 15mm)', r'(s4) at (62.5mm, 15mm)')])
