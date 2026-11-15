"""Flag 2, Step 2: compare PDFs page by page. Read-only.
Usage: python mathflag_compare_variants.py <ref.pdf> <other.pdf> [dpi]
Reports pages whose rendering differs (count of pixels differing by more than 32/255 and the bounding box of the
difference) and pages whose sequence of words differs."""
import sys, fitz

a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 150
print('pages', a.page_count, b.page_count)
diffpix, difftext, total = [], [], 0
for i in range(min(a.page_count, b.page_count)):
    pa, pb = a[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY), b[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    if (pa.width, pa.height) != (pb.width, pb.height):
        diffpix.append((i + 1, 'page size differs', None)); continue
    sa, sb = pa.samples, pb.samples
    if sa != sb:
        w = pa.width
        idx = [k for k in range(len(sa)) if abs(sa[k] - sb[k]) > 32]
        if idx:
            xs, ys = [k % w for k in idx], [k // w for k in idx]
            s = 72.0 / dpi
            diffpix.append((i + 1, len(idx), tuple(round(v * s) for v in (min(xs), min(ys), max(xs), max(ys)))))
            total += len(idx)
    wa = [w[4] for w in a[i].get_text('words')]
    wb = [w[4] for w in b[i].get_text('words')]
    if wa != wb:
        k = next((k for k in range(min(len(wa), len(wb))) if wa[k] != wb[k]), min(len(wa), len(wb)))
        difftext.append((i + 1, len(wa), len(wb), ' '.join(wa[max(0, k - 2):k + 3]), ' '.join(wb[max(0, k - 2):k + 3])))
print('pages with rendering differences (>32/255 at %d dpi): %d, pixels %d' % (dpi, len(diffpix), total))
for d in diffpix:
    print('   page %s: %s px, bbox(pt) %s' % d)
print('pages with different word sequence: %d' % len(difftext))
for d in difftext:
    print('   page %d: %d vs %d words | %s  <->  %s' % d)
