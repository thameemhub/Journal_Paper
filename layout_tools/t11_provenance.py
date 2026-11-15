"""Table 11 (tab:ablation_matrix) provenance, report only. Reads the raw per-seed file from the result zip
(Output_Result/proposed_Model_Extreme_RCNN.zip -> outputs/fewshot_final_metrics.csv), compares with the table in
manuscript_r17_DRAFT, and lists every sentence that quotes a Table 11 number with its page in the pdfLaTeX PDF.
Writes TABLE11_PROVENANCE.md (path given as argv[1])."""
import csv, glob, io, math, os, re, statistics, sys, zipfile
import fitz

ROOT = r'C:\Journal_Paper'
ZIP = os.path.join(ROOT, r'Output_Result\proposed_Model_Extreme_RCNN.zip')
MEMBER = 'outputs/fewshot_final_metrics.csv'
SUMMARY = 'outputs/fewshot_final_metrics_summary.csv'
M = os.path.join(ROOT, 'manuscript_r17_DRAFT')
PDF = os.path.join(ROOT, r'Journal_Final_Version_paper\Journal_Final_Version_paper.pdf')  # text identical to r15 = r17
OUT = sys.argv[1]
N_DEF = 28  # defect instances in the test set (FNR_defects values are k/28)

z = zipfile.ZipFile(ZIP)
rows = list(csv.DictReader(io.TextIOWrapper(z.open(MEMBER), encoding='utf-8')))
summ = {r['run']: r for r in csv.DictReader(io.TextIOWrapper(z.open(SUMMARY), encoding='utf-8'))}
VAR = [('V0', 'B_V0_TFA_cos_K10'), ('V1', 'B_V1_SS_K10'), ('V2', 'B_V2_SS_unfrozen_K10'), ('V3', 'B_V3_SS_KD_K10'), ('V4', 'B_V4_Extreme_RCNN_K10')]
COLS = [('nAP50', 'nAP50'), ('bAP50', 'bAP50'), ('mAP50', 'mAP50'), ('FNR_def', 'FNR_defects')]

# table values in the paper
src = open(os.path.join(M, 'sections_rewritten', '08_ablation_study.tex'), encoding='utf-8').read()
tab = {}
for v, _ in VAR:
    line = [l for l in src.splitlines() if l.lstrip().startswith(('$%s$' % v, r'\textbf{$%s$' % v))][0]
    vals = re.findall(r'\\b?numstd\{([\d.]+)\}\{([\d.]+)\}', line)
    par = re.search(r'([\d.]+)\\,M', line).group(1)
    tab[v] = {c: (float(a), float(b)) for (c, _), (a, b) in zip(COLS, vals)}
    tab[v]['Params'] = par


def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


L = ['# Table 11 provenance (report only, DRAFT 2026-11-15)', '',
     'Table: `tab:ablation_matrix` in `manuscript_r17_DRAFT/sections_rewritten/08_ablation_study.tex` (lines 32-36).',
     'Raw source: `Output_Result/proposed_Model_Extreme_RCNN.zip` -> `%s` (one row per variant and seed; the same file is inside the nested `bottle_defect_results.zip`, byte-identical). The zip\'s own `%s` (written by the same run) was used only as a cross-check of the means.' % (MEMBER, SUMMARY),
     'Statistics: mean and sample standard deviation (n-1) over all seeds present in the raw file. No seed dropped.', '']
miss = []
for v, run in VAR:
    rs = [(i + 2, r) for i, r in enumerate(rows) if r['run'] == run]   # +2: CSV line number (header = line 1)
    L.append('## %s (`%s`), seeds present: %s' % (v, run, ', '.join(r['seed'] for _, r in rs) or 'NONE'))
    if not rs:
        L.append('NOT AVAILABLE'); continue
    L.append('')
    L.append('| Metric | Per-seed raw values (CSV line: seed = value) | Raw mean | Raw std (n-1) | Raw mean ± std (3 d.p.) | Table 11 now | Match |')
    L.append('|---|---|---|---|---|---|---|')
    for c, k in COLS:
        xs = [float(r[k]) for _, r in rs]
        mu, sd = statistics.mean(xs), statistics.stdev(xs) if len(xs) > 1 else float('nan')
        cs = abs(float(summ[run][k + '_mean']) - mu) < 1e-9
        t = tab[v][c]
        ok = (round(mu, 3), round(sd, 3)) == t
        if not ok: miss.append((v, c, '%.3f ± %.3f' % (mu, sd), '%.3f ± %.3f' % t))
        L.append('| %s | %s | %.6f | %.6f | %.3f ± %.3f | %.3f ± %.3f | %s |' % (
            c, '; '.join('L%d: s%s = %.6f' % (ln, r['seed'], float(r[k])) for ln, r in rs), mu, sd, mu, sd, t[0], t[1],
            'yes' if ok else '**NO**') + ('' if cs else ' (summary file disagrees)'))
    ps = sorted(set(r['trainable_params'] for _, r in rs))
    L.append('| Params | %s | | | %s | %s M | %s |' % ('; '.join('L%d: s%s = %s' % (ln, r['seed'], r['trainable_params']) for ln, r in rs),
             ', '.join('%.2f M' % (int(float(p)) / 1e6) for p in ps), tab[v]['Params'],
             'yes' if all(abs(int(float(p)) / 1e6 - float(tab[v]['Params'])) < 0.005 for p in ps) else '**NO**'))
    # FNR counts and Wilson intervals
    ks = [round(float(r['FNR_defects']) * N_DEF) for _, r in rs]
    assert all(abs(k / N_DEF - float(r['FNR_defects'])) < 1e-12 for k, (_, r) in zip(ks, rs)), 'FNR is not k/28'
    L.append('')
    L.append('FNR_defects as counts (missed defects out of %d per seed): %s.' % (N_DEF, '; '.join(
        'seed %s: %d/%d = %.3f, Wilson 95%% CI [%.3f, %.3f]' % (r['seed'], k, N_DEF, k / N_DEF, *wilson(k, N_DEF)) for k, (_, r) in zip(ks, rs))))
    K, Nn = sum(ks), N_DEF * len(ks)
    L.append('Pooled over seeds: %d/%d = %.3f, Wilson 95%% CI [%.3f, %.3f]. Caution: the seeds re-test the same 28 defects, so the pooled count is not %d independent trials; the per-seed intervals are the conservative ones.' % (K, Nn, K / Nn, *wilson(K, Nn), Nn))
    L.append('')
L.append('## Summary of mismatches (raw vs Table 11 now)')
L.append('')
L.append('%d of %d mean ± std cells differ:' % (len(miss), len(VAR) * len(COLS)))
L.append('')
L.append('| Variant | Metric | Raw (3 d.p.) | Table 11 now |')
L.append('|---|---|---|---|')
L += ['| %s | %s | %s | %s |' % m for m in miss]
L.append('')

# sentences quoting Table 11 numbers
pdf = fitz.open(PDF)
pages = [re.sub(r'\s+', ' ', re.sub(r'-\n', '', p.get_text())) for p in pdf]
means, stds = set(), set()
for v in tab:
    for c, _ in COLS:
        a, b = tab[v][c]
        means.add('%.1f' % (a * 100)); stds.add('%.1f' % (b * 100))
means -= {'0.0'}; stds -= {'0.0'}
extra = {'48.63', '30,744', '11.2', '4.2', '93.4'}
L.append('## Sentences that quote Table 11 numbers (or values derived from them)')
L.append('')
L.append('Searched: all body sections. Numbers: the table means in percent (%s); the table standard deviations (%s) only when written after \\pm; and 48.63, 30,744, the differences 11.2 and 4.2, the V4 crumbled AP 93.4. '
         'Several of these numbers also appear in Table 6 (main comparison, out of scope); such sentences are marked "also Table 6".' % (
         ', '.join(sorted(means, key=float)), ', '.join(sorted(stds, key=float))))
L.append('Page = page in the current pdfLaTeX PDF (48 pages).')
L.append('')
L.append('| Section file:line | Page | Sentence | Numbers |')
L.append('|---|---|---|---|')
T6 = {'92.4', '84.2', '7.1', '17.9', '14.3', '97.1', '2.4', '3.6'}
for f in sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex'))):
    s = open(f, encoding='utf-8').read()
    body = re.sub(r'\\begin\{table\}.*?\\end\{table\}', lambda m: '\n' * m.group(0).count('\n'), s, flags=re.S)
    for i, line in enumerate(body.splitlines(), 1):
        if line.strip().startswith('%'):
            continue
        for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z\\$])', line):
            nums = [q for q in means | extra if re.search(r'(?<![\d.,])' + re.escape(q) + r'(?![\d])', sent)]
            nums += ['±' + q for q in stds if re.search(r'\\pm\s*' + re.escape(q) + r'(?![\d])', sent)]
            if not nums:
                continue
            plain = re.sub(r'\$[^$]*\$|\\(ref|label|cite)\{[^}]*\}|\\[a-zA-Z]+|[{}~]', ' ', sent)
            words = re.findall(r'[A-Za-z]{3,}', plain)
            votes = {}
            for k in range(0, max(1, len(words) - 3)):
                pat = r'\W+'.join(map(re.escape, words[k:k + 4]))
                hits = [j + 1 for j, t in enumerate(pages) if re.search(pat, t)]
                if len(hits) == 1:
                    votes[hits[0]] = votes.get(hits[0], 0) + 1
            pg = max(votes, key=votes.get) if votes else '?'
            t6 = ' (also Table 6)' if f.endswith(('07_results_comparative_analysis.tex', '12_conclusion.tex', '03_problem_formulation.tex')) else ''
            L.append('| %s:%d | %s | %s | %s%s |' % (os.path.basename(f)[:24], i, pg, sent.strip().replace('|', '\\|')[:400],
                     ', '.join(sorted(nums, key=lambda q: float(q.strip('±').replace(',', '')))), t6))
open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('mismatches:', len(miss)); [print(' ', m) for m in miss]
