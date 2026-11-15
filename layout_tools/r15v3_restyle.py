"""architecture_v3: make a role-styled copy of a figure source by exact node-style substitutions.
Every substitution must match exactly once; only style keys change (no text, coordinate or arrow change).
Usage: python r15v3_restyle.py <name>     (rules in RULES below; source = architecture_v2/<name>_DRAFT.tex)"""
import os, sys

V2 = r'C:\Journal_Paper\figures\architecture_v2'
V3 = r'C:\Journal_Paper\figures\architecture_v3'
RULES = {
    'fig2_proposed_extreme_rcnn': [
        (r'% arch_overview -- Extreme R-CNN architecture (primary figure, round 14 draft).', r'% Fig. 2 -- Extreme R-CNN architecture, architecture_v3 DRAFT (role-based style).'),
        (r'\node[data, minimum width=14mm] (synth)', r'\node[synth, minimum width=14mm] (synth)'),
        (r'\node[frozen, minimum width=14.5mm] (t_back)', r'\node[bkb, frz] (t_back)'),
        (r'\node[trainable, minimum width=14.5mm] (s_back)', r'\node[bkb] (s_back)'),
        (r'\node[frozen, minimum width=13mm] (t_fpn)', r'\node[fpn, frz, minimum width=13mm] (t_fpn)'),
        (r'\node[trainable, minimum width=13mm] (s_fpn)', r'\node[fpn, minimum width=13mm] (s_fpn)'),
        (r'\node[loss, minimum width=13mm] (hint_loss)', r'\node[lossb, minimum width=13mm] (hint_loss)'),
        (r'\node[trainable, minimum width=13mm] (rpn)', r'\node[rpnb, minimum width=13mm] (rpn)'),
        (r'\node[token] (roi)', r'\node[roi] (roi)'),
        (r'\node[trainable, minimum width=13.5mm] (fc_head)', r'\node[head, minimum width=13.5mm] (fc_head)'),
        (r'\node[trainable, minimum width=13.5mm] (conv_head)', r'\node[head, minimum width=13.5mm] (conv_head)'),
        (r'\node[loss, minimum width=13.5mm] (triplet)', r'\node[lossb, minimum width=13.5mm] (triplet)'),
        (r'\node[outsq] (cls_out)', r'\node[outtag, fill=outOrange] (cls_out)'),
        (r'\node[outsq] (box_out)', r'\node[outtag, fill=outGreen] (box_out)'),
    ],
}
if __name__ == '__main__':
    n = sys.argv[1]
    s = open(os.path.join(V2, n + '_DRAFT.tex'), encoding='utf-8').read()
    for a, b in RULES.get(n, []):
        assert s.count(a) == 1, (n, a, s.count(a))
        s = s.replace(a, b)
    open(os.path.join(V3, n + '_DRAFT.tex'), 'w', encoding='utf-8', newline='\n').write(s)
    print('written', n, len(RULES.get(n, [])), 'substitutions')
