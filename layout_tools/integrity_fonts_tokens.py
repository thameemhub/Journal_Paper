"""Font table (type, encoding, ToUnicode), mixed-script tokens, ink-visibility check, image-cover check.
Usage: python integrity_fonts_tokens.py <pdf>"""
import sys, re, collections, unicodedata, subprocess
import fitz
import numpy as np
pdf = sys.argv[1]
doc = fitz.open(pdf)

print('== 1. Fonts: type / encoding / ToUnicode (page-level and inside figure XObjects) ==')
seen = {}
for pno in range(doc.page_count):
    for f in doc.get_page_fonts(pno, full=True):
        xref, ext, typ, base, name, enc = f[:6]
        if xref in seen:
            seen[xref][-1].add(pno + 1); continue
        obj = doc.xref_object(xref, compressed=True)
        seen[xref] = [base, typ, enc, '/ToUnicode' in obj, {pno + 1}]
agg = collections.defaultdict(lambda: [0, 0, set(), set()])
for xref, (base, typ, enc, tu, pages) in seen.items():
    k = (base.split('+')[-1], typ, enc)
    agg[k][0 if tu else 1] += 1; agg[k][2] |= pages
for k in sorted(agg):
    a = agg[k]
    print(f'  {k[0]:<24} {k[1]:<10} enc={k[2]:<14} with ToUnicode: {a[0]}  without: {a[1]}  pages: {len(a[2])}')

print('\n== 2. Mixed-script tokens (a word containing Latin letters AND letters of another script) ==')


def script(ch):
    cp = ord(ch)
    if ch.isascii() and ch.isalpha(): return 'Latin'
    if 0x370 <= cp <= 0x3FF: return 'Greek'
    if 0x400 <= cp <= 0x52F: return 'Cyrillic'
    if cp == 0xB5: return 'Micro(Greek look)'
    if 0xFB00 <= cp <= 0xFB06: return 'Ligature'
    if 0x2100 <= cp <= 0x214F: return 'Letterlike'
    if 0x1D400 <= cp <= 0x1D7FF: return 'MathAlnum'
    if unicodedata.category(ch).startswith('L'): return 'Latin' if 'LATIN' in unicodedata.name(ch, '') else 'OtherLetter'
    return None


def mixed(words, label):
    c = collections.Counter(); pages = collections.defaultdict(set)
    for p, w in words:
        s = {script(ch) for ch in w} - {None}
        if len(s) > 1:
            c[(w, tuple(sorted(s)))] += 1; pages[w].add(p)
    print(f'-- {label}: {sum(c.values())} tokens, {len(c)} distinct')
    for (w, s), n in sorted(c.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f'   {w!r:<28} {"+".join(s):<28} n={n} pages={sorted(pages[w])}')


mu_words = [(i + 1, w[4]) for i, p in enumerate(doc) for w in p.get_text('words')]
mixed(mu_words, 'PyMuPDF words')
try:
    pt = []
    for i in range(doc.page_count):
        t = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-f', str(i + 1), '-l', str(i + 1), pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace')
        pt += [(i + 1, w) for w in t.split()]
    mixed(pt, 'pdftotext (xpdf 4.00) words')
    inv = collections.Counter(ch for _, w in pt for ch in w if ord(ch) > 0x7F)
    print('-- pdftotext non-ASCII inventory:', len(inv), 'distinct,', sum(inv.values()), 'chars')
    print('   ' + ' '.join(f'U+{ord(k):04X}x{v}' for k, v in sorted(inv.items())))
except FileNotFoundError:
    print('pdftotext not available')

print('\n== 3. Ink-visibility check (200 dpi render; a glyph is "visible" if its box holds a pixel near its fill colour AND a pixel that differs) ==')
bad = []; total = 0
for pno, page in enumerate(doc, 1):
    pm = page.get_pixmap(dpi=200, colorspace=fitz.csRGB, alpha=False)
    img = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, 3).astype(np.float32) / 255
    z = 200 / 72
    for tr in page.get_texttrace():
        col = np.array(tr['color'][:3] if len(tr['color']) == 3 else [tr['color'][0]] * 3, dtype=np.float32)
        for cp, gid, org, bb in tr['chars']:
            if cp in (32, 160) or bb[2] - bb[0] < 0.3:
                continue
            total += 1
            x0, y0, x1, y1 = [int(v * z) for v in bb]
            reg = img[max(y0, 0):y1 + 2, max(x0 - 1, 0):x1 + 2].reshape(-1, 3)
            if reg.size == 0:
                bad.append((pno, chr(cp), 'empty region', bb)); continue
            d = np.abs(reg - col).max(axis=1)
            if d.min() > 0.45:
                bad.append((pno, chr(cp), f'no pixel near fill colour (min dist {d.min():.2f})', tr['font'], round(tr['size'], 1), [round(v, 1) for v in bb]))
            elif d.max() < 0.2:
                bad.append((pno, chr(cp), f'no contrast in glyph box (max dist {d.max():.2f})', tr['font'], round(tr['size'], 1), [round(v, 1) for v in bb]))
print('glyphs checked', total, '| not visible by this test:', len(bad))
for b in bad[:60]:
    print('  ', b)

print('\n== 4. Text under images ==')
n = 0
for pno, page in enumerate(doc, 1):
    imgs = [(b[1], fitz.Rect(b[1])) for b in []]
    log = page.get_bboxlog()
    ims = [(i, fitz.Rect(e[1])) for i, e in enumerate(log) if e[0] == 'fill-image']
    txt = [(i, fitz.Rect(e[1])) for i, e in enumerate(log) if e[0] in ('fill-text', 'stroke-text', 'ignore-text')]
    for ti, tr in txt:
        for ii, ir in ims:
            if ii > ti and ir.contains(tr):
                n += 1; print(f'   p{pno}: text box {tr} drawn before image {ir}')
    for e in log:
        if e[0] in ('ignore-text', 'clip-text', 'clip-stroke-text'):
            n += 1; print(f'   p{pno}: {e[0]} {e[1]}')
print('text objects drawn before a covering image, or invisible/clip text ops:', n)
ops = collections.Counter(e[0] for p in doc for e in p.get_bboxlog())
print('bboxlog op census:', dict(ops))
