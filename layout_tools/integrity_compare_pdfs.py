"""Compare two builds page by page: text objects (string, font, size, position), text colours, and rendered pixels.
Usage: python integrity_compare_pdfs.py <before.pdf> <after.pdf>"""
import sys, fitz
import numpy as np
a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
print('pages', a.page_count, '->', b.page_count)
tot_txt = tot_col = 0
pix_pages = []
for i in range(min(a.page_count, b.page_count)):
    ta, tb = a[i].get_texttrace(), b[i].get_texttrace()
    ka = [(''.join(chr(c[0]) for c in t['chars']), t['font'], round(t['size'], 2), tuple(round(v, 1) for v in t['bbox'])) for t in ta]
    kb = [(''.join(chr(c[0]) for c in t['chars']), t['font'], round(t['size'], 2), tuple(round(v, 1) for v in t['bbox'])) for t in tb]
    if ka != kb:
        tot_txt += 1
        d = [(x, y) for x, y in zip(ka, kb) if x != y][:3]
        print(f'  p{i + 1}: TEXT GEOMETRY DIFFERS ({len(ka)} vs {len(kb)} objects) e.g. {d}')
    else:
        col = [(''.join(chr(c[0]) for c in x['chars']), tuple(round(v, 2) for v in x['color']), tuple(round(v, 2) for v in y['color']))
               for x, y in zip(ta, tb) if x['color'] != y['color']]
        if col:
            tot_col += len(col)
            print(f'  p{i + 1}: {len(col)} text objects recoloured: {sorted(set(c[0] for c in col))} {sorted(set(c[1:] for c in col))}')
    pa = a[i].get_pixmap(dpi=100, colorspace=fitz.csRGB); pb = b[i].get_pixmap(dpi=100, colorspace=fitz.csRGB)
    xa = np.frombuffer(pa.samples, dtype=np.uint8).reshape(pa.height, pa.width, 3).astype(int)
    xb = np.frombuffer(pb.samples, dtype=np.uint8).reshape(pb.height, pb.width, 3).astype(int)
    if xa.shape != xb.shape:
        pix_pages.append((i + 1, 'size differs')); continue
    diff = np.abs(xa - xb).max(axis=2) > 24
    if diff.any():
        ys, xs = np.nonzero(diff)
        pix_pages.append((i + 1, int(diff.sum()), f'region x {xs.min() * .72:.0f}-{xs.max() * .72:.0f} pt, y {ys.min() * .72:.0f}-{ys.max() * .72:.0f} pt'))
print('pages whose text strings/fonts/sizes/positions differ:', tot_txt)
print('recoloured text objects:', tot_col)
print('pages with any rendered-pixel difference (100 dpi):', [p[0] for p in pix_pages])
for p in pix_pages:
    print('   ', p)
