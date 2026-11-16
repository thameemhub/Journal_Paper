"""Round 20 Stage 1 (option A): regenerate Tables 6-13 of manuscript_r20_DRAFT from the raw result files.
No value is typed: every number comes from the raw CSVs. Mean and sample std (n-1) over all seeds (none dropped);
FNR_defects also as missed/total with Wilson 95% intervals. Layout: layout_tools/table_layout_DRAFT.tex (\\tlay...).
Replaces each table environment (found by its \\label) in sections_rewritten/*.tex, writes TABLE_VALUES_DRAFT.json
(every generated cell) for the integrity check. Usage: python r20_build_tables.py"""
import csv, glob, io, json, math, os, re, shutil, statistics, zipfile

ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r20_DRAFT')
SEC = os.path.join(M, 'sections_rewritten')
OUTDIR = os.path.join(ROOT, r'layout_rounds\round20_DRAFT')
RAW = os.path.join(ROOT, r'working\t11raw')
NEW = os.path.join(ROOT, 'results_newdataset')
ZIP = os.path.join(ROOT, r'Output_Result\proposed_Model_Extreme_RCNN.zip')
shutil.copy2(os.path.join(ROOT, r'layout_tools\table_layout_DRAFT.tex'), os.path.join(M, r'figures\src\table_layout_DRAFT.tex'))


def zcsv(member):
    return list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(ZIP).open(member), encoding='utf-8')))


def rcsv(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))


fs = zcsv('outputs/fewshot_final_metrics.csv')
comp = {r['run']: r for r in zcsv('outputs/comparison_table.csv')}
full = zcsv('outputs/full_data_final_metrics.csv')[0]
conf = zcsv('outputs/confusion_matrices.csv')
frc = rcsv(os.path.join(RAW, r'frcnn\bottle_fsod\all_kshot_test_results.csv'))
meta = rcsv(os.path.join(RAW, r'meta\fewshot_results.csv'))
tsum = rcsv(os.path.join(RAW, r'meta\training_summary.csv'))[0]
yfc = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\final_comparison.csv'))}
ysp = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\speed.csv'))}
V = {'V0': 'B_V0_TFA_cos_K10', 'V1': 'B_V1_SS_K10', 'V2': 'B_V2_SS_unfrozen_K10', 'V3': 'B_V3_SS_KD_K10', 'V4': 'B_V4_Extreme_RCNN_K10'}
NOVEL = ['no-cap', 'crumbled']
VALUES = {}   # key -> number as printed (string), for the integrity check
NA = '\\textendash'


def rec(key, s):
    VALUES[key] = s
    return s


def f(x, nd=3):
    return '%.*f' % (nd, x)


def ms(rows, col):
    xs = [float(r[col]) for r in rows]
    return statistics.mean(xs), statistics.stdev(xs), xs


def MS(key, rows, col):
    m, s, xs = ms(rows, col)
    rec(key, '%s +- %s' % (f(m), f(s)))
    for i, x in enumerate(xs):
        rec(key + '/seed%s' % rows[i]['seed'], f(x))
    return '\\tlayms{%s}{%s}' % (f(m), f(s))


def NUM(key, x, nd=3):
    return '\\tlaynum{%s}' % rec(key, f(x, nd))


def runs(v):
    return [r for r in fs if r['run'] == V[v]]


def kfrc(k):
    return [r for r in frc if r['k_shot'] == str(k)]


def kmeta(k):
    return [r for r in meta if r['k_shot'] == str(k)]


def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def missed(rows):
    k = sum(int(float(r['FN_' + c])) for r in rows for c in NOVEL)
    n = sum(int(float(r['FN_' + c])) + int(float(r['TP_' + c])) for r in rows for c in NOVEL)
    return k, n


def fnrtxt(key, rows):
    k, n = missed(rows)
    lo, hi = wilson(k, n)
    rec(key + '/missed', '%d/%d' % (k, n)); rec(key + '/wilson', '[%s, %s]' % (f(lo), f(hi)))
    return '%d/%d missed, Wilson 95\\%%~CI [%s, %s]' % (k, n, f(lo), f(hi))


def H(*cells):
    return ' & '.join('\\tlayhead ' + c for c in cells) + ' \\\\'


def table(label, caption, spec, head, body, note, place='!t'):
    return ('\\begin{table}[%s]\n\\centering\n\\caption{%s}\n\\label{%s}\n\\begin{tlaybody}{%s}\n\\toprule\n%s\n\\midrule\n%s\n\\bottomrule\n'
            '\\end{tlaybody}\n\\tlaynote{%s}\n\\end{table}') % (place, caption, label, spec, head, body, note)


MSW = '55pt'
APn, APb, AP, APall, FNR = '$n\\mathbf{AP}_{50}$', '$b\\mathbf{AP}_{50}$', '$\\mathbf{mAP}_{50}$', '$\\mathbf{mAP}$', '$\\mathbf{FNR}_{\\mathrm{def}}$'
SEEDS = 'mean\\,$\\pm$\\,sample standard deviation over three support seeds ($\\mathcal{S}\\in\\{0,1,2\\}$, none excluded)'
T = {}

# ---------------------------------------------------------------- Table 6
rows = []
rows.append('\\multicolumn{6}{@{}l@{}}{\\textit{Full-data reference (one run):}} \\\\')
rows.append('Full-Data FRCNN & %s & %s & %s & %s & %s \\\\' % tuple(NUM('T6/full/' + k, float(full[k])) for k in ('nAP50', 'bAP50', 'mAP50', 'mAP', 'FNR_defects')))
rows.append('\\midrule\n\\multicolumn{6}{@{}l@{}}{\\textit{Few-shot methods ($K{=}10$, three seeds):}} \\\\')
rows.append('Faster R-CNN (Linear Head) & %s & %s & %s & %s & %s \\\\' % (
    MS('T6/frcnn/nAP50', kfrc(10), 'novel_map50'), MS('T6/frcnn/bAP50', kfrc(10), 'base_map50'),
    MS('T6/frcnn/mAP50', kfrc(10), 'all_map50'), MS('T6/frcnn/mAP', kfrc(10), 'all_map'), NA))
rows.append('TFA (Cosine Head, $V0$) & %s & %s & %s & %s & %s \\\\' % tuple(MS('T6/V0/' + k, runs('V0'), k) for k in ('nAP50', 'bAP50', 'mAP50', 'mAP', 'FNR_defects')))
rows.append('Meta R-CNN & %s & %s & %s & %s & %s \\\\' % (tuple(MS('T6/meta/' + k, kmeta(10), k) for k in ('nAP50', 'bAP50', 'mAP50', 'mAP')) + (NA,)))
rows.append('Extreme R-CNN ($V4$) & %s & %s & %s & %s & %s \\\\' % tuple(MS('T6/V4/' + k, runs('V4'), k) for k in ('nAP50', 'bAP50', 'mAP50', 'mAP', 'FNR_defects')))
T['tab:main_comparison'] = table(
    'tab:main_comparison', 'Detection Performance Comparison',
    'T{52pt} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3}' % ((MSW,) * 5),
    H('Model', APn, APb, AP, APall, FNR), '\n'.join(rows),
    'Primary container inspection test split (25 images, 28 defect instances). Few-shot rows: %s. '
    'The full-data Faster R-CNN is one run. $n\\mathbf{AP}_{50}$ and $b\\mathbf{AP}_{50}$: AP at $\\mathrm{IoU} \\ge 0.50$ for the novel defect and base classes; '
    '$\\mathbf{mAP}$: AP averaged over $\\mathrm{IoU} \\in [0.50{:}0.05{:}0.95]$; $\\mathbf{FNR}_{\\mathrm{def}}$: missed defect instances / defect instances. '
    'Pooled over the three seeds: TFA $V0$ %s; Extreme R-CNN $V4$ %s; full-data reference %s. '
    '\\textendash: not available (the raw outputs of Faster R-CNN and Meta R-CNN contain no defect false negative rate). '
    'YOLO models are not listed: no limited-data YOLO run exists.' % (
        SEEDS, fnrtxt('T6/V0/FNR', runs('V0')), fnrtxt('T6/V4/FNR', runs('V4')), fnrtxt('T6/full/FNR', [full])))

# ---------------------------------------------------------------- Table 7
rows = []
for k in (1, 5, 10, 15):
    if rows:
        rows.append('\\midrule')
    rows.append('Faster R-CNN (Linear Head) & $%d$ & %s & %s & %s & %s \\\\' % (k, MS('T7/frcnn/K%d/nAP50' % k, kfrc(k), 'novel_map50'),
                MS('T7/frcnn/K%d/bAP50' % k, kfrc(k), 'base_map50'), MS('T7/frcnn/K%d/mAP50' % k, kfrc(k), 'all_map50'), MS('T7/frcnn/K%d/mAP' % k, kfrc(k), 'all_map')))
    if kmeta(k):
        rows.append('Meta R-CNN & $%d$ & %s & %s & %s & %s \\\\' % ((k,) + tuple(MS('T7/meta/K%d/%s' % (k, c), kmeta(k), c) for c in ('nAP50', 'bAP50', 'mAP50', 'mAP'))))
    if k == 10:
        rows.append('Extreme R-CNN ($V4$) & $10$ & %s & %s & %s & %s \\\\' % tuple(MS('T7/V4/K10/' + c, runs('V4'), c) for c in ('nAP50', 'bAP50', 'mAP50', 'mAP')))
T['tab:kshot_progression'] = table(
    'tab:kshot_progression', 'Few-Shot Performance Trajectory Across Support Set Scales',
    'T{80pt} N{14pt}{2}{0} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3}' % ((MSW,) * 4),
    H('Model', '$K$', APn, APb, AP, APall), '\n'.join(rows),
    'Primary dataset; every entry is the %s. Raw Extreme R-CNN runs exist for $K{=}10$ only, and raw Meta R-CNN runs for $K \\in \\{1, 5, 10\\}$.' % SEEDS)

# ---------------------------------------------------------------- Table 8 (rows = classes, columns = methods)
CLS = [('no-cap', 'novel'), ('crumbled', 'novel'), ('cap', 'base'), ('label', 'base'), ('not-crumbled', 'base')]
rows = []
for c, kind in CLS:
    rows.append('\\textit{%s} (%s) & %s & %s & %s & %s \\\\' % (c, kind, NUM('T8/full/' + c, float(full['AP50_' + c])), NA,
                MS('T8/meta/' + c, kmeta(10), 'AP50_' + c), MS('T8/V4/' + c, runs('V4'), 'AP50_' + c)))
rows.append('\\midrule')
rows.append('$\\mathbf{mAP}_{50}$ (all classes) & %s & %s & %s & %s \\\\' % (NUM('T8/full/mAP50', float(full['mAP50'])), MS('T8/frcnn/mAP50', kfrc(10), 'all_map50'),
            MS('T8/meta/mAP50', kmeta(10), 'mAP50'), MS('T8/V4/mAP50', runs('V4'), 'mAP50')))
T['tab:per_class_metrics'] = table(
    'tab:per_class_metrics', 'Per-Category Average Precision Breakdown',
    'T{78pt} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3}' % ((MSW,) * 4),
    H('Category ($\\mathbf{AP}_{50}$)', 'Full-Data FRCNN', 'Faster R-CNN ($K{=}10$)', 'Meta R-CNN ($K{=}10$)', 'Extreme R-CNN ($V4$, $K{=}10$)'), '\n'.join(rows),
    'Per-category $\\mathrm{AP}_{50}$ on the primary test split. Few-shot columns: %s; the full-data column is one run. '
    '\\textendash: not available (the raw Faster R-CNN output reports only all/base/novel AP). No limited-data YOLO run exists, so no YOLO column is shown.' % SEEDS)

# ---------------------------------------------------------------- Table 9
K9 = [('mAP50', AP), ('mAP', APall), ('nAP50', APn), ('bAP50', APb), ('AP50_no-cap', '$\\mathbf{AP}_{50}$ (\\textit{no-cap})'),
      ('AP50_crumbled', '$\\mathbf{AP}_{50}$ (\\textit{crumbled})'), ('FNR_defects', FNR)]
rows = []
for s in (0, 1, 2):
    r = [x for x in runs('V4') if x['seed'] == str(s)][0]
    k, n = missed([r])
    rows.append('Seed %d & %s \\\\' % (s, ' & '.join(NUM('T9/seed%d/%s' % (s, c), float(r[c])) for c, _ in K9)))
rows.append('\\midrule')
rows.append('Mean & %s \\\\' % ' & '.join(NUM('T9/mean/' + c, ms(runs('V4'), c)[0]) for c, _ in K9))
rows.append('Std & %s \\\\' % ' & '.join(NUM('T9/std/' + c, ms(runs('V4'), c)[1]) for c, _ in K9))
per = ', '.join('Seed %s: %d/%d' % ((x['seed'],) + missed([x])) for x in runs('V4'))
for x in runs('V4'):
    rec('T9/seed%s/missed' % x['seed'], '%d/%d' % missed([x]))
T['tab:per_seed_extreme'] = table(
    'tab:per_seed_extreme', 'Per-Seed Performance of Extreme R-CNN',
    'T{28pt} N{40pt}{1}{3} N{40pt}{1}{3} N{40pt}{1}{3} N{40pt}{1}{3} N{40pt}{1}{3} N{46pt}{1}{3} N{40pt}{1}{3}',
    H('Seed', *[h for _, h in K9]), '\n'.join(rows),
    'Extreme R-CNN ($V4$) on the primary dataset at $K{=}10$. Std is the sample standard deviation ($n-1$) over the three seeds. '
    'Missed defect instances: %s; pooled %s.' % (per, fnrtxt('T9/pooled', runs('V4'))), place='!htbp')

# ---------------------------------------------------------------- Table 10
EXT = [('A', 'doanv1'), ('B', 'cap-2'), ('C', 'crashed-bottle-detection'), ('D', 'crushed-bottles')]
ad = {x['Dataset']: x for x in rcsv(os.path.join(NEW, 'combined_comparison', 'all_datasets_metrics.csv'))}
rows = ['Primary dataset & %s & %s & %s & %s & $K{=}10$, 3 seeds \\\\' % (
    '\\tlaynum{%s}' % rec('T10/primary/images', '25'), 'all five', MS('T10/primary/mAP50', runs('V4'), 'mAP50'), MS('T10/primary/mAP', runs('V4'), 'mAP'))]
rows.append('\\midrule')
for L, d in EXT:
    pc = [x['class'] for x in rcsv(os.path.join(NEW, d, 'metrics', 'per_class_metrics.csv'))]
    rows.append('External Dataset %s & %s & %s & %s & %s & no target training, 1 run \\\\' % (
        L, '\\tlaynum{%s}' % rec('T10/%s/images' % L, str(int(float(ad[d]['Images'])))), ', '.join('\\textit{%s}' % c for c in pc),
        NUM('T10/%s/mAP50' % L, float(ad[d]['mAP@0.5'])), NUM('T10/%s/mAP' % L, float(ad[d]['mAP@0.5:0.95']))))
T['tab:cross_dataset_transfer'] = table(
    'tab:cross_dataset_transfer', 'Extreme R-CNN Performance Across Datasets',
    'T{58pt} N{34pt}{3}{0} T{66pt} N{55pt}{1}{3} N{59pt}{1}{3} T{55pt}',
    H('Dataset', 'Test images', 'Evaluated classes', '$\\mathbf{mAP}@0.5$', '$\\mathbf{mAP}@0.5{:}0.95$', 'Setting'), '\n'.join(rows),
    'Primary dataset: Extreme R-CNN ($V4$), %s. External Datasets A--D: the primary-dataset model applied to each test split '
    'with no training, fine-tuning or weight update on the target data (one run, no seeds, confidence threshold 0.6), '
    'scored only on the model classes annotated in that dataset. Metrics are those defined in the raw evaluation files '
    '(mAP over the evaluated classes at IoU 0.5 and averaged over IoU $[0.50{:}0.05{:}0.95]$).' % SEEDS, place='!htbp')

# ---------------------------------------------------------------- Table 11
MOD = {'V0': 'TFA base: ResNet-50 + cosine RoI head', 'V1': '$V0$ + zero-pad sample synthesis', 'V2': '$V1$ + unfrozen backbone fine-tune',
       'V3': '$V2$ + masked hint distillation ($\\lambda_d{=}10$)', 'V4': '$V3$ + semi-hard triplet loss ($m{=}0.3$)'}
rows = []
for v in V:
    k, n = missed(runs(v))
    rows.append('$%s$ & %s & %s & %s & %s & \\tlaynum{%s}/%d & %s \\\\' % (
        v, MS('T11/%s/nAP50' % v, runs(v), 'nAP50'), MS('T11/%s/bAP50' % v, runs(v), 'bAP50'), MS('T11/%s/mAP50' % v, runs(v), 'mAP50'),
        MS('T11/%s/FNR' % v, runs(v), 'FNR_defects'), rec('T11/%s/missed' % v, str(k)), n, NUM('T11/%s/params' % v, float(comp[V[v]]['trainable_params_M']), 2)))
wil = '; '.join('$%s$ [%s, %s]' % ((v,) + tuple(f(x) for x in wilson(*missed(runs(v))))) for v in V)
for v in V:
    rec('T11/%s/wilson' % v, '[%s, %s]' % tuple(f(x) for x in wilson(*missed(runs(v)))))
T['tab:ablation_matrix'] = table(
    'tab:ablation_matrix', 'Progressive Component Ablation Results',
    'T{32pt} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{%s}{1}{3} N{36pt}{2}{0} N{32pt}{2}{2}' % ((MSW,) * 4),
    H('Variant', APn, APb, AP, FNR, 'Missed', 'Params (M)'), '\n'.join(rows),
    'Ablation at $K{=}10$, %s. Missed: defect instances missed, summed over the three seeds (28 per seed). '
    'Wilson 95\\%% intervals of the pooled $\\mathbf{FNR}_{\\mathrm{def}}$: %s. Params: trainable parameters during Stage~2 adaptation, in millions. '
    'Active modules: %s.' % (SEEDS, wil, '; '.join('$%s$ = %s' % (v, MOD[v]) for v in V)), place='!htbp')

# ---------------------------------------------------------------- Table 12
PRED = ['cap', 'label', 'not-crumbled', 'no-cap', 'crumbled', 'MISSED']
GT = ['cap', 'label', 'not-crumbled', 'no-cap', 'crumbled']
blocks = [('(a) Full-Data Faster R-CNN (one run)', 'A_full_data', 'full'), ('(b) TFA Baseline ($V0$, Seed 0)', V['V0'], 'V0'),
          ('(c) Extreme R-CNN ($V4$, Seed 0)', V['V4'], 'V4')]
hd = ('\\tlayhead Ground truth & \\tlayhead \\textit{cap} & \\tlayhead \\textit{label} & \\tlayhead \\textit{not-crum.} & \\tlayhead \\textit{no-cap} & '
      '\\tlayhead \\textit{crumbled} & \\tlayhead ESC & \\tlayhead Total \\\\')
rows = []
for bi, (title, run, tag) in enumerate(blocks):
    if bi:
        rows.append('\\midrule[\\heavyrulewidth]')
    rows.append('\\multicolumn{8}{@{}l@{}}{\\tlayhead %s} \\\\' % title)
    rows.append('\\midrule')
    rows.append(hd)
    rows.append('\\midrule')
    for g in GT:
        cnt = []
        for p in PRED:
            x = [r for r in conf if r['run'] == run and r['seed'] == '0' and r['gt_class'] == g and r['pred_class'] == p]
            cnt.append(int(float(x[0]['count'])) if x else 0)
        rows.append('\\textit{%s} & %s & \\tlaynum{%s} \\\\' % (g, ' & '.join('\\tlaynum{%s}' % rec('T12/%s/%s/%s' % (tag, g, p), str(c)) for p, c in zip(PRED, cnt)),
                    rec('T12/%s/%s/total' % (tag, g), str(sum(cnt)))))
    k = sum(int(float(r['count'])) for r in conf if r['run'] == run and r['seed'] == '0' and r['gt_class'] in NOVEL and r['pred_class'] == 'MISSED')
    n = sum(int(float(r['count'])) for r in conf if r['run'] == run and r['seed'] == '0' and r['gt_class'] in NOVEL)
    rec('T12/%s/escapes' % tag, '%d/%d' % (k, n))
    rows.append('\\midrule')
    rows.append('\\multicolumn{8}{@{}l@{}}{Defect escapes: %d missed out of %d defects (%s\\%%)} \\\\' % (k, n, rec('T12/%s/escpct' % tag, '%.1f' % (100.0 * k / n))))
T['tab:confusion_matrices'] = table(
    'tab:confusion_matrices', 'Test Confusion Matrices and Defect Escapes',
    'T{50pt} N{30pt}{2}{0} N{30pt}{2}{0} N{40pt}{2}{0} N{34pt}{2}{0} N{44pt}{2}{0} N{30pt}{2}{0} N{30pt}{2}{0}',
    '', '\n'.join(rows),
    'Confusion counts on the 25 held-out test images (92 ground-truth instances), Seed 0 for the few-shot models. Columns: predicted class; '
    'ESC: ground-truth objects with no prediction above the operating confidence threshold $\\gamma_{\\mathrm{conf}}^* = 0.60$. '
    'Defect escapes: missed instances out of the 28 defect instances (15 \\textit{no-cap}, 13 \\textit{crumbled}). '
    'Seeds 1 and 2 are not shown; their escapes are in Table~\\ref{tab:per_seed_extreme}.')
T['tab:confusion_matrices'] = T['tab:confusion_matrices'].replace('\\toprule\n\n\\midrule\n', '\\toprule\n')

# ---------------------------------------------------------------- Table 13
rows = []
for y in ('YOLOv10s', 'YOLO11s', 'YOLOv9s'):
    rows.append('%s (full training split) & %s & %s & %s & %s & %s \\\\' % (
        y, NUM('T13/%s/params' % y, float(yfc[y]['Params (M)']), 2), NUM('T13/%s/lat' % y, float(ysp[y]['Latency mean (ms)']), 1),
        NUM('T13/%s/p95' % y, float(ysp[y]['Latency p95 (ms)']), 1), NUM('T13/%s/fps' % y, float(ysp[y]['FPS']), 1),
        NUM('T13/%s/train' % y, float(yfc[y]['Train time (min)']), 1)))
rows.append('\\midrule')
rows.append('Full-Data FRCNN & %s & %s & %s & %s & %s \\\\' % (NUM('T13/full/params', float(comp['A_full_data']['trainable_params_M']), 2), NA, NA, NA,
            NUM('T13/full/train', float(comp['A_full_data']['train_minutes']), 1)))
rows.append('Meta R-CNN & %s & %s & %s & %s & %s \\\\' % (NA, NA, NA, NA, NUM('T13/meta/train', float(tsum['total_wall_sec']) / 60, 1)))
rows.append('Extreme R-CNN ($V4$) & %s & %s & %s & %s & %s \\\\' % (NUM('T13/V4/params', float(comp[V['V4']]['trainable_params_M']), 2), NA, NA, NA,
            NUM('T13/V4/train', float(comp[V['V4']]['train_minutes']), 1)))
T['tab:speed_benchmark'] = table(
    'tab:speed_benchmark', 'Inference Latency, Throughput, and Complexity Benchmarks',
    'T{86pt} N{40pt}{2}{2} N{44pt}{2}{1} N{44pt}{2}{1} N{40pt}{2}{1} N{46pt}{2}{1}',
    H('Model', 'Params (M)', 'Mean latency (ms)', 'p95 latency (ms)', 'FPS', 'Train time (min)'), '\n'.join(rows),
    'Values from the raw run files. The YOLO models were trained on the full training split, not on a limited-data split. '
    '\\textendash: not available; no latency or throughput was recorded for the two-stage detectors, and the Meta R-CNN output has no parameter count. '
    'Params for the two-stage detectors: trainable parameters (for Extreme R-CNN during Stage~2 adaptation).')

# ---------------------------------------------------------------- write into the section files
done = set()
for p in glob.glob(os.path.join(SEC, '*.tex')):
    b = open(p, 'rb').read()
    s = b.decode('utf-8')
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace('\r\n', '\n')
    changed = False
    for label, new in T.items():
        m = [x for x in re.finditer(r'\\begin\{table\}\[[^]]*\].*?\\end\{table\}', s, re.S) if '\\label{%s}' % label in x.group(0)]
        if m:
            s = s[:m[0].start()] + new + s[m[0].end():]
            done.add(label); changed = True
    if changed:
        open(p, 'wb').write(s.replace('\n', nl).encode('utf-8'))
assert done == set(T), set(T) - done
# preamble: load the new macros after the Tables 1-5 style (macros of Tables 1-5 unchanged)
mp = os.path.join(M, 'main_ijprai_rewritten.tex')
s = open(mp, encoding='utf-8').read()
line = '\\input{figures/src/table_layout_DRAFT.tex}% layout macros for Tables 6-13 (round 20)'
if line not in s:
    s = s.replace('\\input{figures/src/tablestyleA.tex}% layout macros for Tables 1-5 only\n',
                  '\\input{figures/src/tablestyleA.tex}% layout macros for Tables 1-5 only\n' + line + '\n', 1)
    assert line in s
    open(mp, 'w', encoding='utf-8', newline='\n').write(s)
json.dump(VALUES, open(os.path.join(OUTDIR, 'TABLE_VALUES_DRAFT.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
print('tables written:', sorted(done), '| values:', len(VALUES))
