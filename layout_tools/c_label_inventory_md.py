"""Round 12, Step 1: write the tables of C_LABEL_INVENTORY from c_label_inventory.json.
Usage: python c_label_inventory_md.py <in.json> <out_tables.md>"""
import io, json, re, sys, collections

d = json.load(io.open(sys.argv[1], encoding='utf-8'))
H = d['hits']
esc = lambda s: s.replace('|', '\\|').replace('`', "'")
FIGNAME = {'fig2_proposed_extreme_rcnn.tex': 'Fig. 2', 'fig3_change_map.tex': 'Fig. 3', 'figstyle.tex': 'shared style file',
           'fig3_loss_flow.tex': 'Fig. 8', 'fig1_pipeline_overview.tex': 'Fig. 10', 'fig5_dataset_splits.tex': 'Fig. 11', 'fig6_deployment_pipeline.tex': 'Fig. 17'}
out = []
w = out.append

printed_text = [h for h in H if not h['file'].startswith('figures/src') and h['kind'] in ('body text', 'body text (list item label)', 'caption', 'heading')]
keys = [h for h in H if not h['file'].startswith('figures/src') and h['kind'] == 'label key (not printed)' or (not h['file'].startswith('figures/src') and h['match'] == 'change_map')]
printed_text = [h for h in printed_text if h not in keys]
fig_printed = [h for h in H if h['file'].startswith('figures/src') and h['kind'] in ('figure label', 'legend', 'legend (shared macro \\drawUnifiedLegend)')]
fig_not = [h for h in H if h['file'].startswith('figures/src') and h not in fig_printed]

w('### Table A. Printed text in the section files (%d hits)\n' % len(printed_text))
w('All in `sections_rewritten/04_proposed_methodology.tex`. No other section file, the main file (title, abstract, keywords, biography) or `references.bib` has a hit.\n')
w('| # | Line | Where | Kind | Pattern | Text |')
w('|---|---|---|---|---|---|')
WHERE = {32: 'Fig. 2 caption', 36: 'Section 4.2, paragraph 2, last sentence', 41: 'Fig. 3 caption', 49: 'Section 4.3 heading', 51: 'Section 4.3, paragraph 1',
         53: 'Section 4.3, lead-in to the list', 64: 'Section 4.3, last paragraph'}
for i, h in enumerate(printed_text, 1):
    where = WHERE.get(h['line'], 'Section 4.3, list item' if 55 <= h['line'] <= 61 else '')
    w('| A%d | %d | %s | %s | %s | ...%s... |' % (i, h['line'], where, h['kind'], h['pattern'], esc(h['context'])))
w('')
w('### Table B. Printed labels and legend entries in the figure sources (%d hits)\n' % len(fig_printed))
w('| # | File | Line | Figure | Kind | Text |')
w('|---|---|---|---|---|---|')
for i, h in enumerate(fig_printed, 1):
    fn = h['file'].split('/')[-1]
    w('| B%d | `%s` | %d | %s | %s | `%s` |' % (i, h['file'], h['line'], FIGNAME.get(fn, ''), h['kind'], esc(h['match'])))
w('')
w('### Table C. Hits that are not printed (%d hits)\n' % (len(keys) + len(fig_not)))
w('Label keys, source comments, style definitions and colour names. They do not appear on any page. Listed so that Step 4 can clean them up.\n')
w('| File | Kind | Count | Lines | What |')
w('|---|---|---|---|---|')
grp = collections.OrderedDict()
for h in keys + fig_not:
    kind = 'label key (not printed)' if h in keys else h['kind']
    grp.setdefault((h['file'], kind), []).append(h)
for (f, kind), hs in grp.items():
    lines = sorted(set(h['line'] for h in hs))
    what = ', '.join(sorted(set(h['match'] for h in hs)))
    w('| `%s` | %s | %d | %s | `%s` |' % (f, kind, len(hs), ', '.join(map(str, lines)), esc(what)[:150]))
w('')
w('### Table D. Look-alikes that are NOT change labels (%d places, do not touch)\n' % len(d['lookalikes']))
w('`C` with a subscript is the standard name of a ResNet stage. It is set in math italic, not in the sans-serif font of the change labels.\n')
w('| File | Line | Text | Inside |')
w('|---|---|---|---|')
for a in d['lookalikes']:
    w('| `%s` | %d | `%s` | %s |' % (a['file'], a['line'], esc(a['match']), ', '.join(a['envs']) or 'body text'))
w('')
for k, rows in d['pdf'].items():
    w('### PDF text layer: `%s`\n' % k)
    pages = collections.OrderedDict()
    for r in rows:
        if r['token'] in ('C1', 'C2') and re.search(r'FC[12]', r['line']):
            continue
        pages.setdefault(r['page'], []).append(r)
    w('| Page | C1-C7 tokens | "Cn" | Phrases |')
    w('|---|---|---|---|')
    for p, rs in pages.items():
        toks = [r['token'] for r in rs if re.fullmatch(r'C[1-7]', r['token'])]
        cn = sum(1 for r in rs if r['token'] == 'Cn')
        ph = collections.Counter(r['token'] for r in rs if not re.fullmatch(r'C[1-7n]', r['token']))
        w('| %d | %d | %d | %s |' % (p, len(toks), cn, ', '.join('%s' % a + (' x%d' % b if b > 1 else '') for a, b in ph.items())))
    w('| **Total** | **%d** | **%d** | |' % (sum(1 for rs in pages.values() for r in rs if re.fullmatch(r'C[1-7]', r['token'])),
                                           sum(1 for rs in pages.values() for r in rs if r['token'] == 'Cn')))
    w('')
io.open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('A %d | B %d | C %d | D %d' % (len(printed_text), len(fig_printed), len(keys) + len(fig_not), len(d['lookalikes'])))
tok = lambda hs: sum(len(re.findall(r'C[1-7]\}', h['match'])) for h in hs if h['pattern'] == 'C-label')
print('label tokens in text:', tok(printed_text), '| in figures:', tok(fig_printed), '| Cn in figures:', sum(1 for h in fig_printed if h['pattern'] == 'Cn'))
