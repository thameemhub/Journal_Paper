"""Largest vertical blank gap inside the text block on each page (pt), from text, drawing and image extents.
Usage: python measure_gaps.py <pdf> [min_gap_pt]"""
import sys, fitz
pdf = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 40
d = fitz.open(pdf)
for i, p in enumerate(d, 1):
    H = p.rect.height
    iv = []
    for b in p.get_text('blocks'):
        iv.append((b[1], b[3]))
    for dr in p.get_drawings():
        r = dr['rect']; iv.append((r.y0, r.y1))
    for im in p.get_image_info():
        iv.append((im['bbox'][1], im['bbox'][3]))
    iv = sorted((a, b) for a, b in iv if b > 80 and a < H - 60)   # skip running head / folio zone
    gaps, cur = [], None
    for a, b in iv:
        if cur is None: cur = b; top = a; continue
        if a > cur: gaps.append((a - cur, cur, a))
        cur = max(cur, b)
    big = max(gaps, default=(0, 0, 0))
    bottom_space = H - 60 - cur if cur else 0
    if big[0] >= thr:
        print(f'p{i:02d} largest gap {big[0]:5.1f}pt at y={big[1]:.0f}-{big[2]:.0f}')
print('pages', d.page_count)
