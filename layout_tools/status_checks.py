"""Evidence for SUBMISSION_STATUS.md, read from the built PDF and the sources (read-only).
Usage: python status_checks.py"""
import re, os, glob, fitz
M = r'C:\Journal_Paper\manuscript'
pdf = os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.pdf')
d = fitz.open(pdf)
print('pages', d.page_count)
print('page size mm: %.1f x %.1f' % (d[0].rect.width / 72 * 25.4, d[0].rect.height / 72 * 25.4))
fonts = sorted({f[3] for p in d for f in p.get_fonts()})
print('body font faces:', [f for f in fonts if 'LMRoman' in f])
print('cmr/Computer Modern substitution present:', any('CMR' in f.upper() and 'LM' not in f.upper() for f in fonts))
# draft stamp
stamp = [i + 1 for i, p in enumerate(d) if re.search(r'main\\?_ijprai|\d{2}:\d{2}\s', p.get_text()[:300])]
print('pages with draft stamp text in header zone:', stamp)
# running heads and folios
bad = []
for i, p in enumerate(d, 1):
    head = p.get_text('text', clip=fitz.Rect(0, 90, p.rect.width, 140)).split('\n')
    head = ' '.join(h.strip() for h in head if h.strip())
    foot = p.get_text('text', clip=fitz.Rect(0, p.rect.height - 120, p.rect.width, p.rect.height)).strip()
    if i == 1:
        ok = foot.endswith('1') or foot.split('\n')[-1].strip() == '1'
        print('p1 footer folio:', repr(foot.split('\n')[-1][-10:]))
        continue
    exp = (str(i) + ' M. T. S. Mohammed, L. N. and S. V. George') if i % 2 == 0 else ('Extreme R-CNN for Few-Shot Industrial Inspection ' + str(i))
    if exp not in head:
        bad.append((i, head[:90]))
print('running-head/page-number mismatches:', bad if bad else 'none (pp. 2-%d)' % d.page_count)
heads_italic = {s['font'] for b in d[1].get_text('dict', clip=fitz.Rect(0, 90, d[1].rect.width, 140))['blocks'] for l in b.get('lines', []) for s in l['spans']}
print('p2 running-head fonts:', heads_italic)
# abstract and keywords
src = open(os.path.join(M, 'main_ijprai_rewritten.tex'), encoding='utf-8').read()
ab = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', src, re.S)
if ab:
    txt = re.sub(r'\\keywords\{.*?\}', '', ab.group(1), flags=re.S)
    txt = re.sub(r'\$[^$]*\$', 'X', txt); txt = re.sub(r'\\[a-zA-Z]+', ' ', txt); txt = re.sub(r'[{}~]', ' ', txt)
    print('abstract words:', len(txt.split()))
kw = re.search(r'\\keywords\{(.*?)\}', src, re.S).group(1)
print('keywords:', len([k for k in kw.split(';') if k.strip()]), kw)
title_words = 'Extreme R-CNN for Few-Shot Industrial Inspection'.split()
print('running title words:', len(title_words))
# references
bbl = open(os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.bbl'), encoding='utf-8', errors='replace').read()
print('bibitems:', len(re.findall(r'\\bibitem', bbl)))
lastref = [p for p in d if re.search(r'^\s*38\.\s', p.get_text(), re.M)]
print('numbered reference list (e.g. "38.") found:', bool(lastref))
# \todo in sources and PDF
for f in [os.path.join(M, 'main_ijprai_rewritten.tex')] + sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex'))):
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        if '\\todo' in line or 'TODO' in line:
            print('todo in source:', os.path.basename(f), n, line.strip()[:140])
hits = [(i + 1, m) for i, p in enumerate(d) for m in re.findall(r'.{0,40}(?:TODO|todo|author to (?:supply|confirm)|\?\?).{0,40}', p.get_text())]
print('todo/??-like text in PDF:', hits if hits else 'none')
