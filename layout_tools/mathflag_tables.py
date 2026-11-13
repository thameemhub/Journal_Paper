"""Flag 2 diagnosis: turn the JSON written by mathflag_diagnose.py / mathflag_source_scan.py into Markdown tables.
Usage: python mathflag_tables.py <extract_dir>   -> writes <extract_dir>/fragments/*.md"""
import sys, os, json, re, collections

E = sys.argv[1]
F = os.path.join(E, 'fragments')
os.makedirs(F, exist_ok=True)
S = json.load(open(os.path.join(E, 'summary.json'), encoding='utf-8'))
T = {t: json.load(open(os.path.join(E, 'tokens_%s.json' % t), encoding='utf-8')) for t in ('pymupdf', 'pdfminer', 'pdftotext')}
SRC = json.load(open(os.path.join(E, 'source_scan.json'), encoding='utf-8'))
CLASSES = [('a', 'Greek letter + Latin letter in one token'), ('G', 'Greek letter, no Latin letter in the token (not mixed)'),
           ('b', 'Math alphanumeric symbol U+1D400-1D7FF'), ('c', 'Unmapped operator or delimiter'),
           ('d', 'Ligature mismapping'), ('e', 'Greek outside math'), ('f', 'Other')]


def esc(s):
    return str(s).replace('|', '\\|').replace('`', "'")


def code(s):
    return '`' + str(s).replace('|', '\\|').replace('`', "'") + '`' if s != '' else ''


def pages(d):
    return ', '.join('%s' % p if n == 1 else '%s (x%d)' % (p, n) for p, n in sorted(d.items(), key=lambda t: int(t[0])))


def short(f):
    return f.replace('sections_rewritten/', '').replace('figures/src/', '')


w = lambda name, txt: open(os.path.join(F, name), 'w', encoding='utf-8', newline='\n').write(txt)

# ---- class counts
o = ['| Class | What it is | PyMuPDF | pdfminer.six | pdftotext | Pages (PyMuPDF) |', '|---|---|---|---|---|---|']
for k, d in CLASSES:
    row = [S[t]['by_class'].get(k, 0) for t in ('pymupdf', 'pdfminer', 'pdftotext')]
    if k in ('c', 'e'):
        row[2] = '%s (no font data; see text)' % row[2]
    o.append('| %s | %s | %s | %s | %s | %s |' % (('(%s)' % k) if k != 'G' else 'Greek only', d, row[0], row[1], row[2],
                                                 pages(S['pymupdf']['by_class_page'].get(k, {})) or 'none'))
w('class_counts.md', '\n'.join(o) + '\n')

# ---- per page
allp = sorted({int(p) for t in ('pymupdf', 'pdfminer') for k in S[t]['by_class_page'] for p in S[t]['by_class_page'][k]})
o = ['| Page | (a) | Greek only | (c) PyMuPDF / pdfminer | (d) | (f) PyMuPDF / pdfminer |', '|---|---|---|---|---|---|']
for p in allp:
    g = lambda t, k: S[t]['by_class_page'].get(k, {}).get(str(p), 0)
    o.append('| %d | %s | %s | %s / %s | %s | %s / %s |' % (p, g('pymupdf', 'a') or '', g('pymupdf', 'G') or '', g('pymupdf', 'c'),
                                                           g('pdfminer', 'c'), g('pymupdf', 'd') or '', g('pymupdf', 'f'), g('pdfminer', 'f')))
o.append('| **Total** | %d | %d | %d / %d | %d | %d / %d |' % tuple(
    S[t]['by_class'].get(k, 0) for t, k in (('pymupdf', 'a'), ('pymupdf', 'G'), ('pymupdf', 'c'), ('pdfminer', 'c'), ('pymupdf', 'd'),
                                            ('pymupdf', 'f'), ('pdfminer', 'f'))))
w('per_page.md', '\n'.join(o).replace(' 0 / 0 ', '  ') + '\n')


# ---- full token table
def sub(r):
    d = r['detail']
    return '; '.join(d.get('a_sub', []) + d.get('c_why', []) + d.get('f_why', []))


def loc(r):
    s = r.get('source') or {}
    if not s.get('file'):
        return ''
    t = '%s:%s' % (short(s['file']), s['line'])
    return t


def where(r):
    s = r.get('source') or {}
    t = s.get('where', '')
    if s.get('ops'):
        t += '; large operators in this source: ' + ' '.join(code(x) for x in s['ops'].split())
    if s.get('note'):
        t += ' [' + s['note'].replace('sections_rewritten/', '').replace('figures/src/', '') + ']'
    return t


def table(rows, start=1):
    o = ['| # | Page | Token | Code points | Font @ size (pt) | Class | Source file:line | Location |', '|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(rows, start):
        cl = ', '.join(('(%s)' % c) if c != 'G' else 'Greek only' for c in r['classes'])
        if sub(r):
            cl += ': ' + sub(r)
        cps = r['cps'] + ((' + cid ' + ','.join(map(str, r['cids']))) if r['cids'] else '')
        o.append('| %d | %d | %s | %s | %s | %s | %s | %s |' % (i, r['page'], code(r['token']), cps, esc(', '.join(r['fonts'])), esc(cl),
                                                               esc(loc(r)), where(r).replace('|', '\\|') if '`' not in where(r) else where(r)))
    return '\n'.join(o) + '\n'


w('tokens_pymupdf.md', table(T['pymupdf']))
# pdfminer rows that have no identical (page, token) partner in PyMuPDF
ca = collections.Counter((r['page'], r['token']) for r in T['pymupdf'])
diff = []
for r in T['pdfminer']:
    k = (r['page'], r['token'])
    if ca[k] > 0:
        ca[k] -= 1
    else:
        diff.append(r)
w('tokens_pdfminer_diff.md', table(diff))
cb = collections.Counter((r['page'], r['token']) for r in T['pdfminer'])
only_a = []
for r in T['pymupdf']:
    k = (r['page'], r['token'])
    if cb[k] > 0:
        cb[k] -= 1
    else:
        only_a.append(r)
w('tokens_pymupdf_only.md', table(only_a))
# pdftotext: tokens whose class set differs in count from PyMuPDF, listed compactly
ct = collections.Counter((r['page'], r['token']) for r in T['pymupdf'])
dt = []
for r in T['pdftotext']:
    k = (r['page'], r['token'])
    if ct[k] > 0:
        ct[k] -= 1
    else:
        dt.append(r)
o = ['| Page | Token (pdftotext) | Code points | Class | Line as extracted |', '|---|---|---|---|---|']
for r in dt:
    o.append('| %d | %s | %s | %s | %s |' % (r['page'], code(r['token']), r['cps'], ', '.join(r['classes']), code(r['line'][:90])))
w('tokens_pdftotext_diff.md', '\n'.join(o) + '\n')

# ---- CMEX glyphs (pdfminer view gives the character code)
SLOTCMD = {'uniondisplay': r'\bigcup (display)', 'summationdisplay': r'\sum (display)', 'summationtext': r'\sum (text size)',
           'tildewide': r'\widetilde', 'bracketleftBigg': r'\left[ (tall)', 'bracketrightBigg': r'\right] (tall)',
           'vextenddouble': r'\left\| ... \right\| extension piece', 'parenleftbigg': r'\left( (tall)',
           'parenrightbigg': r'\right) (tall)', 'radicalbigg': r'\sqrt (tall)'}
rows = collections.defaultdict(lambda: dict(n=0, pages=collections.Counter(), where=set()))
for r in T['pdfminer']:
    for x in r.get('cmex', []):
        d = rows[(x['code'], x['slot'], x['text'])]
        d['n'] += 1; d['pages'][str(r['page'])] += 1
        d['where'].add((r.get('source') or {}).get('where', '').split(' (text inside')[0].replace(' (display)', ''))
o = ['| CMEX10/CMEX9 slot | Glyph (standard cmex encoding) | LaTeX construct | Count | Pages | Where | PyMuPDF | pdfminer.six | pdftotext |',
     '|---|---|---|---|---|---|---|---|---|']
for (c, slot, text), d in sorted(rows.items(), key=lambda t: -t[1]['n']):
    o.append('| 0x%02X | %s | %s | %d | %s | %s | U+FFFD | %s | dropped |' % (c, slot, code(SLOTCMD.get(slot, '?')), d['n'], pages(d['pages']),
                                                                         esc('; '.join(sorted(d['where']))), code(text)))
o.append('| | | **Total** | **%d** | | | | | |' % sum(d['n'] for d in rows.values()))
w('cmex.md', '\n'.join(o) + '\n')

# ---- Greek symbols
MEAN = {
    0x3B1: ('alpha', 'Per-channel gain factor of the photometric perturbation in sample synthesis (`\\alpha_c`, drawn from U(0.8, 1.2)).'),
    0x3B2: ('beta', 'Two uses: salt-and-pepper noise fraction in sample synthesis (`\\beta`, range 0.0-0.02); EMA decay rate (`\\beta_{\\mathrm{EMA}}` = 0.999).'),
    0x3B3: ('gamma', 'Confidence threshold: `\\gamma_{\\mathrm{conf}}` (candidate threshold) and `\\gamma_{\\mathrm{conf}}^*` / `\\gamma^*` (selected operating threshold, 0.60).'),
    0x3B7: ('eta', 'Learning rate: `\\eta_{\\mathrm{base}}` (0.005, base training), `\\eta_{\\mathrm{head}}` (0.001), `\\eta_{\\mathrm{body}}` (0.0001), plain `\\eta` in Algorithm 1.'),
    0x3B8: ('theta', 'Detector weights: `\\theta`, adapted weights `\\theta^*`, frozen teacher weights `\\theta_{\\mathrm{base}}`; also the index of the gradient `\\nabla_\\theta`.'),
    0x3BB: ('lambda', 'Loss weights: `\\lambda_d` (hint-distillation weight, 10.0) and `\\lambda_t` (triplet weight, 0.5).'),
    0xB5: ('mu', 'Empirical mean over the three support seeds (`\\mu`).'),
    0x3C1: ('rho', 'Base-class retention ratio (`\\rho_{\\mathrm{base}}`).'),
    0x3C3: ('sigma', 'Two uses: Gaussian-noise standard deviation in sample synthesis; sample standard deviation over seeds.'),
    0x3C4: ('tau', 'IoU matching threshold (`\\tau` = 0.50, 0.75, range 0.50-0.95).'),
}
o = ['| Symbol | LaTeX | Meaning in the paper | Count | Pages | Where (equation, figure, table, algorithm, or inline) | Extracts as (all three tools) | Token forms in the text layer (PyMuPDF) |',
     '|---|---|---|---|---|---|---|---|']
for cp, (name, mean) in MEAN.items():
    key = 'U+%04X' % cp
    inv = S['pymupdf']['nonascii'].get(key, dict(n=0, pages={}))
    same = all(S[t]['nonascii'].get(key, {}).get('n') == inv['n'] for t in ('pdfminer', 'pdftotext'))
    forms, wh = collections.Counter(), collections.Counter()
    for r in T['pymupdf']:
        if key in r['cps'].split():
            forms[r['token'].strip('.,;()[]')] += 1
            s = r.get('source') or {}
            x = s.get('where', '')
            x = re.sub(r' \(display\)| \(text inside the included figure PDF\)', '', x)
            x = re.sub(r'^inline math, (paragraph|list item), Sec\. ".*"$', 'inline', x)
            x = re.sub(r' \(row.*\)$', '', x)
            wh[x] += 1
    order = sorted(wh.items(), key=lambda t: (t[0] == 'inline', t[0]))
    o.append('| %s | %s | %s | %d | %s | %s | U+%04X %s%s | %s |' % (
        chr(cp), code('\\' + name), mean, inv['n'], pages(inv['pages']),
        esc('; '.join('%s%s' % (k, '' if n == 1 else ' (x%d)' % n) for k, n in order)), cp,
        S['pymupdf']['nonascii'].get(key, {}).get('name', ''), '' if same else ' (tools differ)',
        ', '.join('%s x%d' % (code(k), n) if n > 1 else code(k) for k, n in forms.most_common())))
w('greek.md', '\n'.join(o) + '\n')

# ---- Greek constructs in source
c = collections.defaultdict(list)
for x in SRC['greek_occurrences']:
    if x['file'].endswith('notation.tex'):
        continue
    c[(x['greek'], x['construct'])].append('%s:%d' % (short(x['file']), x['line']))
o = ['| Letter | Construct in source | Uses | Source lines |', '|---|---|---|---|']
for (g, k), v in sorted(c.items()):
    vv = collections.Counter(v)
    o.append('| %s | %s | %d | %s |' % (g, code(k), len(v), ', '.join(a if n == 1 else '%s (x%d)' % (a, n) for a, n in vv.items())))
w('greek_source.md', '\n'.join(o) + '\n')

# ---- non-ASCII inventory, three tools
keys = sorted(set().union(*[S[t]['nonascii'].keys() for t in ('pymupdf', 'pdfminer', 'pdftotext')]))
o = ['| Code point | Char | Name | PyMuPDF | pdfminer.six | pdftotext |', '|---|---|---|---|---|---|']
for k in keys:
    v = [S[t]['nonascii'].get(k, {}).get('n', 0) for t in ('pymupdf', 'pdfminer', 'pdftotext')]
    nm = next(S[t]['nonascii'][k] for t in ('pymupdf', 'pdfminer', 'pdftotext') if k in S[t]['nonascii'])
    o.append('| %s | %s | %s | %d | %d | %d |' % (k, nm['char'] if k != 'U+0338' else '(combining)', nm['name'].lower(), v[0], v[1], v[2]))
w('nonascii.md', '\n'.join(o) + '\n')

# ---- fonts without ToUnicode
o = ['| Font (subset) | Type | ToUnicode map | Pages |', '|---|---|---|---|']
fam = collections.defaultdict(lambda: [0, 0])
for line in open(os.path.join(E, 'fonts.tsv'), encoding='utf-8').read().splitlines()[1:]:
    xref, base, typ, enc, tu, pg = line.split('\t')
    fam[re.sub(r'^[A-Z]{6}\+', '', base).split('-')[0].rstrip('0123456789')][0 if tu == 'True' else 1] += 1
    if tu != 'True':
        o.append('| %s | %s | none | %s |' % (base, typ, pg))
w('fonts_no_tounicode.md', '\n'.join(o) + '\n')
print('fragments written to', F)
print('font families (with map, without):', dict(fam))
print('pdfminer-only rows', len(diff), 'pymupdf-only rows', len(only_a), 'pdftotext-diff rows', len(dt))
