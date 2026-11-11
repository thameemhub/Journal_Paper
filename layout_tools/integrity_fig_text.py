"""List every text span on a page inside a y-range, with colour and overlaps between span boxes.
Usage: python integrity_fig_text.py <pdf> <page> <y0> <y1> [png_out]"""
import sys, fitz
pdf, pno, y0, y1 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
doc = fitz.open(pdf)
page = doc[pno - 1]
spans = []
for tr in page.get_texttrace():
    r = fitz.Rect(tr['bbox'])
    if r.y1 < y0 or r.y0 > y1:
        continue
    # tight box from glyph origins: use union of char boxes but shrink to x-height band to avoid false overlaps
    cb = fitz.Rect()
    for ch in tr['chars']:
        cb |= fitz.Rect(ch[3])
    txt = ''.join(chr(c[0]) for c in tr['chars'])
    spans.append(dict(seq=tr['seqno'], txt=txt, font=tr['font'], size=round(tr['size'], 2),
                      color=tuple(round(x, 2) for x in tr['color']), r=cb, asc=tr['ascender'], desc=tr['descender'],
                      base=tr['chars'][0][2][1]))
print(f'page {pno}: {len(spans)} text objects in y[{y0},{y1}]')
for i, s in enumerate(spans):
    r = s['r']
    print(f"{i:3d} seq{s['seq']:4d} ({r.x0:6.1f},{r.y0:6.1f})-({r.x1:6.1f},{r.y1:6.1f}) base={s['base']:.1f} {s['size']:5.2f}pt {s['font']:<20} {s['color']} '{s['txt']}'")
print('\nOVERLAPS (ink boxes: baseline-0.72*size .. baseline+0.22*size, x from glyph boxes; intersection > 0.5 pt both ways):')
n = 0


def ink(s):
    return fitz.Rect(s['r'].x0, s['base'] - 0.72 * s['size'], s['r'].x1, s['base'] + 0.22 * s['size'])


for i in range(len(spans)):
    for j in range(i + 1, len(spans)):
        a, b = ink(spans[i]), ink(spans[j])
        x = a & b
        if not x.is_empty and x.width > 0.5 and x.height > 0.5:
            n += 1
            print(f"  [{i}] '{spans[i]['txt']}' x [{j}] '{spans[j]['txt']}' overlap {x.width:.1f} x {x.height:.1f} pt")
print('overlap pairs:', n)
# duplicates: same text at (nearly) same origin
seen = {}
for i, s in enumerate(spans):
    k = (s['txt'], round(s['r'].x0), round(s['base']))
    if k in seen:
        print('  DUPLICATE text object:', k, 'indices', seen[k], i)
    seen[k] = i
if len(sys.argv) > 5:
    clip = fitz.Rect(page.rect.x0, y0 - 6, page.rect.x1, y1 + 6)
    page.get_pixmap(dpi=200, clip=clip).save(sys.argv[5])
