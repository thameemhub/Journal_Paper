"""Round 12, Step 1: inventory of every C1-C7 change-label mention in the sources and in the PDF text layers. Read-only.
Usage: python c_label_inventory.py <out.json> <pdf> [<pdf> ...]"""
import glob, io, json, os, re, sys
import fitz

M = r'C:\Journal_Paper\manuscript'
SECT = sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')))
FIGS = sorted(glob.glob(os.path.join(M, 'figures', 'src', '*.tex')))
OTHER = [os.path.join(M, f) for f in ('main_ijprai_rewritten.tex', 'references.bib', 'cmex-tounicode.tex')]
rel = lambda f: os.path.relpath(f, M).replace('\\', '/')

PATTERNS = [
    ('C-label', r'\\textsf\{C[1-7]\}(?:\s*(?:--|-|through|to|and|,)\s*\\textsf\{C[1-7]\})*'),
    ('C-label', r'(?<![A-Za-z_\\${])C[1-7](?![A-Za-z0-9_}])(?:\s*(?:--|-|\u2013|through|to)\s*C[1-7])?'),
    ('Cn', r'\\textsf\{Cn\}|(?<![A-Za-z\\])C\$?n\$?(?![A-Za-z])'),
    ('change marker', r'change[ _]markers?(?:_base|_h)?'),
    ('change map', r'change[ _]map(?:ping)?'),
    ('Change Delta', r'(?:change|architectural)\s+delta'),
    ('New Module (Fig. 3 legend)', r'New Module'),
    ('red marker', r'red markers?'),
    ('numbered marker', r'numbered markers?'),
    ('marker (other)', r'(?<!change[ _])(?<!red )(?<!numbered )(?<!Todo )\bmarkers?\b'),
    ('seven changes', r'seven changes'),
    ('seven synchronized', r'seven synchroni[sz]ed'),
    ('adaptation vectors', r'adaptation vectors?'),
    ('adaptation mechanisms', r'adaptation mechanisms?'),
    ('modification, labeled', r'one modification|modified blocks'),
    ('marker colour name', r'cMarker(?:Red|Fill|Text)'),
]
ENVS = ['table', 'table*', 'tabular', 'tabular*', 'tabularx', 'figure', 'figure*', 'equation', 'equation*', 'align', 'align*', 'algorithm', 'algorithmic',
        'enumerate', 'itemize', 'thebibliography', 'tikzpicture', 'scope']


def env_at(text, pos):
    stack = []
    for m in re.finditer(r'\\(begin|end)\{([a-zA-Z*]+)\}', text[:pos]):
        if m.group(2) not in ENVS:
            continue
        if m.group(1) == 'begin':
            stack.append(m.group(2))
        elif stack and stack[-1] == m.group(2):
            stack.pop()
    return stack


def float_label(text, pos):
    """label of the enclosing figure/table/algorithm, if any"""
    a = max(text.rfind('\\begin{figure', 0, pos), text.rfind('\\begin{table', 0, pos), text.rfind('\\begin{algorithm}', 0, pos))
    if a < 0:
        return ''
    e = re.search(r'\\end\{(figure\*?|table\*?|algorithm)\}', text[a:])
    if not e or a + e.end() < pos:
        return ''
    m = re.search(r'\\label\{([^}]+)\}', text[a:a + e.end()])
    return m.group(1) if m else ''


hits = []
for f in OTHER + SECT + FIGS:
    text = io.open(f, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    taken = []
    for name, rx in PATTERNS:
        for m in re.finditer(rx, text, re.I if name not in ('C-label', 'Cn', 'marker colour name') else 0):
            if any(a <= m.start() < b for a, b in taken):
                continue
            taken.append((m.start(), m.end()))
            line = text.count('\n', 0, m.start()) + 1
            ls = text.rfind('\n', 0, m.start()) + 1
            le = text.find('\n', m.end())
            le = len(text) if le < 0 else le
            src = text[ls:le]
            col = m.start() - ls
            before = src[:col]
            envs = env_at(text, m.start())
            is_comment = bool(re.search(r'(?<!\\)%', before))
            infig = 'figures/src' in rel(f)
            if is_comment:
                kind = 'comment (not printed)'
            elif infig:
                if rel(f).endswith('figstyle.tex'):
                    kind = 'legend (shared macro \\drawUnifiedLegend)' if 'node' in src and ('Cn' in src or 'Change Marker' in src) else 'style definition (not printed)'
                elif re.search(r'Cn\}|Change Marker|Architectural Delta|New Module', src):
                    kind = 'legend'
                elif '\\node' in src:
                    kind = 'figure label'
                else:
                    kind = 'drawing command (colour or style name, not printed)'
            elif re.search(r'\\caption\{', before):
                kind = 'caption'
            elif re.search(r'\\(sub)*section\{[^}]*$', before):
                kind = 'heading'
            elif re.search(r'\\(label|ref)\{[^}]*$', before):
                kind = 'label key (not printed)'
            elif 'enumerate' in envs and re.search(r'\\item\[[^\]]*$', before):
                kind = 'body text (list item label)'
            else:
                kind = 'body text'
            hits.append(dict(file=rel(f), line=line, col=col + 1, pattern=name, match=m.group(0), kind=kind, envs=envs,
                             float=float_label(text, m.start()), context=src[max(0, col - 70):col + len(m.group(0)) + 70].strip()))
hits.sort(key=lambda h: (h['file'], h['line'], h['col']))

# look-alikes that are NOT change labels: ResNet stage names C_1..C_5 in math
alike = []
for f in SECT + FIGS:
    text = io.open(f, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for m in re.finditer(r'\$?C_\{?[1-7]\}?\$?(?:\s*(?:--|through)\s*\$?C_\{?[1-7]\}?\$?)?', text):
        line = text.count('\n', 0, m.start()) + 1
        alike.append(dict(file=rel(f), line=line, match=m.group(0), envs=env_at(text, m.start()),
                          context=text[max(0, m.start() - 50):m.end() + 40].replace('\n', ' ')))

# PDF text layer: change labels are set in a sans-serif font (\textsf); stage names are math italic
pdf = {}
for p in sys.argv[2:]:
    d = fitz.open(p)
    rows = []
    for i, pg in enumerate(d):
        for blk in pg.get_text('dict')['blocks']:
            for ln in blk.get('lines', []):
                spans = ln['spans']
                linetext = ''.join(s['text'] for s in spans)
                for s in spans:
                    for m in re.finditer(r'C[1-7n](?![A-Za-z0-9])', s['text']):
                        sans = bool(re.search(r'Sans|SS\d|CMSS|LMSS', s['font'], re.I))
                        rows.append(dict(page=i + 1, token=m.group(0), font=s['font'], size=round(s['size'], 1), sans=sans,
                                         y=round(ln['bbox'][1]), line=' '.join(linetext.split())[:110]))
        t = ' '.join(pg.get_text().split())
        for name, rx in PATTERNS[3:15]:
            for m in re.finditer(rx, t, re.I):
                rows.append(dict(page=i + 1, token=m.group(0), font='', size=0, sans=None, y=0, phrase=name, line=t[max(0, m.start() - 60):m.end() + 60]))
    pdf[os.path.basename(os.path.dirname(p)) + '/' + os.path.basename(p)] = rows

json.dump(dict(hits=hits, lookalikes=alike, pdf=pdf), io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('source hits: %d' % len(hits))
import collections
print(collections.Counter((h['file'], h['kind']) for h in hits))
print('look-alikes: %d' % len(alike))
for k, rows in pdf.items():
    print(k, 'pdf rows:', len(rows), '| sans C tokens:', sum(1 for r in rows if r.get('sans')), '| non-sans C tokens:', sum(1 for r in rows if r.get('sans') is False))
