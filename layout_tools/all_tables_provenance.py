"""Provenance check for ALL tables (report only, no manuscript edits).
Reads every table cell from manuscript_r17_DRAFT/sections_rewritten and the raw result files
(Output_Result/*.zip extracted in working/t11raw, results_newdataset/), compares them, and writes
ALL_TABLES_PROVENANCE_DRAFT.md (path = argv[1]) plus a machine-readable CSV next to it.
Statistics: mean and sample std (n-1) over all seeds present; no seed dropped."""
import csv, glob, io, json, math, os, re, statistics, sys, zipfile

ROOT = r'C:\Journal_Paper'
RAW = os.path.join(ROOT, r'working\t11raw')
SEC = os.path.join(ROOT, r'manuscript_r17_DRAFT\sections_rewritten')
NEW = os.path.join(ROOT, 'results_newdataset')
OUT = sys.argv[1]
ZIP = os.path.join(ROOT, r'Output_Result\proposed_Model_Extreme_RCNN.zip')


def zcsv(member):
    z = zipfile.ZipFile(ZIP)
    return list(csv.DictReader(io.TextIOWrapper(z.open(member), encoding='utf-8')))


def rcsv(path):
    return list(csv.DictReader(open(path, encoding='utf-8')))


def ms(xs):
    xs = [float(x) for x in xs]
    return statistics.mean(xs), (statistics.stdev(xs) if len(xs) > 1 else float('nan')), xs


# ---------------------------------------------------------------- table cells from the source
def table_rows(label):
    for f in glob.glob(os.path.join(SEC, '*.tex')):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', s, re.S):
            t = m.group(0)
            if '\\label{%s}' % label in t:
                body = t[t.find('\\midrule'):t.find('\\bottomrule')]
                rows, parts, depth, cur, i = [], [], 0, '', 0
                while i < len(body):          # split on \\ only outside braces (\shortstack{a\\b})
                    ch = body[i]
                    if ch == '{': depth += 1
                    elif ch == '}': depth -= 1
                    if depth == 0 and body.startswith('\\\\', i):
                        parts.append(cur); cur = ''; i += 2; continue
                    cur += ch; i += 1
                parts.append(cur)
                for line in parts:
                    line = re.sub(r'\\(midrule|cline\{[^}]*\})(\[[^]]*\])?', '', line).strip()
                    if '&' in line:
                        rows.append([c.strip() for c in line.split('&')])
                return rows, os.path.basename(f)
    raise KeyError(label)


def cell(c):
    """'\\numstd{0.842}{0.021}' -> (0.842, 0.021); '0.952' -> (0.952, None); '$14.3\\,\\mathrm{ms}$' -> (14.3, None)"""
    m = re.search(r'numstd\{([\d.]+)\}\{([\d.]+)\}', c)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = re.search(r'(\d[\d,]*\.?\d*)', c.replace('{,}', ''))
    return (float(m.group(1).replace(',', '')), None) if m else (None, None)


def find_row(rows, key, col0=0):
    for r in rows:
        if key in r[col0]:
            return r
    raise KeyError(key)


RESULTS = []   # (table, row, column, table_value, raw_value, raw_source, status, note)


def cmp(table, row, col, tab, raw, src, nd=3, note='', tol=None):
    """tab = (mean, std|None); raw = (mean, std|None) or None (not available)."""
    def fmt(v):
        if v is None or v[0] is None:
            return '-'
        return ('%.*f' % (nd, v[0])) + ('' if v[1] is None or (isinstance(v[1], float) and math.isnan(v[1])) else ' ± %.*f' % (nd, v[1]))
    if raw is None:
        st = 'NOT AVAILABLE'
    else:
        t = tol if tol is not None else 0.5 * 10 ** -nd + 1e-9
        ok = abs(round(raw[0], nd) - tab[0]) <= t
        if tab[1] is not None and raw[1] is not None and not math.isnan(raw[1]):
            ok = ok and abs(round(raw[1], nd) - tab[1]) <= t
        st = 'match' if ok else 'NO'
    RESULTS.append((table, row, col, fmt(tab), fmt(raw) if raw else 'NOT AVAILABLE', src, st, note))


# ---------------------------------------------------------------- raw data
FS = 'outputs/fewshot_final_metrics.csv'
fs = zcsv(FS)
comp = {r['run']: r for r in zcsv('outputs/comparison_table.csv')}
full = zcsv('outputs/full_data_final_metrics.csv')[0]
pcm = zcsv('outputs/per_class_metrics.csv')
conf = zcsv('outputs/confusion_matrices.csv')
counts = {r['']: r for r in zcsv('outputs/dataset_class_counts.csv')}
boxes = {r['cls']: r for r in zcsv('outputs/box_size_stats.csv')}
V = {'V0': 'B_V0_TFA_cos_K10', 'V1': 'B_V1_SS_K10', 'V2': 'B_V2_SS_unfrozen_K10', 'V3': 'B_V3_SS_KD_K10', 'V4': 'B_V4_Extreme_RCNN_K10'}


def fsv(var, key):
    m, s, xs = ms([r[key] for r in fs if r['run'] == V[var]])
    return (m, s)


def fseed(var, seed, key):
    return float([r for r in fs if r['run'] == V[var] and r['seed'] == str(seed)][0][key])


frc = rcsv(os.path.join(RAW, r'frcnn\bottle_fsod\all_kshot_test_results.csv'))
FRC_SRC = 'faster_RCNN.zip: bottle_fsod/all_kshot_test_results.csv'


def frcv(k, key):
    m, s, _ = ms([r[key] for r in frc if r['k_shot'] == str(k)])
    return (m, s)


meta = rcsv(os.path.join(RAW, r'meta\fewshot_results.csv'))
META_SRC = 'meta-RCNN.zip: fewshot_results.csv'


def metav(k, key):
    m, s, _ = ms([r[key] for r in meta if r['k_shot'] == str(k)])
    return (m, s)


yfc = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\final_comparison.csv'))}
ypc = {r['class']: r for r in rcsv(os.path.join(RAW, r'yolo\per_class_ap50.csv'))}
ysp = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\speed.csv'))}
ylq = rcsv(os.path.join(RAW, r'yolo\line_quality.csv'))
Y_SRC = 'yolo_models_comparison.zip: '
NOVEL, BASE = ['no-cap', 'crumbled'], ['cap', 'label', 'not-crumbled']

# ================================================================ Table 2
rows, f2 = table_rows('tab:dataset_counts')
SRC = 'proposed zip: outputs/dataset_class_counts.csv'
for c in BASE + NOVEL:
    r = find_row(rows, '{%s}' % c)
    for j, k in ((2, 'train'), (3, 'valid'), (4, 'test')):
        cmp('T2', c, k, cell(r[j]), (float(counts[c][k]), None), SRC, nd=0)
    cmp('T2', c, 'total', cell(r[5]), (sum(float(counts[c][k]) for k in ('train', 'valid', 'test')), None), SRC + ' (sum)', nd=0)
r = find_row(rows, 'Total Images')
for j, k in ((2, 'train'), (3, 'valid'), (4, 'test')):
    cmp('T2', 'images', k, cell(r[j]), (float(counts['IMAGES'][k]), None), SRC, nd=0)

# ================================================================ Table 3
rows, _ = table_rows('tab:box_scale_stats')
SRC = 'proposed zip: outputs/box_size_stats.csv'
for c in BASE + NOVEL:
    r = find_row(rows, '{%s}' % c)
    b = boxes[c]
    cmp('T3', c, 'boxes', cell(r[2]), (float(b['n_boxes']), None), SRC, nd=0)
    cmp('T3', c, 'median w', cell(r[3]), (float(b['median_w_px']), None), SRC, nd=1)
    cmp('T3', c, 'median h', cell(r[4]), (float(b['median_h_px']), None), SRC, nd=1)
    cmp('T3', c, 'rel. area %', cell(r[5]), (100 * float(b['median_rel_size']), None), SRC, nd=1)
    cmp('T3', c, 'small %', cell(r[6]), (float(b['pct_small_lt32px']), None), SRC, nd=1)

# ================================================================ Table 6
rows, _ = table_rows('tab:main_comparison')
CT = 'proposed zip: outputs/comparison_table.csv'
r = find_row(rows, 'Full-Data FRCNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'Full-Data FRCNN', k, cell(r[j]), (float(full[k]), None), 'proposed zip: outputs/full_data_final_metrics.csv')
for y in ('YOLOv9s', 'YOLOv10s', 'YOLO11s'):
    r = [x for x in rows if x[0] == y][0]
    nap = statistics.mean(float(ypc[c][y]) for c in NOVEL)
    bap = statistics.mean(float(ypc[c][y]) for c in BASE)
    cmp('T6', y, 'nAP50', cell(r[2]), (nap, None), Y_SRC + 'per_class_ap50.csv (mean no-cap, crumbled)')
    cmp('T6', y, 'bAP50', cell(r[3]), (bap, None), Y_SRC + 'per_class_ap50.csv (mean cap, label, not-crumbled)')
    cmp('T6', y, 'mAP50', cell(r[4]), (float(yfc[y]['mAP50']), None), Y_SRC + 'final_comparison.csv')
    cmp('T6', y, 'mAP', cell(r[5]), (float(yfc[y]['mAP50-95']), None), Y_SRC + 'final_comparison.csv')
    lq = [l for l in ylq if l['model'] == y]
    fnr = sorted(set(float(l['FNR (missed defects)']) for l in lq))
    cmp('T6', y, 'FNR_def', cell(r[6]), (max(fnr), None), Y_SRC + 'line_quality.csv',
        note='image-level FNR, all thresholds 0.1-0.7: %s (max shown)' % ', '.join('%.2f' % x for x in fnr))
r = find_row(rows, 'Faster R-CNN (Linear Head)')
for j, k in ((2, 'novel_map50'), (3, 'base_map50'), (4, 'all_map50'), (5, 'all_map')):
    cmp('T6', 'Faster R-CNN K=10', k, cell(r[j]), frcv(10, k), FRC_SRC)
cmp('T6', 'Faster R-CNN K=10', 'FNR_def', cell(r[6]), None, FRC_SRC, note='no FNR in the raw output')
r = find_row(rows, 'TFA (Cosine')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'TFA V0', k, cell(r[j]), fsv('V0', k), 'proposed zip: ' + FS)
r = find_row(rows, 'Meta R-CNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
    cmp('T6', 'Meta R-CNN K=10', k, cell(r[j]), metav(10, k), META_SRC)
cmp('T6', 'Meta R-CNN K=10', 'FNR_def', cell(r[6]), None, META_SRC, note='no FNR in the raw output')
r = find_row(rows, 'Extreme R-CNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'Extreme R-CNN V4', k, cell(r[j]), fsv('V4', k), 'proposed zip: ' + FS)

# ================================================================ Table 7
rows, _ = table_rows('tab:kshot_progression')
for r in rows:
    k = int(cell(r[1])[0])
    if 'Faster' in r[0]:
        for j, key in ((2, 'novel_map50'), (3, 'base_map50'), (4, 'all_map50'), (5, 'all_map')):
            cmp('T7', 'Faster R-CNN K=%d' % k, key, cell(r[j]), frcv(k, key), FRC_SRC)
    elif 'Meta' in r[0]:
        for j, key in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
            cmp('T7', 'Meta R-CNN K=%d' % k, key, cell(r[j]), metav(k, key), META_SRC)
    else:
        for j, key in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
            cmp('T7', 'Extreme R-CNN K=%d' % k, key, cell(r[j]), fsv('V4', key), 'proposed zip: ' + FS)

# ================================================================ Table 8
rows, _ = table_rows('tab:per_class_metrics')
CLS = ['no-cap', 'crumbled', 'cap', 'label', 'not-crumbled']
r = find_row(rows, 'Full-Data FRCNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Full-Data FRCNN', c, cell(r[j]), (float(full['AP50_' + c]), None), 'proposed zip: outputs/full_data_final_metrics.csv')
cmp('T8', 'Full-Data FRCNN', 'mAP50', cell(r[6]), (float(full['mAP50']), None), 'proposed zip: outputs/full_data_final_metrics.csv')
r = find_row(rows, 'YOLO11s')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'YOLO11s', c, cell(r[j]), (float(ypc[c]['YOLO11s']), None), Y_SRC + 'per_class_ap50.csv')
cmp('T8', 'YOLO11s', 'mAP50', cell(r[6]), (float(yfc['YOLO11s']['mAP50']), None), Y_SRC + 'final_comparison.csv')
r = find_row(rows, 'Faster R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Faster R-CNN K=10', c, cell(r[j]), None, 'faster_RCNN.zip: test_metrics_k10_seed*.json', note='raw JSON has only all/base/novel, no per-class AP')
cmp('T8', 'Faster R-CNN K=10', 'mAP50', cell(r[6]), frcv(10, 'all_map50'), FRC_SRC)
r = find_row(rows, 'Meta R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Meta R-CNN K=10', c, cell(r[j]), metav(10, 'AP50_' + c), META_SRC)
cmp('T8', 'Meta R-CNN K=10', 'mAP50', cell(r[6]), metav(10, 'mAP50'), META_SRC)
r = find_row(rows, 'Extreme R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Extreme R-CNN V4', c, cell(r[j]), fsv('V4', 'AP50_' + c), 'proposed zip: ' + FS)
cmp('T8', 'Extreme R-CNN V4', 'mAP50', cell(r[6]), fsv('V4', 'mAP50'), 'proposed zip: ' + FS)

# ================================================================ Table 9
rows, _ = table_rows('tab:per_seed_extreme')
K9 = ['mAP50', 'mAP', 'nAP50', 'bAP50', 'AP50_no-cap', 'AP50_crumbled', 'FNR_defects']
for s in (0, 1, 2):
    r = find_row(rows, 'Seed %d' % s)
    for j, k in enumerate(K9, 1):
        cmp('T9', 'V4 seed %d' % s, k, cell(r[j]), (fseed('V4', s, k), None), 'proposed zip: ' + FS)
rm, rs = find_row(rows, 'Mean'), find_row(rows, 'Std')
for j, k in enumerate(K9, 1):
    m, sd = fsv('V4', k)
    cmp('T9', 'V4 mean', k, cell(rm[j]), (m, None), 'proposed zip: ' + FS)
    cmp('T9', 'V4 std', k, cell(rs[j]), (sd, None), 'proposed zip: ' + FS)

# ================================================================ Table 10
rows, _ = table_rows('tab:cross_dataset_transfer')
r = find_row(rows, 'Primary')
for j, k in ((1, 'nAP50'), (2, 'nAP'), (3, 'bAP50')):
    cmp('T10', 'Primary V4', k, cell(r[j]), fsv('V4', k), 'proposed zip: ' + FS)
EXT = {'A': 'doanv1', 'B': 'cap-2', 'C': 'crashed-bottle-detection', 'D': 'crushed-bottles'}
NOVEL_EXT = {'doanv1': ['no-cap'], 'cap-2': ['no-cap'], 'crashed-bottle-detection': ['crumbled'], 'crushed-bottles': ['crumbled']}
BASE_EXT = {'doanv1': ['cap'], 'cap-2': ['cap'], 'crashed-bottle-detection': ['not-crumbled'], 'crushed-bottles': []}
ext_n50, ext_n, ext_b50 = [], [], []
for L, d in EXT.items():
    r = find_row(rows, 'Dataset %s' % L)
    pc = {x['class']: x for x in rcsv(os.path.join(NEW, d, 'metrics', 'per_class_metrics.csv'))}
    src = 'results_newdataset/%s/metrics/per_class_metrics.csv (zero-shot, K=0)' % d
    n50 = statistics.mean(float(pc[c]['AP50']) for c in NOVEL_EXT[d])
    n = statistics.mean(float(pc[c]['AP']) for c in NOVEL_EXT[d])
    ext_n50.append(n50); ext_n.append(n)
    cmp('T10', 'External %s (%s)' % (L, d), 'nAP50', cell(r[1]), (n50, None), src, note='raw run is zero-shot (K=0), table says K=10 target adaptation')
    cmp('T10', 'External %s (%s)' % (L, d), 'nAP', cell(r[2]), (n, None), src)
    if BASE_EXT[d]:
        b = statistics.mean(float(pc[c]['AP50']) for c in BASE_EXT[d]); ext_b50.append(b)
        cmp('T10', 'External %s (%s)' % (L, d), 'bAP50', cell(r[3]), (b, None), src)
    else:
        cmp('T10', 'External %s (%s)' % (L, d), 'bAP50', cell(r[3]), None, src, note='dataset has no base class, so bAP50 cannot exist')
r = find_row(rows, 'Benchmark Mean')
cmp('T10', 'External mean', 'nAP50', cell(r[1]), (statistics.mean(ext_n50), None), 'mean of the four rows above')
cmp('T10', 'External mean', 'nAP', cell(r[2]), (statistics.mean(ext_n), None), 'mean of the four rows above')
cmp('T10', 'External mean', 'bAP50', cell(r[3]), (statistics.mean(ext_b50), None), 'mean of the three rows with a base class')

# ================================================================ Table 11
rows, _ = table_rows('tab:ablation_matrix')
for v in V:
    r = find_row(rows, '$%s$' % v)
    for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'FNR_defects')):
        cmp('T11', v, k, cell(r[j]), fsv(v, k), 'proposed zip: ' + FS)
    cmp('T11', v, 'Params (M)', cell(r[6]), (float(comp[V[v]]['trainable_params_M']), None), CT, nd=2)

# ================================================================ Table 12
rows, _ = table_rows('tab:confusion_matrices')
PRED = ['cap', 'label', 'not-crumbled', 'no-cap', 'crumbled', 'MISSED']
blocks = {'(a) full data': 'A_full_data', '(b) V0 seed 0': V['V0'], '(c) V4 seed 0': V['V4']}
gt_rows = [r for r in rows if r[0].startswith('\\textit{')]
for bi, (bname, run) in enumerate(blocks.items()):
    for gi, gt in enumerate(BASE + NOVEL):
        r = gt_rows[bi * 5 + gi]
        for j, p in enumerate(PRED, 1):
            raw = [x for x in conf if x['run'] == run and x['seed'] == '0' and x['gt_class'] == gt and x['pred_class'] == p]
            cmp('T12', '%s gt=%s' % (bname, gt), 'pred=' + (p if p != 'MISSED' else 'ESC'), cell(r[j]),
                (float(raw[0]['count']), None) if raw else None, 'proposed zip: outputs/confusion_matrices.csv', nd=0)
    miss = sum(float(x['count']) for x in conf if x['run'] == run and x['seed'] == '0' and x['gt_class'] in NOVEL and x['pred_class'] == 'MISSED')
    RESULTS.append(('T12', bname, 'defect escapes (text line)', 'see table', '%d of 28' % miss, 'confusion_matrices.csv', 'info', ''))

# ================================================================ Table 13
rows, _ = table_rows('tab:speed_benchmark')
for y in ('YOLOv10s', 'YOLO11s', 'YOLOv9s'):
    r = find_row(rows, y)
    cmp('T13', y, 'params M', cell(r[1]), (float(yfc[y]['Params (M)']), None), Y_SRC + 'final_comparison.csv', nd=2)
    cmp('T13', y, 'mean lat ms', cell(r[2]), (float(ysp[y]['Latency mean (ms)']), None), Y_SRC + 'speed.csv', nd=1)
    cmp('T13', y, 'p95 lat ms', cell(r[3]), (float(ysp[y]['Latency p95 (ms)']), None), Y_SRC + 'speed.csv', nd=1)
    cmp('T13', y, 'FPS', cell(r[4]), (float(ysp[y]['FPS']), None), Y_SRC + 'speed.csv', nd=1)
    cmp('T13', y, 'train min', cell(r[5]), (float(yfc[y]['Train time (min)']), None), Y_SRC + 'final_comparison.csv', nd=1)
tsum = rcsv(os.path.join(RAW, r'meta\training_summary.csv'))[0]
for name, key, par, tmin, psrc in (('Full-Data FRCNN', 'Full-Data', float(comp['A_full_data']['trainable_params_M']), float(comp['A_full_data']['train_minutes']), CT),
                                   ('Meta R-CNN', 'Meta R-CNN', None, float(tsum['total_wall_sec']) / 60, META_SRC.replace('fewshot_results', 'training_summary')),
                                   ('Extreme R-CNN', 'Extreme', float(comp[V['V4']]['trainable_params_M']), float(comp[V['V4']]['train_minutes']), CT)):
    r = find_row(rows, key)
    cmp('T13', name, 'params M', cell(r[1]), (par, None) if par is not None else None, psrc, nd=2,
        note='' if par is not None else 'no parameter count in the Meta R-CNN output')
    for j, k in ((2, 'mean lat ms'), (3, 'p95 lat ms'), (4, 'FPS')):
        cmp('T13', name, k, cell(r[j]), None, '-', nd=1, note='no latency/FPS measurement in any raw output')
    cmp('T13', name, 'train min', cell(r[5]), (tmin, None), psrc, nd=1)

# ================================================================ Table 5 (image counts only)
rows, _ = table_rows('tab:cross_dataset_specs')
ad = {x['Dataset']: x for x in rcsv(os.path.join(NEW, 'combined_comparison', 'all_datasets_metrics.csv'))}
for L, d in EXT.items():
    r = find_row(rows, 'External %s' % L)
    cmp('T5', 'External %s (%s)' % (L, d), 'test images', cell(r[4]), (float(ad[d]['Images']), None),
        'results_newdataset/combined_comparison/all_datasets_metrics.csv', nd=0)

# ---------------------------------------------------------------- write
with open(os.path.splitext(OUT)[0] + '.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['table', 'row', 'column', 'table_value', 'raw_value', 'raw_source', 'status', 'note']); w.writerows(RESULTS)

from collections import Counter, OrderedDict
per = OrderedDict()
for t in RESULTS:
    per.setdefault(t[0], Counter())[t[6]] += 1
L = ['# All-tables provenance (report only, DRAFT 2026-11-16)', '',
     'Built by `layout_tools/all_tables_provenance.py`. Table cells are read from `manuscript_r17_DRAFT/sections_rewritten`; raw values from the result zips in `Output_Result/` (extracted to `working/t11raw/`) and `results_newdataset/`. Mean and sample std (n-1) over all seeds present; no seed dropped. "match" = equal after rounding to the table\'s decimals. Full cell list: `ALL_TABLES_PROVENANCE_DRAFT.csv`.',
     'Tables 1 (layer configuration) and 4 (literature survey) contain no experimental results and are not checked. Table 5 is checked for its image counts only.', '',
     '## Count per table', '', '| Table | cells checked | match | differ (NO) | NOT AVAILABLE |', '|---|---|---|---|---|']
for t, c in per.items():
    L.append('| %s | %d | %d | %d | %d |' % (t, sum(v for k, v in c.items() if k != 'info'), c['match'], c['NO'], c['NOT AVAILABLE']))
for t in per:
    L += ['', '## %s' % t, '', '| Row | Column | Table now | Raw | Status | Raw source | Note |', '|---|---|---|---|---|---|---|']
    for x in RESULTS:
        if x[0] == t:
            st = '**NO**' if x[6] == 'NO' else x[6]
            L.append('| %s | %s | %s | %s | %s | %s | %s |' % (x[1], x[2], x[3], x[4], st, x[5], x[7]))
open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L[:20]))
