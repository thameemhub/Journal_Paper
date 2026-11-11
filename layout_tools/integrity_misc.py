"""Follow-up checks: thin-stroke glyphs at 600 dpi, ff-ligature ToUnicode mapping, producer metadata,
raw non-ASCII bytes in sources, CMEX fonts without ToUnicode.
Usage: python integrity_misc.py <pdf> <manuscript_dir>"""
import sys, os, re, glob, collections, unicodedata
import fitz
import numpy as np
pdf, M = sys.argv[1], sys.argv[2]
doc = fitz.open(pdf)
print('== metadata ==', doc.metadata)

print('\n== thin-stroke glyphs re-tested at 600 dpi ==')
cases = [(10, [135.3, 386.5, 139.6, 394.4]), (15, [445.7, 269.5, 449.9, 277.5]), (16, [321.8, 184.9, 327.5, 192.0]),
         (16, [406.5, 215.1, 412.2, 222.2]), (16, [266.5, 311.4, 270.7, 319.4]), (19, [211.1, 232.9, 216.7, 239.9]),
         (19, [212.5, 271.0, 218.2, 278.1]), (23, [385.5, 196.7, 391.1, 203.8]), (24, [196.3, 264.2, 204.8, 272.1]),
         (24, [196.3, 275.6, 204.8, 283.6]), (42, [304.4, 232.6, 310.1, 239.6]), (42, [431.5, 232.4, 437.1, 239.5]),
         (15, [445.7, 393.1, 449.9, 401.1])]
for pno, bb in cases:
    page = doc[pno - 1]
    col = None
    for tr in page.get_texttrace():
        for ch in tr['chars']:
            if abs(ch[3][0] - bb[0]) < 0.1 and abs(ch[3][1] - bb[1]) < 0.1:
                col = np.array(tr['color'], dtype=np.float32); c = chr(ch[0])
    pm = page.get_pixmap(dpi=600, clip=fitz.Rect(bb) + (-1, -1, 1, 1), colorspace=fitz.csRGB)
    img = np.frombuffer(pm.samples, dtype=np.uint8).reshape(-1, 3).astype(np.float32) / 255
    d = np.abs(img - col).max(axis=1)
    print(f'  p{pno} {c!r} fill={col.round(2).tolist()} min colour distance at 600 dpi = {d.min():.2f} -> {"visible" if d.min() < 0.2 else "CHECK"}')

print('\n== ToUnicode entries that map one glyph to a ligature code point or to several code points (LM text fonts) ==')
done = set()
for pno in range(doc.page_count):
    for f in doc.get_page_fonts(pno, full=True):
        xref, base = f[0], f[3]
        if xref in done or 'LMRoman' not in base:
            continue
        done.add(xref)
        obj = doc.xref_object(xref)
        m = re.search(r'/ToUnicode (\d+) 0 R', obj)
        if not m:
            continue
        cmap = doc.xref_stream(int(m.group(1))).decode('latin1')
        for src, dst in re.findall(r'<([0-9A-Fa-f]{4})>\s*<([0-9A-Fa-f]+)>', cmap):
            u = ''.join(chr(int(dst[i:i + 4], 16)) for i in range(0, len(dst), 4))
            if len(u) > 1 or any(0xFB00 <= ord(x) <= 0xFB06 for x in u):
                print(f'  {base:<34} gid {src} -> {[f"U+{ord(x):04X}" for x in u]} {u!r}')
print('  (fonts scanned:', len(done), ')')

print('\n== raw non-ASCII bytes in active sources ==')
files = [os.path.join(M, 'main_ijprai_rewritten.tex'), os.path.join(M, 'references.bib'),
         os.path.join(M, 'build_rewritten', 'main_ijprai_rewritten.bbl')] + sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex'))) \
        + sorted(glob.glob(os.path.join(M, 'figures', 'src', '*.tex')))
tot = 0
for fn in files:
    t = open(fn, encoding='utf-8', errors='replace').read()
    c = collections.Counter(ch for ch in t if ord(ch) > 0x7F)
    if c:
        tot += sum(c.values())
        print('  ', os.path.relpath(fn, M), {f'U+{ord(k):04X} {unicodedata.name(k, "?")}': v for k, v in c.items()})
        for i, line in enumerate(t.splitlines(), 1):
            if any(ord(ch) > 0x7F for ch in line):
                print(f'      L{i}: {line.strip()[:110]}')
print('files scanned', len(files), '| non-ASCII chars', tot)

print('\n== text-mode Greek / suspicious constructs in sources ==')
pat = re.compile(r'\\text(alpha|beta|gamma|lambda|mu|sigma|eta|theta|tau|rho)|\\usepackage(\[[^\]]*\])?\{(textgreek|babel|fontspec|unicode-math|cmap|fontenc|inputenc|textcomp|upgreek)\}|\\pdfgentounicode|glyphtounicode|\\phantom|\\tiny|opacity|text=white|color\{white\}|\\textcolor\{white\}')
for fn in files:
    for i, line in enumerate(open(fn, encoding='utf-8', errors='replace'), 1):
        for m in pat.finditer(line):
            print(f'   {os.path.relpath(fn, M)}:{i}: {m.group(0)}')
