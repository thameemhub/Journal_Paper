"""Round 22: redraw Figs. 12, 13 and 14 at their printed size so that all text prints at 7-9 pt.
Data unchanged: values from layout_rounds/round20_DRAFT/TABLE_VALUES_DRAFT.json (generated from the raw files).
Printed widths: Fig. 12 and 13 at 0.8\\linewidth (288 pt = 4.0 in); Fig. 14 panels at 0.48\\textwidth (172.8 pt = 2.4 in)."""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = r'C:\Journal_Paper'
FIG = os.path.join(ROOT, r'manuscript_r22_DRAFT\figures')
V = json.load(open(os.path.join(ROOT, r'layout_rounds\round20_DRAFT\TABLE_VALUES_DRAFT.json'), encoding='utf-8'))
ms = lambda k: tuple(float(x) for x in V[k].split(' +- '))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['DejaVu Serif'], 'font.size': 8, 'axes.labelsize': 8.5,
                     'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5, 'legend.fontsize': 7, 'axes.linewidth': 0.6,
                     'lines.linewidth': 1.1, 'mathtext.fontset': 'dejavuserif'})
W = 4.0

# ---- Fig. 12
fig, ax = plt.subplots(figsize=(W, 2.75))
for name, key, ks, fmt, col in (('Faster R-CNN (TFA protocol)', 'frcnn', [1, 5, 10, 15], '-o', '#1f77b4'),
                                ('Meta R-CNN (episodic)', 'meta', [1, 5, 10], '-s', '#ff7f0e')):
    m, s = zip(*[ms('T7/%s/K%d/nAP50' % (key, k)) for k in ks])
    ax.errorbar(ks, m, yerr=s, fmt=fmt, color=col, label=name, capsize=2.5, markersize=3.5, elinewidth=0.8)
m, s = ms('T7/V4/K10/nAP50')
ax.errorbar([10.35], [m], yerr=[s], fmt='^', color='#d62728', label='Extreme R-CNN (K=10 only)', capsize=2.5,
            markersize=5, elinewidth=0.8, zorder=5)
full = float(V['T6/full/nAP50'])
ax.axhline(full, color='black', linestyle='--', linewidth=0.9, label='Full-data Faster R-CNN (%.3f, 1 run)' % full)
ax.set_xlabel('Support set size per class (K-shot)')
ax.set_ylabel(r'$n\mathrm{AP}_{50}$')
ax.set_xticks([1, 5, 10, 15]); ax.set_ylim([0.0, 1.05])
ax.grid(True, linestyle=':', linewidth=0.5, alpha=0.6)
ax.legend(loc='lower right', frameon=True, title=r'mean $\pm$ sample std, 3 seeds', title_fontsize=7)
fig.tight_layout(pad=0.3); fig.savefig(os.path.join(FIG, 'fsod_kshot_benchmark.png'), dpi=400); plt.close(fig)

# ---- Fig. 13
fig, ax = plt.subplots(figsize=(W, 2.6))
names = ['TFA base\n(V0)', 'Synthesis\n(V1)', 'Unfrozen\n(V2)', 'Distill\n(V3)', 'Extreme\nR-CNN (V4)']
vs = ['V0', 'V1', 'V2', 'V3', 'V4']
m, s = zip(*[ms('T11/%s/FNR' % v) for v in vs])
m100, s100 = [x * 100 for x in m], [x * 100 for x in s]
bars = ax.bar(names, m100, yerr=s100, capsize=3, color=['#aec7e8', '#c5b0d5', '#ffbb78', '#98df8a', '#d62728'],
              edgecolor='black', linewidth=0.6, width=0.55, error_kw={'elinewidth': 0.8})
for b_, v, a, sd in zip(bars, vs, m100, s100):
    ax.text(b_.get_x() + b_.get_width() / 2, a + sd + 0.6, '%.1f%%\n(%s/84)' % (a, V['T11/%s/missed' % v]),
            ha='center', va='bottom', fontsize=7)
ax.set_ylabel('Defect FNR (%)')
ax.set_ylim([0, 30]); ax.grid(True, axis='y', linestyle=':', linewidth=0.5, alpha=0.6)
fig.tight_layout(pad=0.3); fig.savefig(os.path.join(FIG, 'fnr_ablation_comparison.png'), dpi=400); plt.close(fig)

# ---- Fig. 14 panels (instance counts, same layout as the raw plots: rows = ground truth, last column = MISSED)
CL = ['cap', 'label', 'not-crumbled', 'no-cap', 'crumbled']
COLS = CL + ['MISSED']
for tag, fn in (('V4', 'ext_confusion_B_V4_Extreme_RCNN_K10.png'), ('full', 'ext_confusion_A_full_data.png')):
    M = np.array([[int(V['T12/%s/%s/%s' % (tag, g, p)]) for p in COLS] for g in CL])
    fig, ax = plt.subplots(figsize=(2.4, 2.3))
    ax.imshow(M, cmap='Blues', vmin=0, vmax=M.max())
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            ax.text(j, i, str(M[i, j]), ha='center', va='center', fontsize=7,
                    color='white' if M[i, j] > 0.6 * M.max() else 'black')
    ax.set_xticks(range(len(COLS))); ax.set_xticklabels(COLS, rotation=45, ha='right', fontsize=7)
    ax.set_yticks(range(len(CL))); ax.set_yticklabels(CL, fontsize=7)
    ax.set_xlabel('predicted', fontsize=7.5); ax.set_ylabel('ground truth', fontsize=7.5)
    fig.tight_layout(pad=0.2); fig.savefig(os.path.join(FIG, fn), dpi=400); plt.close(fig)
    print(fn, M.tolist())
print('done')
