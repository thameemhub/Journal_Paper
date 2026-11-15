"""Round 9: compare a PDF before and after the page-26 fix. Read-only.
Usage: python round9_compare.py <before.pdf> <after.pdf> <before.aux> <after.aux> <out_png_prefix>
Reports: page counts, labels (number and page), first/last word of every page, image boxes per page,
pages whose rendering or word sequence differs, and the lines of the changed paragraph before and after."""
import re, sys, fitz

a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
print('pages: %d -> %d' % (a.page_count, b.page_count))


def lab(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    return {x: (y, z) for x, y, z in re.findall(r'\\newlabel\{((?:fig|tab|eq|alg|sec|subsec)[^}]*)\}\{\{([^}]*)\}\{(\d+)\}', s)}


la, lb = lab(sys.argv[3]), lab(sys.argv[4])
print('labels: %d -> %d | numbers that differ: %s | pages that differ: %s' % (
    len(la), len(lb), [k for k in la if la[k][0] != lb.get(k, ('', ''))[0]], [k for k in la if la[k][1] != lb.get(k, ('', ''))[1]]))
brk, img, pix, seq = [], [], [], []
for i in range(min(a.page_count, b.page_count)):
    wa, wb = [w[4] for w in a[i].get_text('words')], [w[4] for w in b[i].get_text('words')]
    if (wa[0], wa[-1]) != (wb[0], wb[-1]):
        brk.append(i + 1)
    if wa != wb:
        seq.append(i + 1)
    ia = sorted(tuple(round(v, 1) for v in a[i].get_image_bbox(x)) for x in a[i].get_images(full=True))
    ib = sorted(tuple(round(v, 1) for v in b[i].get_image_bbox(x)) for x in b[i].get_images(full=True))
    if ia != ib:
        img.append(i + 1)
    pa, pb = a[i].get_pixmap(dpi=100, colorspace=fitz.csGRAY), b[i].get_pixmap(dpi=100, colorspace=fitz.csGRAY)
    if pa.samples != pb.samples:
        n = sum(1 for x, y in zip(pa.samples, pb.samples) if abs(x - y) > 32)
        if n:
            pix.append((i + 1, n))
print('pages whose first or last word changed (page break moved):', brk)
print('pages where a figure image moved:', img)
print('pages whose rendering differs:', pix)
print('pages whose word sequence differs:', seq)


def para(doc):
    """lines from 'Potential Representation Leakage' to the end of that paragraph (may run onto the next page)"""
    out, on = [], False
    for i in (25, 26):
        for blk in doc[i].get_text('dict')['blocks']:
            for ln in blk.get('lines', []):
                t = ''.join(s['text'] for s in ln['spans']).strip()
                y = ln['bbox'][1]
                if not (135 < y < 712) or not t:
                    continue
                if t.startswith('Potential Representation'):
                    on = True
                if on:
                    out.append((i + 1, t))
                    if 'pre-training' in t and ').' in t or t.endswith('pre-training}).') or t.startswith('training}).') or t.startswith('pre-training}).'):
                        return out
    return out


pa_, pb_ = para(a), para(b)
print('\nparagraph lines before: %d | after: %d' % (len(pa_), len(pb_)))
for k in range(max(len(pa_), len(pb_))):
    x = pa_[k] if k < len(pa_) else ('', '')
    y = pb_[k] if k < len(pb_) else ('', '')
    print('%s %2d | p%s %-88s | p%s %s' % ('*' if x != y else ' ', k + 1, x[0], x[1][:88], y[0], y[1][:88]))
for tag, d in (('before', a), ('after', b)):
    r = d[25].search_for('MS COCO contains')
    if r:
        d[25].get_pixmap(dpi=170, clip=fitz.Rect(118, r[0].y0 - 16, 485, r[0].y1 + 40)).save('%s_%s.png' % (sys.argv[5], tag))
