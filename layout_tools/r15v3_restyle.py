"""architecture_v3: make a role-styled copy of a figure source by exact node-style substitutions.
Every substitution must match exactly once; only style keys change (no text, coordinate or arrow change).
Usage: python r15v3_restyle.py <name>     (rules in RULES below; source = architecture_v2/<name>_DRAFT.tex)"""
import os, re, sys

V2 = r'C:\Journal_Paper\figures\architecture_v2'
V3 = r'C:\Journal_Paper\figures\architecture_v3'
RULES = {
    'fig2_proposed_extreme_rcnn': [
        (r'% arch_overview -- Extreme R-CNN architecture (primary figure, round 14 draft).', r'% Fig. 2 -- Extreme R-CNN architecture, architecture_v3 DRAFT (role-based style).'),
        (r'\node[data, minimum width=14mm] (synth)', r'\node[synth, minimum width=14mm] (synth)'),
        (r'\node[frozen, minimum width=14.5mm] (t_back)', r'\node[bkbF] (t_back)'),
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
    # r15 decision 1: layout-only fixes (no content change)
    'fig_supp3a_triplet_before': [
        (r'node[lbl, above, sloped] {$D_{ap}$}', r'node[lbl, above=1.4mm, sloped] {$D_{ap}$}'),
    ],
    'fig1_pipeline_overview': [
        (r'\node[losslbl, anchor=south] at (50.5,31) {Fail:', r'\node[losslbl, anchor=south east] at (86.5,31) {Fail:'),
    ],
}
OT, OG = 'outtag, fill=outOrange', 'outtag, fill=outGreen'
ROLE = {   # node name -> new role key (STYLE_SPEC.md table); nodes not listed keep their key (redefined in figref.tex)
    'fig1_faster_rcnn_baseline': {'backbone': 'bkb', 'fpn': 'fpn', 'rpn': 'rpnb', 'roi': 'roi', 'box_head': 'head', 'cls_out': OT, 'box_out': OG},
    'fig_supp2a_hint_extract': {'t_back': 'bkbF', 't_fpn': 'fpn, frz', 's_back': 'bkb', 's_fpn': 'fpn'},
    'fig_supp1a_head_cls': {'roi': 'roi', 'fc1': 'head', 'fc2': 'head', 'cos_cls': 'head', 'cls_out': OT},
    'fig_supp1b_head_reg': {'roi': 'roi', 'conv4': 'head', 'flat_fc': 'head', 'bbox_pred': 'head', 'box_out': OG},
    'fig_supp4a_synth_perturb': {'s3': 'synth'},
    'fig_supp4b_synth_canvas': {'s5': 'synth'},
    'fig3_loss_flow': {'up_head': 'head', 'up_body': 'bkb'},
    'fig_supp5_training_schedule': {'s1_back': 'bkb', 's1_head': 'head', 'dec_heads': 'head'},
    'fig3_change_map': {'tgt_synth': 'synth'},
}
if __name__ == '__main__':
  for n in sys.argv[1:]:
    s = open(os.path.join(V2, n + '_DRAFT.tex'), encoding='utf-8').read()
    for a, b in RULES.get(n, []):
        assert s.count(a) == 1, (n, a, s.count(a))
        s = s.replace(a, b)
    # role map by node name: replace the role key (first option) and drop old colour/outline overrides
    k = 0
    for node, new in ROLE.get(n, {}).items():
        pat = re.compile(r'\\node\[([^\]]*)\](\s*)\(' + re.escape(node) + r'\)')
        ms = list(pat.finditer(s))
        assert len(ms) == 1, (n, node, len(ms))
        opts = [o.strip() for o in ms[0].group(1).split(',')]
        keep = [o for o in opts[1:] if not re.match(r'(draw|fill|double|double distance)=|line width=0\.5pt$', o)]
        s = s[:ms[0].start()] + '\\node[' + ', '.join([new] + keep) + ']' + ms[0].group(2) + '(' + node + ')' + s[ms[0].end():]
        k += 1
    s = s.replace(r'\input{figref.tex}', r'\input{figref_v3.tex}')
    assert s.count(r'\input{figref_v3.tex}') == 1
    open(os.path.join(V3, n + '_DRAFT.tex'), 'w', encoding='utf-8', newline='\n').write(s)
    print('written', n, len(RULES.get(n, [])), 'substitutions,', k, 'role changes')
