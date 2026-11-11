"""Analyse the extraction written by integrity_extract.py.
Usage: python integrity_analyze.py <extract_dir>   -> prints a plain-text analysis (redirect to a file)."""
import sys, os, json, collections, unicodedata
D = sys.argv[1]
mu = [json.loads(l) for l in open(os.path.join(D, 'chars_pymupdf.jsonl'), encoding='utf-8')]
pm = [json.loads(l) for l in open(os.path.join(D, 'chars_pdfminer.jsonl'), encoding='utf-8')]


def runs(recs, key):
    """group consecutive records with the same key into strings"""
    out, cur, k0 = [], [], None
    for r in recs:
        k = key(r)
        if k != k0 and cur:
            out.append((k0, cur)); cur = []
        k0 = k; cur.append(r)
    if cur:
        out.append((k0, cur))
    return out


print('== A. PyMuPDF: render modes, opacity ==')
print('render mode counts (0 fill, 1 stroke, 3 invisible):', dict(collections.Counter(r['rmode'] for r in mu)))
print('opacity counts:', dict(collections.Counter(r['opacity'] for r in mu)))
print('layer counts:', dict(collections.Counter(str(r['layer']) for r in mu)))

print('\n== B. PyMuPDF: luminance > 0.9 (non-space) ==')
w = [r for r in mu if r['lum'] > 0.9 and r['ch'].strip()]
print('total', len(w), 'per page', dict(collections.Counter(r['page'] for r in w)))
for k, g in runs(w, lambda r: (r['page'], r['seqno'])):
    print(f"  p{k[0]} seq{k[1]} '{''.join(x['ch'] for x in g)}' n={len(g)} font={g[0]['font']} size={g[0]['size']} color={g[0]['color']} bbox0={g[0]['bbox']}")
ws = [r for r in mu if r['lum'] > 0.9 and not r['ch'].strip()]
print('white spaces:', len(ws), dict(collections.Counter(r['page'] for r in ws)))

print('\n== C. pdfminer: luminance > 0.9 (non-space) ==')
w2 = [r for r in pm if r['lum'] is not None and r['lum'] > 0.9 and r['text'].strip()]
print('total', len(w2), 'per page', dict(collections.Counter(r['page'] for r in w2)))
for k, g in runs(w2, lambda r: (r['page'], round(r['bbox'][1]))):
    print(f"  p{k[0]} '{''.join(x['text'] for x in g)}' n={len(g)} font={g[0]['font']} size={g[0]['size']} color={g[0]['color']}")
print('pdfminer colour-space census:', collections.Counter(str(type(r['color']).__name__) + str(len(r['color']) if isinstance(r['color'], list) else '') for r in pm).most_common())

print('\n== D. size < 3 pt ==')
for name, recs, t in (('pymupdf', mu, 'ch'), ('pdfminer', pm, 'text')):
    s = [r for r in recs if r['size'] < 3 and r[t].strip()]
    print(name, len(s), dict(collections.Counter(r['page'] for r in s)))
    for r in s[:40]:
        print('   ', r['page'], repr(r[t]), r['font'], r['size'], r['bbox'])
print('size census (pymupdf, rounded 0.5):', sorted(collections.Counter(round(r['size'] * 2) / 2 for r in mu).items()))

print('\n== E. outside page box ==')
for name, recs, t in (('pymupdf', mu, 'ch'), ('pdfminer', pm, 'text')):
    s = [r for r in recs if not r['inside_page']]
    print(name, len(s), dict(collections.Counter(r['page'] for r in s)))
    for r in s[:20]:
        print('   ', r['page'], repr(r[t]), r['font'], r['size'], r['bbox'])

print('\n== F. covered by a later opaque fill (pymupdf seqno order) ==')
s = [r for r in mu if r['covered_by'] and r['ch'].strip()]
print(len(s), dict(collections.Counter(r['page'] for r in s)))
for k, g in runs(s, lambda r: (r['page'], r['seqno'])):
    print(f"  p{k[0]} seq{k[1]} '{''.join(x['ch'] for x in g)}' color={g[0]['color']} bbox0={g[0]['bbox']} cover={g[0]['covered_by'][:2]}")

print('\n== G. colour census (pymupdf) ==')
for c, n in collections.Counter((tuple(r['color']), r['opacity']) for r in mu).most_common():
    pg = sorted(set(r['page'] for r in mu if tuple(r['color']) == c[0]))
    print('  ', c, n, 'pages', pg[:25])

print('\n== H. non-ASCII inventory ==')


def cls(cp):
    if 0x370 <= cp <= 0x3FF or 0x1F00 <= cp <= 0x1FFF: return 'Greek'
    if 0x400 <= cp <= 0x52F: return 'Cyrillic'
    if 0x1D400 <= cp <= 0x1D7FF: return 'Math alphanumeric'
    if 0xFB00 <= cp <= 0xFB06: return 'Ligature'
    if cp in (0xA0, 0x2009, 0xAD, 0x2212) or 0x2010 <= cp <= 0x2015 or 0x2000 <= cp <= 0x200F: return 'Special space/hyphen'
    if 0xE000 <= cp <= 0xF8FF or cp >= 0xF0000: return 'PRIVATE USE'
    if cp == 0xFFFD: return 'REPLACEMENT CHAR'
    if cp < 0x20: return 'CONTROL'
    return 'Other'


for name, recs in (('pymupdf', [(r['page'], r['cp'], r['font'], i) for i, r in enumerate(mu)]),
                   ('pdfminer', [(r['page'], cp, r['font'], i) for i, r in enumerate(pm) for cp in r['cps']])):
    inv = collections.defaultdict(lambda: dict(n=0, pages=collections.Counter(), fonts=collections.Counter(), ex=[]))
    src = mu if name == 'pymupdf' else pm
    t = 'ch' if name == 'pymupdf' else 'text'
    for page, cp, font, i in recs:
        if cp > 0x7F or cp < 0x20:
            e = inv[cp]; e['n'] += 1; e['pages'][page] += 1; e['fonts'][font] += 1
            if len(e['ex']) < 3:
                e['ex'].append((page, ''.join(x[t] for x in src[max(0, i - 18):i + 19]).replace('\n', ' ')))
    print(f'-- {name}: {len(inv)} distinct, {sum(e["n"] for e in inv.values())} chars')
    for cp in sorted(inv):
        e = inv[cp]
        try: nm = unicodedata.name(chr(cp))
        except ValueError: nm = '<unnamed>'
        print(f"U+{cp:04X} {nm} [{cls(cp)}] n={e['n']} pages={dict(sorted(e['pages'].items()))} fonts={dict(e['fonts'])}")
        for p, x in e['ex']:
            print(f'      p{p}: …{x}…')

print('\n== I. font census (pymupdf) ==')
for fnt, n in collections.Counter(r['font'] for r in mu).most_common():
    print('  ', fnt, n)
