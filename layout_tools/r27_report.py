"""Writes layout_rounds/round27_paper_DRAFT/CHANGES_DRAFT.md: every r27 edit, old and new text, with its audit item."""
import os
ROOT = r'C:\Journal_Paper'
g = {'__name__': 'x'}
exec(open(os.path.join(ROOT, r'layout_tools\r27_text.py'), encoding='utf-8').read(), g)
WHY = {'D1': 'the code used batch-hard mining (64 anchors, 64 background RoIs as negatives only), not semi-hard',
       'D2': 'the code used SGD (momentum 0.9, wd 1e-4) in every stage, not AdamW',
       'D3': 'the code unfreezes only layer4 (C5) + FPN + RPN head; 48.63 M trainable matches this, not all 5 stages',
       'D4': 'the code early-stops and keeps the checkpoint on validation mAP50 over all classes; no harmonic mean',
       'D4 (Stage 1)': 'Stage 1 stops early (patience 6) on EMA base-class mAP50; 20 is the maximum',
       'D5': 'the code searches 0.10-0.95 and maximizes macro F1 over all 5 classes, no base constraint',
       'D6': 'the whole COCO detector (backbone, FPN, RPN, conv box head) was loaded, not only the backbone',
       'D7': 'the code synthesizes every support entry (all classes, p = 0.5), photometric perturbations only',
       'D8': 'lambda values were hard-coded; the sweep was off',
       'D9': "the run's own leakage report lists 8/25 test and 2/10 val frames with near-duplicates in train; no NMSE computed",
       'versions': 'PyTorch 2.12.0 with Torchvision 0.17.0 is not a real pair; the real versions were not saved',
       'latency not measured': 'no latency was recorded for the two-stage detectors',
       'latency not measured (Fig. 17)': 'no latency was recorded for the two-stage detectors',
       'D1 (Fig. 3)': 'see D1'}
L = ['# Round 27 changes (manuscript_r27_DRAFT vs manuscript_r26_DRAFT)', '',
     'Applied by `layout_tools/r27_text.py` (%d edits). Audit items refer to `model_rebuild_DRAFT/CODE_AUDIT_DRAFT.md`.' % len(g['E']),
     'One follow-up fix: the new leakage sentence first cited `sec:limitations`; it now cites `sec:limitations_future_work`.', '']
for i, (f, old, new, item) in enumerate(g['E'], 1):
    L += ['## %d. %s: `%s`' % (i, item, f), '', 'Why: %s.' % WHY[item], '', '**Old:** ' + old, '', '**New:** ' + new, '']
open(os.path.join(ROOT, r'layout_rounds\round27_paper_DRAFT\CHANGES_DRAFT.md'), 'w', encoding='utf-8').write('\n'.join(L))
print('written', len(g['E']))
