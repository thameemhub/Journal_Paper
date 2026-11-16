"""Round 21 item 1: redraw Fig. 12 (K-shot nAP50) and Fig. 13 (defect FNR by ablation variant) in manuscript_r21_DRAFT
from the round-20 values generated from the raw files (layout_rounds/round20_DRAFT/TABLE_VALUES_DRAFT.json).
Same file names and sizes as before, so the LaTeX is unchanged. Writes the plotted values to round21_DRAFT/FIG_VALUES_DRAFT.csv."""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = r'C:\Journal_Paper'
FIG = os.path.join(ROOT, r'manuscript_r21_DRAFT\figures')
OUT = os.path.join(ROOT, r'layout_rounds\round21_DRAFT')
os.makedirs(OUT, exist_ok=True)
V = json.load(open(os.path.join(ROOT, r'layout_rounds\round20_DRAFT\TABLE_VALUES_DRAFT.json'), encoding='utf-8'))
ms = lambda k: tuple(float(x) for x in V[k].split(' +- '))
rows = ['figure,series,x,mean,std,source_key']
plt.rcParams.update({'font.family': 'serif', 'font.size': 10, 'axes.labelsize': 11, 'xtick.labelsize': 9,
                     'ytick.labelsize': 9, 'legend.fontsize': 8.5})

# ---- Fig. 12: nAP50 vs K
fig, ax = plt.subplots(figsize=(6, 4), dpi=300)
for name, key, ks, fmt, col in (('Faster R-CNN (TFA protocol)', 'frcnn', [1, 5, 10, 15], '-o', '#1f77b4'),
                                ('Meta R-CNN (episodic)', 'meta', [1, 5, 10], '-s', '#ff7f0e')):
    m, s = zip(*[ms('T7/%s/K%d/nAP50' % (key, k)) for k in ks])
    ax.errorbar(ks, m, yerr=s, fmt=fmt, color=col, label=name, capsize=4, linewidth=1.5, markersize=5)
    rows += ['12,%s,%d,%.3f,%.3f,T7/%s/K%d/nAP50' % (key, k, a, b, key, k) for k, a, b in zip(ks, m, s)]
m, s = ms('T7/V4/K10/nAP50')
ax.errorbar([10], [m], yerr=[s], fmt='^', color='#d62728', label='Extreme R-CNN (K=10 only)', capsize=5, markersize=8, zorder=5)
rows.append('12,V4,10,%.3f,%.3f,T7/V4/K10/nAP50' % (m, s))
full = float(V['T6/full/nAP50'])
ax.axhline(full, color='black', linestyle='--', linewidth=1.2, label='Full-data Faster R-CNN (%.3f, 1 run)' % full)
rows.append('12,full,-,%.3f,,T6/full/nAP50' % full)
ax.set_xlabel('Support set size per class (K-shot)')
ax.set_ylabel(r'Novel-class $\mathrm{AP}_{50}$ ($n\mathrm{AP}_{50}$)')
ax.set_xticks([1, 5, 10, 15]); ax.set_ylim([0.0, 1.05])
ax.grid(True, linestyle=':', alpha=0.6); ax.legend(loc='lower right', frameon=True)
ax.text(0.01, 0.01, 'mean $\\pm$ sample std over 3 seeds', transform=ax.transAxes, fontsize=8, va='bottom')
plt.tight_layout(); plt.savefig(os.path.join(FIG, 'fsod_kshot_benchmark.png'), dpi=300); plt.close()

# ---- Fig. 13: defect FNR by variant
fig, ax = plt.subplots(figsize=(6, 4), dpi=300)
names = ['TFA base\n(V0)', 'Synthesis\n(V1)', 'Unfrozen\n(V2)', 'Distill\n(V3)', 'Extreme R-CNN\n(V4)']
vs = ['V0', 'V1', 'V2', 'V3', 'V4']
m, s = zip(*[ms('T11/%s/FNR' % v) for v in vs])
m100, s100 = [x * 100 for x in m], [x * 100 for x in s]
bars = ax.bar(names, m100, yerr=s100, capsize=5, color=['#aec7e8', '#c5b0d5', '#ffbb78', '#98df8a', '#d62728'],
              edgecolor='black', linewidth=0.8, width=0.55)
for b_, v, a, sd in zip(bars, vs, m100, s100):
    ax.text(b_.get_x() + b_.get_width() / 2, a + sd + 0.8, '%.1f%%\n(%s/84)' % (a, V['T11/%s/missed' % v]),
            ha='center', va='bottom', fontsize=8.5)
    rows.append('13,%s,-,%.3f,%.3f,T11/%s/FNR (missed %s/84)' % (v, a / 100, sd / 100, v, V['T11/%s/missed' % v]))
ax.set_ylabel('Defect-level false negative rate (%)')
ax.set_ylim([0, 30]); ax.grid(True, axis='y', linestyle=':', alpha=0.6)
plt.tight_layout(); plt.savefig(os.path.join(FIG, 'fnr_ablation_comparison.png'), dpi=300); plt.close()

open(os.path.join(OUT, 'FIG_VALUES_DRAFT.csv'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
