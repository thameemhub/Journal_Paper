"""TABLE_PROVENANCE (report only, no manuscript edit). For every result cell of Tables 2, 3, 5-13:
old value in the paper, raw file, the exact raw cells (row filter + column), per-seed values,
mean and sample std (n-1) over ALL seeds present (none dropped), status; Wilson 95% intervals for FNR_defects.
Paper cells are read from manuscript_r19_DRAFT/sections_rewritten (Tables 6-13 byte-identical to r17).
Usage: python table_provenance_cells.py <out.md>   (writes <out>.csv next to it)"""
import csv, glob, io, math, os, re, statistics, sys, zipfile
from collections import Counter, OrderedDict

ROOT = r'C:\Journal_Paper'
RAW = os.path.join(ROOT, r'working\t11raw')
SEC = os.path.join(ROOT, r'manuscript_r19_DRAFT\sections_rewritten')
NEW = os.path.join(ROOT, 'results_newdataset')
OUT = sys.argv[1]
ZIP = os.path.join(ROOT, r'Output_Result\proposed_Model_Extreme_RCNN.zip')
PM = '\u00b1'


def zcsv(member):
    return list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(ZIP).open(member), encoding='utf-8')))


def rcsv(path):
    return list(csv.DictReader(open(path, encoding='utf-8')))


# ---------------------------------------------------------------- paper cells
def table_rows(label):
    for f in glob.glob(os.path.join(SEC, '*.tex')):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', s, re.S):
            t = m.group(0)
            if '\\label{%s}' % label in t:
                body = t[t.find('\\midrule'):t.find('\\bottomrule')]
                parts, depth, cur, i = [], 0, '', 0
                while i < len(body):
                    ch = body[i]
                    if ch == '{': depth += 1
                    elif ch == '}': depth -= 1
                    if depth == 0 and body.startswith('\\\\', i):
                        parts.append(cur); cur = ''; i += 2; continue
                    cur += ch; i += 1
                parts.append(cur)
                rows = []
                for line in parts:
                    line = re.sub(r'\\(midrule|cline\{[^}]*\})(\[[^]]*\])?', '', line).strip()
                    if '&' in line:
                        rows.append([c.strip() for c in line.split('&')])
                return rows
    raise KeyError(label)


def cell(c):
    m = re.search(r'numstd\{([\d.]+)\}\{([\d.]+)\}', c)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = re.search(r'(\d[\d,]*\.?\d*)', c.replace('{,}', ''))
    return (float(m.group(1).replace(',', '')), None) if m else (None, None)


def find_row(rows, key):
    for r in rows:
        if key in r[0]:
            return r
    raise KeyError(key)


# ---------------------------------------------------------------- raw values with their cells
class Raw:
    """value (mean, std|None), per-seed list [(seed, value)], file, cells (how to find them)."""
    def __init__(self, mean, std, seeds, file, cells):
        self.mean, self.std, self.seeds, self.file, self.cells = mean, std, seeds, file, cells


def agg(rows, key, file, filt, seedcol='seed'):
    seeds = [(r[seedcol], float(r[key])) for r in rows]
    xs = [v for _, v in seeds]
    return Raw(statistics.mean(xs), statistics.stdev(xs) if len(xs) > 1 else None, seeds, file,
               '%s; column `%s`; %d rows (seeds %s)' % (filt, key, len(xs), ','.join(s for s, _ in seeds)))


def one(value, file, cells):
    return Raw(float(value), None, [], file, cells)


FS = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/fewshot_final_metrics.csv'
fs = zcsv('outputs/fewshot_final_metrics.csv')
CT = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/comparison_table.csv'
comp = {r['run']: r for r in zcsv('outputs/comparison_table.csv')}
FULL = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/full_data_final_metrics.csv'
full = zcsv('outputs/full_data_final_metrics.csv')[0]
CONF = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/confusion_matrices.csv'
conf = zcsv('outputs/confusion_matrices.csv')
CNT = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/dataset_class_counts.csv'
counts = {r['']: r for r in zcsv('outputs/dataset_class_counts.csv')}
BOX = 'Output_Result/proposed_Model_Extreme_RCNN.zip > outputs/box_size_stats.csv'
boxes = {r['cls']: r for r in zcsv('outputs/box_size_stats.csv')}
V = {'V0': 'B_V0_TFA_cos_K10', 'V1': 'B_V1_SS_K10', 'V2': 'B_V2_SS_unfrozen_K10', 'V3': 'B_V3_SS_KD_K10', 'V4': 'B_V4_Extreme_RCNN_K10'}


def fsv(var, key):
    return agg([r for r in fs if r['run'] == V[var]], key, FS, 'rows run=`%s`' % V[var])


def fseed(var, seed, key):
    r = [r for r in fs if r['run'] == V[var] and r['seed'] == str(seed)][0]
    return one(r[key], FS, 'row run=`%s`, seed=%d; column `%s`' % (V[var], seed, key))


FRC = 'Output_Result/faster_RCNN.zip > bottle_fsod/all_kshot_test_results.csv'
frc = rcsv(os.path.join(RAW, r'frcnn\bottle_fsod\all_kshot_test_results.csv'))


def frcv(k, key):
    return agg([r for r in frc if r['k_shot'] == str(k)], key, FRC, 'rows k_shot=%d' % k)


META = 'Output_Result/meta-RCNN.zip > fewshot_results.csv'
meta = rcsv(os.path.join(RAW, r'meta\fewshot_results.csv'))


def metav(k, key):
    return agg([r for r in meta if r['k_shot'] == str(k)], key, META, 'rows k_shot=%d' % k)


YZ = 'Output_Result/yolo_models_comparison.zip > '
yfc = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\final_comparison.csv'))}
ypc = {r['class']: r for r in rcsv(os.path.join(RAW, r'yolo\per_class_ap50.csv'))}
ysp = {r['']: r for r in rcsv(os.path.join(RAW, r'yolo\speed.csv'))}
ylq = rcsv(os.path.join(RAW, r'yolo\line_quality.csv'))
NOVEL, BASE = ['no-cap', 'crumbled'], ['cap', 'label', 'not-crumbled']
YOLO_NOTE = 'raw YOLO run was trained on the full training split (fraction 1.0), not limited data'


# ---------------------------------------------------------------- Wilson 95% for FNR_defects
def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def fnr_counts(rows):
    """per seed: (missed defect boxes, defect boxes) from FN/TP of the two novel classes."""
    out = []
    for r in rows:
        fn = sum(float(r['FN_' + c]) for c in NOVEL)
        tp = sum(float(r['TP_' + c]) for c in NOVEL)
        out.append((r['seed'], int(fn), int(fn + tp), float(r['FNR_defects'])))
    return out


def fnr_note(rows):
    pc = fnr_counts(rows)
    k, n = sum(x[1] for x in pc), sum(x[2] for x in pc)
    lo, hi = wilson(k, n)
    chk = all(abs(x[1] / x[2] - x[3]) < 5e-4 for x in pc)
    return ('per seed missed/defects: %s; pooled %d/%d = %.3f, Wilson 95%% [%.3f, %.3f]; FNR_defects = FN/(TP+FN) of no-cap+crumbled: %s'
            % (', '.join('s%s %d/%d' % (s, a, b) for s, a, b, _ in pc), k, n, k / n, lo, hi, 'checked' if chk else 'DOES NOT MATCH'))


# ---------------------------------------------------------------- compare
RESULTS = []


def fmt(m, s, nd):
    if m is None:
        return '-'
    return ('%.*f' % (nd, m)) + ('' if s is None else ' %s %.*f' % (PM, nd, s))


def cmp(table, row, col, tab, raw, nd=3, note='', src=None):
    old = fmt(tab[0], tab[1], nd)
    if raw is None:
        RESULTS.append((table, row, col, old, 'NOT AVAILABLE', '', '', src or '-', '-', 'NOT AVAILABLE', note)); return
    t = 0.5 * 10 ** -nd + 1e-9
    ok = abs(round(raw.mean, nd) - tab[0]) <= t
    if tab[1] is not None and raw.std is not None:
        ok = ok and abs(round(raw.std, nd) - tab[1]) <= t
    n = len(raw.seeds)
    seeds = ', '.join('s%s %.*f' % (s, nd, v) for s, v in raw.seeds)
    RESULTS.append((table, row, col, old, fmt(raw.mean, raw.std, nd), str(n) if n else '', seeds, raw.file, raw.cells,
                    'match' if ok else 'NO', note))


# ================================================================ Table 2
rows = table_rows('tab:dataset_counts')
for c in BASE + NOVEL:
    r = find_row(rows, '{%s}' % c)
    for j, k in ((2, 'train'), (3, 'valid'), (4, 'test')):
        cmp('T2', c, k, cell(r[j]), one(counts[c][k], CNT, 'row `%s`, column `%s`' % (c, k)), nd=0)
    cmp('T2', c, 'total', cell(r[5]), one(sum(float(counts[c][k]) for k in ('train', 'valid', 'test')), CNT,
        'row `%s`, sum of columns train+valid+test' % c), nd=0)
r = find_row(rows, 'Total Images')
for j, k in ((2, 'train'), (3, 'valid'), (4, 'test')):
    cmp('T2', 'images', k, cell(r[j]), one(counts['IMAGES'][k], CNT, 'row `IMAGES`, column `%s`' % k), nd=0)

# ================================================================ Table 3
rows = table_rows('tab:box_scale_stats')
for c in BASE + NOVEL:
    r, b = find_row(rows, '{%s}' % c), boxes[c]
    for j, key, lab, nd, f in ((2, 'n_boxes', 'boxes', 0, 1), (3, 'median_w_px', 'median w', 1, 1), (4, 'median_h_px', 'median h', 1, 1),
                               (5, 'median_rel_size', 'rel. area %', 1, 100), (6, 'pct_small_lt32px', 'small %', 1, 1)):
        cmp('T3', c, lab, cell(r[j]), one(f * float(b[key]), BOX, 'row cls=`%s`, column `%s`%s' % (c, key, ' x 100' if f != 1 else '')), nd=nd)

# ================================================================ Table 5 (image counts)
rows = table_rows('tab:cross_dataset_specs')
EXT = {'A': 'doanv1', 'B': 'cap-2', 'C': 'crashed-bottle-detection', 'D': 'crushed-bottles'}
AD = 'results_newdataset/combined_comparison/all_datasets_metrics.csv'
ad = {x['Dataset']: x for x in rcsv(os.path.join(NEW, 'combined_comparison', 'all_datasets_metrics.csv'))}
for L, d in EXT.items():
    r = find_row(rows, 'External %s' % L)
    cmp('T5', 'External %s (%s)' % (L, d), 'test images', cell(r[4]), one(ad[d]['Images'], AD, 'row Dataset=`%s`, column `Images`' % d), nd=0)

# ================================================================ Table 6
rows = table_rows('tab:main_comparison')
r = find_row(rows, 'Full-Data FRCNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'Full-Data FRCNN', k, cell(r[j]), one(full[k], FULL, 'single row; column `%s`' % k),
        note=fnr_note([full]) if k == 'FNR_defects' else 'one run (seed 0), no std')
for y in ('YOLOv9s', 'YOLOv10s', 'YOLO11s'):
    r = [x for x in rows if x[0] == y][0]
    cmp('T6', y, 'nAP50', cell(r[2]), one(statistics.mean(float(ypc[c][y]) for c in NOVEL), YZ + 'per_class_ap50.csv',
        'rows class=no-cap, crumbled; column `%s`; mean' % y), note=YOLO_NOTE)
    cmp('T6', y, 'bAP50', cell(r[3]), one(statistics.mean(float(ypc[c][y]) for c in BASE), YZ + 'per_class_ap50.csv',
        'rows class=cap, label, not-crumbled; column `%s`; mean' % y), note=YOLO_NOTE)
    cmp('T6', y, 'mAP50', cell(r[4]), one(yfc[y]['mAP50'], YZ + 'final_comparison.csv', 'row `%s`, column `mAP50`' % y), note=YOLO_NOTE)
    cmp('T6', y, 'mAP', cell(r[5]), one(yfc[y]['mAP50-95'], YZ + 'final_comparison.csv', 'row `%s`, column `mAP50-95`' % y), note=YOLO_NOTE)
    fnr = sorted(set(float(l['FNR (missed defects)']) for l in ylq if l['model'] == y))
    cmp('T6', y, 'FNR_def', cell(r[6]), one(max(fnr), YZ + 'line_quality.csv', 'rows model=`%s`; column `FNR (missed defects)`; max over thresholds' % y),
        note='image-level FNR at thresholds 0.1-0.7: %s; %s' % (', '.join('%.2f' % x for x in fnr), YOLO_NOTE))
r = find_row(rows, 'Faster R-CNN (Linear Head)')
for j, k in ((2, 'novel_map50'), (3, 'base_map50'), (4, 'all_map50'), (5, 'all_map')):
    cmp('T6', 'Faster R-CNN K=10', k, cell(r[j]), frcv(10, k))
cmp('T6', 'Faster R-CNN K=10', 'FNR_def', cell(r[6]), None, src=FRC, note='no FNR in the raw output')
r = find_row(rows, 'TFA (Cosine')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'TFA V0', k, cell(r[j]), fsv('V0', k), note=fnr_note([x for x in fs if x['run'] == V['V0']]) if k == 'FNR_defects' else '')
r = find_row(rows, 'Meta R-CNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
    cmp('T6', 'Meta R-CNN K=10', k, cell(r[j]), metav(10, k))
cmp('T6', 'Meta R-CNN K=10', 'FNR_def', cell(r[6]), None, src=META, note='no FNR in the raw output')
r = find_row(rows, 'Extreme R-CNN')
for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP'), (6, 'FNR_defects')):
    cmp('T6', 'Extreme R-CNN V4', k, cell(r[j]), fsv('V4', k), note=fnr_note([x for x in fs if x['run'] == V['V4']]) if k == 'FNR_defects' else '')

# ================================================================ Table 7
rows = table_rows('tab:kshot_progression')
for r in rows:
    k = int(cell(r[1])[0])
    if 'Faster' in r[0]:
        for j, key in ((2, 'novel_map50'), (3, 'base_map50'), (4, 'all_map50'), (5, 'all_map')):
            cmp('T7', 'Faster R-CNN K=%d' % k, key, cell(r[j]), frcv(k, key))
    elif 'Meta' in r[0]:
        for j, key in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
            cmp('T7', 'Meta R-CNN K=%d' % k, key, cell(r[j]), metav(k, key))
    else:
        for j, key in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'mAP')):
            cmp('T7', 'Extreme R-CNN K=%d' % k, key, cell(r[j]), fsv('V4', key) if k == 10 else None, src=FS,
                note='' if k == 10 else 'raw Extreme R-CNN runs exist for K=10 only')

# ================================================================ Table 8
rows = table_rows('tab:per_class_metrics')
CLS = ['no-cap', 'crumbled', 'cap', 'label', 'not-crumbled']
r = find_row(rows, 'Full-Data FRCNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Full-Data FRCNN', c, cell(r[j]), one(full['AP50_' + c], FULL, 'single row; column `AP50_%s`' % c))
cmp('T8', 'Full-Data FRCNN', 'mAP50', cell(r[6]), one(full['mAP50'], FULL, 'single row; column `mAP50`'))
r = find_row(rows, 'YOLO11s')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'YOLO11s', c, cell(r[j]), one(ypc[c]['YOLO11s'], YZ + 'per_class_ap50.csv', 'row class=`%s`, column `YOLO11s`' % c), note=YOLO_NOTE)
cmp('T8', 'YOLO11s', 'mAP50', cell(r[6]), one(yfc['YOLO11s']['mAP50'], YZ + 'final_comparison.csv', 'row `YOLO11s`, column `mAP50`'), note=YOLO_NOTE)
r = find_row(rows, 'Faster R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Faster R-CNN K=10', c, cell(r[j]), None, src='Output_Result/faster_RCNN.zip > test_metrics_k10_seed*.json',
        note='raw output has only all/base/novel, no per-class AP')
cmp('T8', 'Faster R-CNN K=10', 'mAP50', cell(r[6]), frcv(10, 'all_map50'))
r = find_row(rows, 'Meta R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Meta R-CNN K=10', c, cell(r[j]), metav(10, 'AP50_' + c))
cmp('T8', 'Meta R-CNN K=10', 'mAP50', cell(r[6]), metav(10, 'mAP50'))
r = find_row(rows, 'Extreme R-CNN')
for j, c in enumerate(CLS, 1):
    cmp('T8', 'Extreme R-CNN V4', c, cell(r[j]), fsv('V4', 'AP50_' + c))
cmp('T8', 'Extreme R-CNN V4', 'mAP50', cell(r[6]), fsv('V4', 'mAP50'))

# ================================================================ Table 9
rows = table_rows('tab:per_seed_extreme')
K9 = ['mAP50', 'mAP', 'nAP50', 'bAP50', 'AP50_no-cap', 'AP50_crumbled', 'FNR_defects']
for s in (0, 1, 2):
    r = find_row(rows, 'Seed %d' % s)
    for j, k in enumerate(K9, 1):
        cmp('T9', 'V4 seed %d' % s, k, cell(r[j]), fseed('V4', s, k))
rm, rs = find_row(rows, 'Mean'), find_row(rows, 'Std')
for j, k in enumerate(K9, 1):
    a = fsv('V4', k)
    cmp('T9', 'V4 mean', k, cell(rm[j]), Raw(a.mean, None, a.seeds, a.file, a.cells + '; mean'))
    cmp('T9', 'V4 std', k, cell(rs[j]), Raw(a.std, None, a.seeds, a.file, a.cells + '; sample std (n-1)'))

# ================================================================ Table 10
rows = table_rows('tab:cross_dataset_transfer')
r = find_row(rows, 'Primary')
for j, k in ((1, 'nAP50'), (2, 'nAP'), (3, 'bAP50')):
    cmp('T10', 'Primary V4', k, cell(r[j]), fsv('V4', k))
NOVEL_EXT = {'doanv1': ['no-cap'], 'cap-2': ['no-cap'], 'crashed-bottle-detection': ['crumbled'], 'crushed-bottles': ['crumbled']}
BASE_EXT = {'doanv1': ['cap'], 'cap-2': ['cap'], 'crashed-bottle-detection': ['not-crumbled'], 'crushed-bottles': []}
ext_n50, ext_n, ext_b50 = [], [], []
ZS = 'raw run is zero-shot (K=0, no target fine-tuning, one run, no seeds); the table says K=10 target adaptation'
for L, d in EXT.items():
    r = find_row(rows, 'Dataset %s' % L)
    pf = 'results_newdataset/%s/metrics/per_class_metrics.csv' % d
    pc = {x['class']: x for x in rcsv(os.path.join(NEW, d, 'metrics', 'per_class_metrics.csv'))}
    n50 = statistics.mean(float(pc[c]['AP50']) for c in NOVEL_EXT[d]); n = statistics.mean(float(pc[c]['AP']) for c in NOVEL_EXT[d])
    ext_n50.append(n50); ext_n.append(n)
    cmp('T10', 'External %s (%s)' % (L, d), 'nAP50', cell(r[1]), one(n50, pf, 'row class=%s, column `AP50`' % '+'.join(NOVEL_EXT[d])), note=ZS)
    cmp('T10', 'External %s (%s)' % (L, d), 'nAP', cell(r[2]), one(n, pf, 'row class=%s, column `AP`' % '+'.join(NOVEL_EXT[d])), note=ZS)
    if BASE_EXT[d]:
        b = statistics.mean(float(pc[c]['AP50']) for c in BASE_EXT[d]); ext_b50.append(b)
        cmp('T10', 'External %s (%s)' % (L, d), 'bAP50', cell(r[3]), one(b, pf, 'row class=%s, column `AP50`' % '+'.join(BASE_EXT[d])), note=ZS)
    else:
        cmp('T10', 'External %s (%s)' % (L, d), 'bAP50', cell(r[3]), None, src=pf, note='dataset has no base class, so bAP50 cannot exist')
r = find_row(rows, 'Benchmark Mean')
cmp('T10', 'External mean', 'nAP50', cell(r[1]), one(statistics.mean(ext_n50), 'computed', 'mean of the four External rows'), note=ZS)
cmp('T10', 'External mean', 'nAP', cell(r[2]), one(statistics.mean(ext_n), 'computed', 'mean of the four External rows'), note=ZS)
cmp('T10', 'External mean', 'bAP50', cell(r[3]), one(statistics.mean(ext_b50), 'computed', 'mean of the three rows with a base class'), note=ZS)

# ================================================================ Table 11
rows = table_rows('tab:ablation_matrix')
for v in V:
    r = find_row(rows, '$%s$' % v)
    vr = [x for x in fs if x['run'] == V[v]]
    for j, k in ((2, 'nAP50'), (3, 'bAP50'), (4, 'mAP50'), (5, 'FNR_defects')):
        cmp('T11', v, k, cell(r[j]), fsv(v, k), note=fnr_note(vr) if k == 'FNR_defects' else '')
    cmp('T11', v, 'Params (M)', cell(r[6]), one(comp[V[v]]['trainable_params_M'], CT, 'row run=`%s`, column `trainable_params_M`' % V[v]), nd=2)

# ================================================================ Table 12
rows = table_rows('tab:confusion_matrices')
PRED = ['cap', 'label', 'not-crumbled', 'no-cap', 'crumbled', 'MISSED']
blocks = {'(a) full data': 'A_full_data', '(b) V0 seed 0': V['V0'], '(c) V4 seed 0': V['V4']}
gt_rows = [r for r in rows if r[0].startswith('\\textit{')]
for bi, (bname, run) in enumerate(blocks.items()):
    for gi, gt in enumerate(BASE + NOVEL):
        r = gt_rows[bi * 5 + gi]
        for j, p in enumerate(PRED, 1):
            raw = [x for x in conf if x['run'] == run and x['seed'] == '0' and x['gt_class'] == gt and x['pred_class'] == p]
            cmp('T12', '%s gt=%s' % (bname, gt), 'pred=' + (p if p != 'MISSED' else 'ESC'), cell(r[j]),
                one(raw[0]['count'], CONF, 'row run=`%s`, seed=0, gt_class=`%s`, pred_class=`%s`; column `count`' % (run, gt, p)) if raw else None,
                nd=0, src=CONF)
    miss = sum(int(float(x['count'])) for x in conf if x['run'] == run and x['seed'] == '0' and x['gt_class'] in NOVEL and x['pred_class'] == 'MISSED')
    tot = sum(int(float(x['count'])) for x in conf if x['run'] == run and x['seed'] == '0' and x['gt_class'] in NOVEL)
    RESULTS.append(('T12', bname, 'defect escapes', 'see table', '%d of %d' % (miss, tot), '', '', CONF,
                    'run=`%s`, seed=0, gt in no-cap/crumbled, pred=MISSED' % run, 'info', 'one run (seed 0) in the raw file' if run == 'A_full_data' else 'only seed 0 is shown in the table; seeds 1, 2 exist in the raw file'))

# ================================================================ Table 13
rows = table_rows('tab:speed_benchmark')
for y in ('YOLOv10s', 'YOLO11s', 'YOLOv9s'):
    r = find_row(rows, y)
    cmp('T13', y, 'params M', cell(r[1]), one(yfc[y]['Params (M)'], YZ + 'final_comparison.csv', 'row `%s`, column `Params (M)`' % y), nd=2)
    for j, key, lab in ((2, 'Latency mean (ms)', 'mean lat ms'), (3, 'Latency p95 (ms)', 'p95 lat ms'), (4, 'FPS', 'FPS')):
        cmp('T13', y, lab, cell(r[j]), one(ysp[y][key], YZ + 'speed.csv', 'row `%s`, column `%s`' % (y, key)), nd=1)
    cmp('T13', y, 'train min', cell(r[5]), one(yfc[y]['Train time (min)'], YZ + 'final_comparison.csv', 'row `%s`, column `Train time (min)`' % y), nd=1)
tsum = rcsv(os.path.join(RAW, r'meta\training_summary.csv'))[0]
TS = 'Output_Result/meta-RCNN.zip > training_summary.csv'
for name, key, par, tmin in (
        ('Full-Data FRCNN', 'Full-Data', one(comp['A_full_data']['trainable_params_M'], CT, 'row run=`A_full_data`, column `trainable_params_M`'),
         one(comp['A_full_data']['train_minutes'], CT, 'row run=`A_full_data`, column `train_minutes`')),
        ('Meta R-CNN', 'Meta R-CNN', None, one(float(tsum['total_wall_sec']) / 60, TS, 'column `total_wall_sec` / 60')),
        ('Extreme R-CNN', 'Extreme', one(comp[V['V4']]['trainable_params_M'], CT, 'row run=`%s`, column `trainable_params_M`' % V['V4']),
         one(comp[V['V4']]['train_minutes'], CT, 'row run=`%s`, column `train_minutes`' % V['V4']))):
    r = find_row(rows, key)
    cmp('T13', name, 'params M', cell(r[1]), par, nd=2, src=TS, note='' if par else 'no parameter count in the Meta R-CNN output')
    for j, lab in ((2, 'mean lat ms'), (3, 'p95 lat ms'), (4, 'FPS')):
        cmp('T13', name, lab, cell(r[j]), None, nd=1, note='no latency/FPS measurement in any raw output')
    cmp('T13', name, 'train min', cell(r[5]), tmin, nd=1)

# ---------------------------------------------------------------- write
HDR = ['table', 'row', 'column', 'old_value_in_paper', 'raw_value', 'n_seeds', 'per_seed', 'raw_file', 'raw_cells', 'status', 'note']
with open(os.path.splitext(OUT)[0] + '.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(HDR); w.writerows(RESULTS)
per = OrderedDict()
for t in RESULTS:
    per.setdefault(t[0], Counter())[t[9]] += 1
TITLES = {'T2': 'dataset counts', 'T3': 'box statistics', 'T5': 'external dataset image counts', 'T6': 'main comparison',
          'T7': 'K-shot progression', 'T8': 'per-class AP50', 'T9': 'per-seed V4', 'T10': 'cross-dataset transfer',
          'T11': 'ablation', 'T12': 'confusion matrices', 'T13': 'speed and cost'}
L = ['# TABLE_PROVENANCE (report only, DRAFT 2026-11-16)', '',
     'Every result number in the tables, with the raw file and raw cells it comes from, the per-seed values and the value now in the paper. '
     'Built by `layout_tools/table_provenance_cells.py`; machine-readable copy: `TABLE_PROVENANCE_DRAFT.csv`.', '',
     '- Paper values: `manuscript_r19_DRAFT/sections_rewritten` (Tables 6-13 are byte-identical to the earlier drafts; nothing was edited).',
     '- Raw values: result zips in `Output_Result/` (extracted read-only to `working/t11raw/`) and `results_newdataset/`.',
     '- Statistics: mean and sample std (n-1) over **all** seeds present (3 seeds, 0-2, for every few-shot run); no seed dropped. '
     'FNR_defects also gets a Wilson 95% interval from the pooled missed/total defect boxes of the three seeds.',
     '- "match" = equal after rounding to the table\'s decimals (mean and std). "NO" = differs. "NOT AVAILABLE" = no raw output exists.',
     '- Tables 1 (layer configuration) and 4 (literature survey) contain no experimental results and are not listed.', '',
     '## Count per table', '', '| Table | Content | Cells | match | differ (NO) | NOT AVAILABLE |', '|---|---|---|---|---|---|']
for t, c in per.items():
    L.append('| %s | %s | %d | %d | %d | %d |' % (t, TITLES[t], sum(v for k, v in c.items() if k != 'info'), c['match'], c['NO'], c['NOT AVAILABLE']))
tot = Counter()
for c in per.values():
    tot.update(c)
L.append('| **All** | | **%d** | **%d** | **%d** | **%d** |' % (sum(v for k, v in tot.items() if k != 'info'), tot['match'], tot['NO'], tot['NOT AVAILABLE']))
for t in per:
    L += ['', '## %s: %s' % (t, TITLES[t]), '', '| Row | Column | Old (paper) | Raw | n | Per seed | Status | Raw file | Raw cells | Note |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for x in RESULTS:
        if x[0] == t:
            st = '**NO**' if x[9] == 'NO' else ('**NOT AVAILABLE**' if x[9] == 'NOT AVAILABLE' else x[9])
            L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (x[1], x[2], x[3], x[4], x[5], x[6], st, x[7], x[8], x[10]))
open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L[:28]))
