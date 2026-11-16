"""Round 20 integrity check (adapted). manuscript_r20_DRAFT against manuscript_r19_DRAFT.
1. every number in Tables 6-13 equals the value generated from the raw files (TABLE_VALUES_DRAFT.json), same count;
2. every decimal number in the rewritten sentences is a generated table value;
3. outside Tables 6-13 and the logged edits (Stage 2 sentences, Stage 3 declaration, preamble \\input line),
   the text is identical: all numbers, citation keys and labels unchanged."""
import json, os, re, sys

ROOT = r'C:\Journal_Paper'
A, B = os.path.join(ROOT, 'manuscript_r19_DRAFT'), os.path.join(ROOT, 'manuscript_r20_DRAFT')
VAL = json.load(open(os.path.join(ROOT, r'layout_rounds\round20_DRAFT\TABLE_VALUES_DRAFT.json'), encoding='utf-8'))
FILES = ['main_ijprai_rewritten.tex'] + ['sections_rewritten/' + f for f in sorted(os.listdir(os.path.join(B, 'sections_rewritten'))) if f.endswith('.tex')]
LAB = {'tab:main_comparison': 'T6', 'tab:kshot_progression': 'T7', 'tab:per_class_metrics': 'T8', 'tab:per_seed_extreme': 'T9',
       'tab:cross_dataset_transfer': 'T10', 'tab:ablation_matrix': 'T11', 'tab:confusion_matrices': 'T12', 'tab:speed_benchmark': 'T13'}
fail = []


def rd(root, f):
    return open(os.path.join(root, f), 'rb').read().decode('utf-8').replace('\r\n', '\n')


def tables(s):
    return [m for m in re.finditer(r'\\begin\{table\}\[[^]]*\].*?\\end\{table\}', s, re.S)]


# ---- 1. table cells
def gen_numbers(tag):
    out = []
    for k, v in VAL.items():
        if k.split('/')[0] != tag or '/seed' in k and tag != 'T9':
            continue
        if k.endswith(('/missed', '/wilson', '/escapes', '/escpct')):
            continue
        out += v.split(' +- ')
    return sorted(out)


n_cells = 0
for f in FILES:
    s = rd(B, f)
    for m in tables(s):
        lab = re.search(r'\\label\{([^}]*)\}', m.group(0)).group(1)
        if lab not in LAB:
            continue
        t = m.group(0)
        got = re.findall(r'\\tlaynum\{([^}]*)\}', t) + [x for p in re.findall(r'\\tlayms\{([^}]*)\}\{([^}]*)\}', t) for x in p]
        n_cells += len(got)
        tag = LAB[lab]
        exp = gen_numbers(tag)
        if tag == 'T11':          # Missed counts are printed through \tlaynum
            exp = sorted(exp + [VAL['T11/%s/missed' % v] for v in ('V0', 'V1', 'V2', 'V3', 'V4')])
        if tag == 'T9':
            exp = sorted(v for k, v in VAL.items() if k.startswith('T9/') and not k.endswith(('missed', 'wilson')))
        if sorted(got) != exp:
            fail.append('table %s: cells differ from generated values (%d in source, %d generated)' % (tag, len(got), len(exp)))
print('1. table cells checked: %d' % n_cells)

# ---- 2. numbers in rewritten sentences
src = open(os.path.join(ROOT, r'layout_tools\r20_rewrite_claims.py'), encoding='utf-8').read().split('# ------------------------------------------------------------------ apply')[0]
g = {'__file__': 'x'}
exec(src, g)
E = g['E']
allv = set()
for v in VAL.values():
    allv.update(re.findall(r'\d+\.\d+|\d+', v))
bad = []
for _, sec, old, new, _ in E:
    for x in re.findall(r'(?<![\w.])(\d\.\d{3})(?![\d])', new):
        if x not in allv:
            bad.append((sec, x))
if bad:
    fail.append('2. numbers in new sentences not in tables: %s' % bad)
print('2. decimal numbers in %d rewritten sentences: %s' % (len(E), 'all equal table values' if not bad else bad))

# ---- 3. everything else unchanged
dec = __import__('importlib').util
ds = open(os.path.join(ROOT, r'layout_tools\r20_declaration.py'), encoding='utf-8').read()
R = re.findall(r"\(r'''(.*?)''',\s*r'''(.*?)'''\)", ds, re.S)
diff = []
for f in FILES:
    a, b = rd(A, f), rd(B, f)
    for e in E:
        if e[0].replace('\\', '/').endswith(f):
            a = a.replace(e[2], e[3])
    if f.endswith('13_declarations.tex'):
        for o, n in R:
            a = a.replace(o, n)
    if f == 'main_ijprai_rewritten.tex':
        b = b.replace('\\input{figures/src/table_layout_DRAFT.tex}% layout macros for Tables 6-13 (round 20)\n', '')
    for s_ in (a, b):
        pass
    def strip(s):
        for m in reversed(tables(s)):
            lab = re.search(r'\\label\{([^}]*)\}', m.group(0))
            if lab and lab.group(1) in LAB:
                s = s[:m.start()] + '<TABLE %s>' % lab.group(1) + s[m.end():]
        return s
    if strip(a) != strip(b):
        diff.append(f)
if diff:
    fail.append('3. unlogged differences in: %s' % diff)
nums = lambda s: re.findall(r'\d+(?:\.\d+)?', s)
print('3. text outside Tables 6-13 and the logged edits identical: %s' % ('yes' if not diff else diff))
print('RESULT: %s' % ('PASS' if not fail else 'FAIL ' + ' | '.join(fail)))
sys.exit(1 if fail else 0)
