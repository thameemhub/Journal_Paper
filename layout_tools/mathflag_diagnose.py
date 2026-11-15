"""Flag 2 ("replaced characters") diagnosis: token-level text-layer analysis. Read-only on PDF and sources.

Usage: python mathflag_diagnose.py <pdf> <synctex.gz> <aux> <out_dir> [label]

Extracts the text layer with PyMuPDF (rawdict) and pdfminer.six (through pdfplumber) and, for counts only,
pdftotext. Every whitespace-delimited token that mixes scripts or contains Greek, a mathematical alphanumeric
symbol, U+FFFD, a private-use code point, an unmapped (cid:N) glyph, a presentation-form ligature, or a
CMEX glyph that extracts as ASCII is listed with page, code points, fonts and source location (SyncTeX).
Writes tokens_<tool>.json, tokens_<tool>.tsv, fonts.tsv, summary.json and fragments.md into <out_dir>.
"""
import sys, os, re, gzip, json, collections, subprocess, unicodedata
import fitz, pdfplumber

PDF, SYNC, AUX, OUT = sys.argv[1:5]
LABEL = sys.argv[5] if len(sys.argv) > 5 else 'tectonic'
M = r'C:\Journal_Paper\manuscript'
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- character classes
MATH_FONT = re.compile(r'(?:^|\+)(CMMI|CMSY|CMEX|CMR|CMBX|CMMIB|CMBSY|MSAM|MSBM|EUFM|EUSM|RSFS|LASY)\d*', re.I)
CMEX = re.compile(r'CMEX', re.I)
CMEX_SLOT = {0x00: 'parenleftbig', 0x01: 'parenrightbig', 0x02: 'bracketleftbig', 0x03: 'bracketrightbig',
             0x08: 'braceleftbig', 0x09: 'bracerightbig', 0x0C: 'vextendsingle', 0x0D: 'vextenddouble',
             0x10: 'parenleftBig', 0x11: 'parenrightBig', 0x12: 'parenleftbigg', 0x13: 'parenrightbigg',
             0x14: 'bracketleftbigg', 0x15: 'bracketrightbigg', 0x1A: 'braceleftbigg', 0x1B: 'bracerightbigg',
             0x20: 'parenleftBigg', 0x21: 'parenrightBigg', 0x22: 'bracketleftBigg', 0x23: 'bracketrightBigg',
             0x28: 'braceleftBigg', 0x29: 'bracerightBigg', 0x50: 'summationtext', 0x51: 'producttext',
             0x53: 'uniontext', 0x54: 'intersectiontext', 0x58: 'summationdisplay', 0x59: 'productdisplay',
             0x5B: 'uniondisplay', 0x5C: 'intersectiondisplay', 0x62: 'hatwide', 0x63: 'hatwider',
             0x64: 'hatwidest', 0x65: 'tildewide', 0x66: 'tildewider', 0x67: 'tildewidest',
             0x68: 'bracketleftBig', 0x69: 'bracketrightBig', 0x6E: 'braceleftBig', 0x6F: 'bracerightBig',
             0x70: 'radicalbig', 0x71: 'radicalBig', 0x72: 'radicalbigg', 0x73: 'radicalBigg'}


def cname(cp):
    try:
        return unicodedata.name(chr(cp))
    except ValueError:
        return ''


def kinds(cp):
    """Set of properties of one code point."""
    k = set()
    n = cname(cp)
    cat = unicodedata.category(chr(cp))
    if 0x370 <= cp <= 0x3FF or 0x1F00 <= cp <= 0x1FFF:
        k.add('greek')
    elif 0xFB00 <= cp <= 0xFB06:
        k.add('lig'); k.add('latin')
    elif n.startswith('LATIN') and cat[0] == 'L':
        k.add('latin')
    elif 0x400 <= cp <= 0x52F:
        k.add('cyrillic')
    elif 0x1D400 <= cp <= 0x1D7FF:
        k.add('mathalnum')
    elif cp == 0xFFFD:
        k.add('fffd')
    elif 0xE000 <= cp <= 0xF8FF or cp >= 0xF0000:
        k.add('pua')
    elif cp == 0xB5:
        k.add('micro')
    elif 0x2100 <= cp <= 0x214F and cat[0] == 'L':
        k.add('letterlike')
    elif cat in ('Lm', 'Sk') and cp > 0x7F:
        k.add('modifier')
    elif cat == 'Mn':
        k.add('combining')
    elif cat[0] == 'L' and cp > 0x7F:
        k.add('otherletter')
    if cat in ('Cc', 'Cf', 'Cn') and cp not in (9, 10, 13):
        k.add('control')
    return k


# ---------------------------------------------------------------- SyncTeX
K = 72.0 / 72.27 / 65536
tagfile, spages, cur = {}, {}, None
for l in (gzip.open(SYNC, 'rt', encoding='latin-1') if os.path.isfile(SYNC) else []):  # pass '-' when there is no SyncTeX file
    l = l.rstrip('\n')
    if l.startswith('Input:'):
        _, t, p = l.split(':', 2)
        tagfile[int(t)] = p
    elif l.startswith('{'):
        cur = int(l[1:]); spages[cur] = dict(pt=[], box=[])
    elif l.startswith('}'):
        cur = None
    elif cur and l and l[0] in '[(xkg$rh':
        m = re.match(r'(.)(\d+),(\d+):(-?\d+),(-?\d+)(?::(-?\d+)(?:,(-?\d+),(-?\d+))?)?', l)
        if not m:
            continue
        k, tag, line = m.group(1), int(m.group(2)), int(m.group(3))
        h, v = int(m.group(4)) * K, int(m.group(5)) * K
        if k in '[(' or (k == 'h' and m.group(7)):
            W, H, D = (int(m.group(i) or 0) * K for i in (6, 7, 8))
            if W > 0:
                spages[cur]['box'].append((tag, line, h, v, W, H, D))
        else:
            spages[cur]['pt'].append((k, tag, line, h, v))


def relfile(tag):
    p = tagfile.get(tag, '')
    p = p.replace('\\', '/')
    i = p.lower().find('manuscript/')
    if i >= 0:
        return p[i + len('manuscript/'):]
    parts = [x for x in p.split('/') if x not in ('', '.')]
    for k in range(len(parts)):  # a build made from a copy of the manuscript: match the longest suffix that exists
        cand = '/'.join(parts[k:])
        if os.path.isfile(os.path.join(M, cand)):
            return cand
    return os.path.basename(p) or '(bundle file)'


def sync_lookup(page, x, y):
    """Return (file, line, method) for the baseline origin (x, y) of a character."""
    sp = spages.get(page)
    if not sp:
        return None
    # 1. bracketing pair of math-shift nodes
    dollars = [n for n in sp['pt'] if n[0] == '$']
    best = None
    for i in range(len(dollars) - 1):
        a, b = dollars[i], dollars[i + 1]
        if abs(a[4] - b[4]) < 0.3 and a[3] - 0.6 <= x <= b[3] + 0.6 and abs(a[4] - y) <= 7.5 and b[3] > a[3]:
            d = abs(a[4] - y)
            if best is None or d < best[0]:
                best = (d, a)
    if best:
        return relfile(best[1][1]), best[1][2], 'math-shift pair'
    # 2. nearest node on the same baseline
    cand = [(abs(n[3] - x), n) for n in sp['pt'] if abs(n[4] - y) <= 1.0]
    if cand:
        d, n = min(cand, key=lambda t: t[0])
        if d <= 40:
            return relfile(n[1]), n[2], 'nearest node on baseline'
    # 3. smallest containing hbox
    boxes = [b for b in sp['box'] if b[2] - 1 <= x <= b[2] + b[4] + 1 and b[3] - b[5] - 1 <= y <= b[3] + b[6] + 1]
    if boxes:
        b = min(boxes, key=lambda b: b[4] * (b[5] + b[6] + 0.01))
        return relfile(b[0]), b[1], 'enclosing box'
    cand = [((n[3] - x) ** 2 + (n[4] - y) ** 2, n) for n in sp['pt']]
    if cand:
        d, n = min(cand, key=lambda t: t[0])
        return relfile(n[1]), n[2], 'nearest node (%.0f pt away)' % d ** 0.5
    return None


# ---------------------------------------------------------------- source model
labels = {}
for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{(\d+)\}', open(AUX, encoding='utf-8', errors='replace').read()):
    labels[m.group(1)] = (m.group(2), int(m.group(3)))
_src = {}
ENVS = ('equation', 'align', 'eqnarray', 'multline', 'gather', 'table', 'figure', 'algorithm', 'tabular', 'tabularx',
        'itemize', 'enumerate', 'abstract', 'thebibliography')


def src(file):
    if file in _src:
        return _src[file]
    p = os.path.join(M, file)
    if not os.path.isfile(p):
        _src[file] = None
        return None
    lines = open(p, encoding='utf-8', errors='replace').read().split('\n')
    stack, info, sec = [], [], ''
    for i, l in enumerate(lines, 1):
        body = re.sub(r'(?<!\\)%.*', '', l)
        for m in re.finditer(r'\\(begin|end)\{(\w+)\*?\}', body):
            if m.group(2) in ENVS:
                if m.group(1) == 'begin':
                    stack.append([m.group(2), i, None])
                elif stack and stack[-1][0] == m.group(2):
                    stack[-1][2] = i
                    stack.pop()
        ms = re.search(r'\\(?:sub)*section\*?\{([^}]*)\}', body)
        if ms:
            sec = ms.group(1)
        info.append(([s for s in stack], sec))
    # second pass so that the line of \end still belongs to the env and labels are attached
    envs = []
    stack = []
    for i, l in enumerate(lines, 1):
        body = re.sub(r'(?<!\\)%.*', '', l)
        for m in re.finditer(r'\\(begin|end)\{(\w+)\*?\}', body):
            if m.group(2) in ENVS:
                if m.group(1) == 'begin':
                    stack.append(dict(env=m.group(2), a=i, b=None, label=None, labels=[]))
                elif stack and stack[-1]['env'] == m.group(2):
                    e = stack.pop(); e['b'] = i; envs.append(e)
        for m in re.finditer(r'\\label\{([^}]*)\}', body):
            for e in reversed(stack):
                if e['env'] in ('equation', 'align', 'eqnarray', 'multline', 'gather', 'table', 'figure', 'algorithm'):
                    e['labels'].append((i, m.group(1)))
                    # a figure's own label is the last one (subfigure labels come first)
                    if e['env'] == 'figure' or not e['label']:
                        e['label'] = m.group(1)
                    break
    secs = [s for _, s in info]
    _src[file] = dict(lines=lines, envs=envs, secs=secs)
    return _src[file]


GREEK_CMD = {0x3B1: 'alpha', 0x3B2: 'beta', 0x3B3: 'gamma', 0x3B4: 'delta', 0x3B5: 'epsilon', 0x3F5: 'epsilon',
             0x3B6: 'zeta', 0x3B7: 'eta', 0x3B8: 'theta', 0x3B9: 'iota', 0x3BA: 'kappa', 0x3BB: 'lambda',
             0x3BC: 'mu', 0xB5: 'mu', 0x3BD: 'nu', 0x3BE: 'xi', 0x3C0: 'pi', 0x3C1: 'rho', 0x3C3: 'sigma',
             0x3C4: 'tau', 0x3C5: 'upsilon', 0x3C6: 'phi', 0x3D5: 'phi', 0x3C7: 'chi', 0x3C8: 'psi', 0x3C9: 'omega',
             0x393: 'Gamma', 0x394: 'Delta', 0x398: 'Theta', 0x39B: 'Lambda', 0x39E: 'Xi', 0x3A0: 'Pi',
             0x3A3: 'Sigma', 0x3A6: 'Phi', 0x3A8: 'Psi', 0x3A9: 'Omega', 0x3D1: 'vartheta', 0x3C2: 'varsigma'}
# notation.tex macros that expand to a Greek letter
MACRO_GREEK = {'theta': ['thetabase', 'thetat'], 'lambda': ['lambdad', 'lambdat'], 'gamma': ['gammaconf']}
BIGOPS = r'\\(?:sum|prod|bigcup|bigcap|widetilde|widehat|Big+[lrm]?|big+[lrm]?|left|right|sqrt|frac|dfrac|int)(?![A-Za-z])'
LIG_WORD = None


def cmd_regex(cp):
    c = GREEK_CMD.get(cp)
    if not c:
        return None
    names = [c] + MACRO_GREEK.get(c, [])
    return re.compile(r'\\(?:' + '|'.join(names) + r')(?![A-Za-z])')


def describe(file, line, trig_cp, method, in_figure, page_files):
    """Refine a SyncTeX (file, line) to the source line holding the construct, and describe its context."""
    s = src(file)
    if s is None:
        return dict(file=file, line=line, where='(file outside manuscript sources)', src='', note='', fig_src='', ops='')
    L = s['lines']
    line = max(1, min(line, len(L)))
    rx = cmd_regex(trig_cp) if trig_cp is not None else None
    note = ''
    use = line
    enc0 = [e for e in s['envs'] if e['a'] <= line <= (e['b'] or line)]
    fig0 = next((e for e in enc0 if e['env'] == 'figure'), None)
    graphic = fig0 is not None and (in_figure is True or (in_figure is None and method != 'math-shift pair'
                                                          and method != 'nearest node on baseline'))
    if graphic:
        # text that belongs to an included figure PDF: nearest \includegraphics at or before the SyncTeX line
        inc = None
        for j in range(line, fig0['a'] - 1, -1):
            mg = re.search(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}', L[j - 1])
            if mg:
                inc = (j, mg.group(1)); break
        if inc is None:
            for j in range(line, (fig0['b'] or line) + 1):
                mg = re.search(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}', L[j - 1])
                if mg:
                    inc = (j, mg.group(1)); break
        num = labels.get(fig0['label'], ('?',))[0] if fig0['label'] else '?'
        if inc:
            sub = [lb for (j, lb) in fig0['labels'] if j > inc[0] and lb != fig0['label']]
            if sub and sub[0] in labels:
                num = labels[sub[0]][0]
        fig_src, fig_lines = '', ''
        if inc:
            base = os.path.splitext(os.path.basename(inc[1]))[0]
            cand = 'figures/src/%s.tex' % base
            if os.path.isfile(os.path.join(M, cand)):
                fig_src = cand
                if rx is not None:
                    fl = open(os.path.join(M, cand), encoding='utf-8', errors='replace').read().split('\n')
                    hits = [k for k, t in enumerate(fl, 1) if rx.search(re.sub(r'(?<!\\)%.*', '', t))]
                    fig_lines = ','.join(map(str, hits))
            return dict(file=file, line=inc[0], where='Fig. %s graphic (text inside the included figure PDF)' % num,
                        note=('figure source %s%s' % (fig_src, (' L' + fig_lines) if fig_lines else '')) if fig_src else '',
                        fig_src=fig_src, ops='', src=L[inc[0] - 1].strip()[:300])
    if rx is not None and not rx.search(L[line - 1]):
        hit = None
        # inside a display equation, look within that equation first (SyncTeX often reports its last line)
        eq0 = next((e for e in enc0 if e['env'] in ('equation', 'align', 'eqnarray', 'multline', 'gather')), None)
        if eq0:
            inside = [j for j in range(eq0['a'], (eq0['b'] or eq0['a']) + 1) if rx.search(L[j - 1])]
            if inside:
                hit = min(inside, key=lambda j: abs(j - line))
        for d in range(1, 25):
            if hit:
                break
            for j in (line - d, line + d):
                if 1 <= j <= len(L) and rx.search(L[j - 1]):
                    hit = j; break
        if hit:
            use = hit
            note = 'SyncTeX line %d; construct on nearest line %d' % (line, hit)
        else:
            # paragraph that ends on this page in another file (SyncTeX reported the file read next)
            alt = []
            for f2, lines2 in page_files.items():
                s2 = src(f2)
                if f2 == file or s2 is None:
                    continue
                for j, t in enumerate(s2['lines'], 1):
                    if rx.search(t) and any(abs(j - q) <= 3 for q in lines2):
                        alt.append((f2, j))
            if len(alt) >= 1:
                note = 'SyncTeX gave %s:%d; construct found in %s:%d (same page)' % (file, line, alt[0][0], alt[0][1])
                return describe(alt[0][0], alt[0][1], trig_cp, 'math-shift pair', False, {}) | dict(note=note)
            note = 'SyncTeX line %d; command not found nearby' % line
    enc = [e for e in s['envs'] if e['a'] <= use <= (e['b'] or use)]
    enc.sort(key=lambda e: e['a'])
    txt = L[use - 1]
    kinds_ = [e['env'] for e in enc]

    def num(e, word):
        if e['label'] and e['label'] in labels:
            return '%s %s' % (word, labels[e['label']][0])
        return word + ' ?'
    eq = next((e for e in enc if e['env'] in ('equation', 'align', 'eqnarray', 'multline', 'gather')), None)
    tab = next((e for e in enc if e['env'] == 'table'), None)
    fig = next((e for e in enc if e['env'] == 'figure'), None)
    alg = next((e for e in enc if e['env'] == 'algorithm'), None)
    in_caption = bool(re.search(r'\\caption', txt))
    ops = ''
    if eq:
        where = num(eq, 'Eq.') + ' (display)'
        txt = ' '.join(t.strip() for t in L[eq['a'] - 1:(eq['b'] or eq['a'])])
        if rx is None:
            use = eq['a']
            note = 'source lines %d-%d' % (eq['a'], eq['b'] or eq['a'])
    elif tab:
        if in_caption:
            where = num(tab, 'Table') + ' caption'
        elif re.search(r'\\tablenote', txt):
            where = num(tab, 'Table') + ' note'
        else:
            first = re.sub(r'\\[a-zA-Z]+|[{}$]', '', txt.split('&')[0]).strip()[:40]
            col = 0
            if rx is not None:
                mm = rx.search(txt)
                col = txt[:mm.start()].count('&') + 1 if mm else 0
            where = num(tab, 'Table') + ' cell (row "%s", column %d)' % (first, col)
    elif fig:
        where = num(fig, 'Fig.') + ' caption'
    elif alg:
        where = num(alg, 'Algorithm') + ' line'
    elif 'abstract' in kinds_:
        where = 'Abstract, inline math'
    elif any(k in kinds_ for k in ('itemize', 'enumerate')):
        where = 'inline math, list item, Sec. "%s"' % s['secs'][use - 1]
    else:
        where = 'inline math, paragraph, Sec. "%s"' % s['secs'][use - 1]
    if rx is None:
        ops = ' '.join(sorted(set(re.findall(BIGOPS, txt))))
        where = where.replace('inline math, ', '')
    return dict(file=file, line=use, where=where, note=note, fig_src='', ops=ops, src=txt.strip()[:600],
                is_eq=bool(eq), eq_labelled=bool(eq and eq['label']))


# ---------------------------------------------------------------- tokenisers
def char_kinds(ch):
    return set().union(*[kinds(c) for c in ch['cp']]) if ch['cp'] else set()


def classify(chars, have_fonts=True):
    ks = [char_kinds(ch) for ch in chars]
    allk = set().union(*ks) if ks else set()
    cls, detail = [], {}
    has_latin = 'latin' in allk
    cmex_stray = [ch for ch in chars if have_fonts and CMEX.search(ch['font'] or '') and
                  (ch.get('cid') is not None or all(c < 0x80 or c == 0xFFFD for c in ch['cp']))]
    greek_idx = [i for i, k in enumerate(ks) if 'greek' in k]
    if greek_idx and has_latin:
        cls.append('a')
        sub = set()
        if have_fonts:
            for i in greek_idx:
                g = chars[i]
                near = False
                for j in (i - 1, i + 1):
                    if 0 <= j < len(chars) and 'latin' in ks[j]:
                        near = True
                        o = chars[j]
                        if o['size'] < g['size'] - 0.6:
                            sub.add('Greek base + Latin subscript/superscript')
                        elif o['size'] > g['size'] + 0.6:
                            sub.add('Greek as subscript/superscript of Latin')
                        else:
                            sub.add('same-size neighbour')
                if not near:
                    sub.add('separated by a non-letter (bracket, operator)')
        detail['a_sub'] = sorted(sub)
    elif greek_idx or 'micro' in allk:
        cls.append('G')  # Greek letter (or the micro sign that \mu extracts as) with no Latin letter in the token
    if 'mathalnum' in allk:
        cls.append('b')
    if 'fffd' in allk or 'pua' in allk or cmex_stray or any(ch.get('cid') is not None for ch in chars):
        cls.append('c')
        why = []
        if 'fffd' in allk: why.append('U+FFFD')
        if 'pua' in allk: why.append('private-use code point')
        if any(ch.get('cid') is not None for ch in chars): why.append('(cid:N), no mapping')
        if any(ch.get('cid') is None and all(c < 0x80 for c in ch['cp']) for ch in cmex_stray): why.append('CMEX glyph read as ASCII')
        detail['c_why'] = why
    if 'lig' in allk:
        cls.append('d')
    if have_fonts and any(not MATH_FONT.search(chars[i]['font'] or '') for i in greek_idx):
        cls.append('e')
    other = []
    if 'cyrillic' in allk or 'otherletter' in allk:
        other.append('non-Latin, non-Greek letter')
    if 'letterlike' in allk and has_latin:
        other.append('letter-like symbol + Latin')
    if 'micro' in allk and has_latin:
        other.append('micro sign + Latin')
    if ('modifier' in allk or 'combining' in allk) and has_latin:
        other.append('math accent as spacing character + Latin')
    if 'control' in allk:
        other.append('control/format character')
    if other:
        cls.append('f')
        detail['f_why'] = other
    return cls, detail


TRIG = {'greek', 'micro', 'mathalnum', 'fffd', 'pua', 'lig', 'letterlike', 'modifier', 'combining', 'cyrillic', 'otherletter'}


def tok_record(tool, page, chars, linetext, have_fonts=True, in_figure=None):
    text = ''.join(ch['text'] for ch in chars)
    cls, detail = classify(chars, have_fonts)
    if not cls:
        return None
    trig = None
    for ch in chars:
        if char_kinds(ch) & TRIG or ch.get('cid') is not None or \
                (have_fonts and CMEX.search(ch['font'] or '') and all(c < 0x80 for c in ch['cp'])):
            trig = ch
            break
    trig = trig or chars[0]
    fonts = []
    for ch in chars:
        f = '%s@%.1f' % (re.sub(r'^[A-Z]{6}\+', '', ch['font'] or '?'), ch['size'])
        if have_fonts and f not in fonts:
            fonts.append(f)
    cmex = []
    for ch in chars:
        if have_fonts and CMEX.search(ch['font'] or ''):
            code = ch.get('cid') if ch.get('cid') is not None else (ch['cp'][0] if ch['cp'] and ch['cp'][0] < 0x100 else None)
            cmex.append(dict(text=ch['text'], code=code, slot=CMEX_SLOT.get(code, '?') if code is not None else '?'))
    return dict(tool=tool, page=page, token=text, cps=' '.join('U+%04X' % c for ch in chars for c in ch['cp']),
                cids=[ch.get('cid') for ch in chars if ch.get('cid') is not None],
                fonts=fonts, classes=cls, detail=detail, x=round(trig['x'], 1), y=round(trig['y'], 1),
                trig_cp=(trig['cp'][0] if trig['cp'] else None), trig_font=re.sub(r'^[A-Z]{6}\+', '', trig['font'] or '?'),
                in_figure=in_figure, cmex=cmex, line=linetext[:200])


INV = dict(pymupdf=collections.defaultdict(lambda: dict(n=0, pages=collections.Counter(), fonts=collections.Counter())),
           pdfminer=collections.defaultdict(lambda: dict(n=0, pages=collections.Counter(), fonts=collections.Counter())),
           pdftotext=collections.defaultdict(lambda: dict(n=0, pages=collections.Counter(), fonts=collections.Counter())))


def inventory(tool, page, text, font):
    for c in text:
        if ord(c) > 0x7F:
            d = INV[tool][ord(c)]
            d['n'] += 1; d['pages'][page] += 1; d['fonts'][re.sub(r'^[A-Z]{6}\+', '', font or '')] += 1


def split_tokens(tool, pno, seq, out, in_figure=None):
    n = 0
    linetext = ''.join(c['text'] for c in seq).strip()
    cur = []
    for c in seq + [dict(text=' ', cp=[32])]:
        if c['text'].isspace() or c['text'] == '':
            if cur:
                n += 1
                r = tok_record(tool, pno, cur, linetext, True, in_figure)
                if r:
                    out.append(r)
            cur = []
        else:
            cur.append(c)
    return n


def tokens_pymupdf(doc):
    out, nchar, ntok = [], 0, 0
    for pno, page in enumerate(doc, 1):
        rd = page.get_text('rawdict', flags=fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE)
        for b in rd['blocks']:
            for ln in b.get('lines', []):
                seq = []
                for sp in ln['spans']:
                    for ch in sp['chars']:
                        seq.append(dict(text=ch['c'], cp=[ord(c) for c in ch['c']], font=sp['font'], size=sp['size'],
                                        x=ch['origin'][0], y=ch['origin'][1]))
                        inventory('pymupdf', pno, ch['c'], sp['font'])
                nchar += sum(1 for c in seq if not c['text'].isspace())
                ntok += split_tokens('pymupdf', pno, seq, out)
    return out, nchar, ntok


def tokens_pdfminer(path):
    """pdfminer.six layout analysis (LAParams default, all_texts=True so that text inside figure XObjects is read)."""
    from pdfminer.high_level import extract_pages
    from pdfminer.layout import LTTextLine, LTChar, LTAnno, LTFigure, LAParams, LTContainer
    out, cnt = [], dict(nchar=0, ntok=0)

    def walk(obj, pno, H, in_fig):
        if isinstance(obj, LTTextLine):
            seq = []
            for o in obj:
                if isinstance(o, LTChar):
                    t = o.get_text()
                    mc = re.fullmatch(r'\(cid:(\d+)\)', t)
                    seq.append(dict(text=t, cp=([] if mc else [ord(x) for x in t]), cid=(int(mc.group(1)) if mc else None),
                                    font=o.fontname, size=o.size, x=o.matrix[4], y=H - o.matrix[5]))
                    cnt['nchar'] += 1
                    if not mc:
                        inventory('pdfminer', pno, t, o.fontname)
                elif isinstance(o, LTAnno):
                    seq.append(dict(text=' ', cp=[32]))
            cnt['ntok'] += split_tokens('pdfminer', pno, seq, out, in_fig)
        elif isinstance(obj, LTContainer):
            for o in obj:
                walk(o, pno, H, in_fig or isinstance(obj, LTFigure))

    for pno, lay in enumerate(extract_pages(path, laparams=LAParams(all_texts=True)), 1):
        walk(lay, pno, lay.height, False)
    return out, cnt['nchar'], cnt['ntok']


def tokens_pdftotext(path):
    """Whitespace tokens of `pdftotext -enc UTF-8` (xpdf, reading-order mode), per page. No fonts, no positions."""
    out, ntok, nchar = [], 0, 0
    r = subprocess.run(['pdftotext', '-enc', 'UTF-8', path, '-'], capture_output=True)
    pages = r.stdout.decode('utf-8', errors='replace').split('\f')
    for pno, txt in enumerate(pages, 1):
        inventory('pdftotext', pno, txt, '')
        for ln in txt.splitlines():
            for t in ln.split():
                ntok += 1
                nchar += len(t)
                chars = [dict(text=c, cp=[ord(c)], font='', size=10.0, x=0, y=0) for c in t]
                r_ = tok_record('pdftotext', pno, chars, ln.strip(), False)
                if r_:
                    out.append(r_)
    return out, nchar, ntok


# ---------------------------------------------------------------- run
doc = fitz.open(PDF)
A, ncA, ntA = tokens_pymupdf(doc)
B, ncB, ntB = tokens_pdfminer(PDF)
C, ncC, ntC = tokens_pdftotext(PDF)

# equation numbers printed on the page: "(n)" at the right margin
eqnums = {}
for pno, page in enumerate(doc, 1):
    eqnums[pno] = [(w[0], (w[1] + w[3]) / 2, w[4]) for w in page.get_text('words')
                   if re.fullmatch(r'\(\d+\)', w[4]) and w[0] > page.rect.width * 0.62]

HAVE_SYNC = bool(spages)
for r in A + B:
    if not HAVE_SYNC:
        r['source'] = dict(file='', line='', where='(no SyncTeX for this PDF)', note='', src='', ops='', fig_src='')
        continue
    s = sync_lookup(r['page'], r['x'], r['y'])
    if s:
        pf = collections.defaultdict(set)
        for n in spages[r['page']]['pt']:
            pf[relfile(n[1])].add(n[2])
        r['sync'] = dict(file=s[0], line=s[1], method=s[2])
        r['source'] = describe(s[0], s[1], r['trig_cp'] if r['trig_cp'] in GREEK_CMD else None, s[2], r['in_figure'], pf)
        if r['source'].get('is_eq'):
            near = [(abs(q[1] - (r['y'] - 3)), q[2]) for q in eqnums[r['page']] if abs(q[1] - (r['y'] - 3)) < 28]
            if near:
                r['source']['where'] = 'Eq. %s (display)' % min(near)[1]
    else:
        r['source'] = dict(file='?', line=0, where='?', note='no SyncTeX record', src='', ops='', fig_src='')

fonts = {}
for pno in range(doc.page_count):
    for f in doc.get_page_fonts(pno, full=True):
        xref, ext, typ, base, name, enc = f[:6]
        d = fonts.setdefault((xref, base), dict(xref=xref, base=base, type=typ, enc=enc, pages=set(), tounicode=None))
        d['pages'].add(pno + 1)
for (xref, base), d in fonts.items():
    try:
        d['tounicode'] = doc.xref_get_key(xref, 'ToUnicode')[0] != 'null'
    except Exception:
        d['tounicode'] = None
with open(os.path.join(OUT, 'fonts.tsv'), 'w', encoding='utf-8') as f:
    f.write('xref\tbasefont\ttype\tencoding\tToUnicode\tpages\n')
    for d in sorted(fonts.values(), key=lambda d: re.sub(r'^[A-Z]{6}\+', '', d['base'])):
        f.write('%d\t%s\t%s\t%s\t%s\t%s\n' % (d['xref'], d['base'], d['type'], d['enc'], d['tounicode'],
                                            ','.join(map(str, sorted(d['pages'])))))


def dump(name, rows):
    json.dump(rows, open(os.path.join(OUT, 'tokens_%s.json' % name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, 'tokens_%s.tsv' % name), 'w', encoding='utf-8') as f:
        f.write('page\ttoken\tcode points\tclasses\tsubtype\tfonts\tsource file\tline\twhere\tnote\toperators\tcontext line (PDF)\tsource text\n')
        for r in rows:
            s = r.get('source') or {}
            sub = r['detail'].get('a_sub', []) + r['detail'].get('c_why', []) + r['detail'].get('f_why', [])
            f.write('\t'.join(str(x).replace('\t', ' ') for x in (
                r['page'], r['token'], r['cps'] + ((' cid:' + ','.join(map(str, r['cids']))) if r['cids'] else ''),
                ','.join(r['classes']), '; '.join(sub), ' '.join(r['fonts']), s.get('file', ''), s.get('line', ''),
                s.get('where', ''), s.get('note', ''), s.get('ops', ''), r.get('line', ''), s.get('src', ''))) + '\n')


dump('pymupdf', A); dump('pdfminer', B); dump('pdftotext', C)


def counts(rows):
    c, pp = collections.Counter(), collections.defaultdict(collections.Counter)
    for r in rows:
        for k in r['classes']:
            c[k] += 1
            pp[k][r['page']] += 1
    return c, pp


summary = dict(pdf=PDF, label=LABEL, pages=doc.page_count,
               nonspace_chars=dict(pymupdf=ncA, pdfminer=ncB, pdftotext=ncC), tokens=dict(pymupdf=ntA, pdfminer=ntB, pdftotext=ntC))
for name, rows in (('pymupdf', A), ('pdfminer', B), ('pdftotext', C)):
    c, pp = counts(rows)
    summary[name] = dict(flagged_tokens=len(rows), by_class=dict(sorted(c.items())),
                         by_class_page={k: dict(sorted(v.items())) for k, v in sorted(pp.items())})
    summary[name]['nonascii'] = {'U+%04X' % cp: dict(char=chr(cp), name=cname(cp), n=d['n'],
                                                     pages=dict(sorted(d['pages'].items())), fonts=dict(d['fonts']))
                                 for cp, d in sorted(INV[name].items())}
    summary[name]['cmex_chars'] = collections.Counter(
        '%s|%s|%s' % (x['text'], x['code'], x['slot']) for r in rows for x in r.get('cmex', []))
json.dump(summary, open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(json.dumps(dict(nonspace_chars=summary['nonspace_chars'], tokens=summary['tokens'],
                      **{n: summary[n]['by_class'] for n in ('pymupdf', 'pdfminer', 'pdftotext')}), indent=1))
