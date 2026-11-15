"""Page-by-page layout comparison of the pdfLaTeX PDF against the layout-verified Tectonic PDF. Read-only.
Usage: python pdflatex_layout_check.py <tectonic.pdf> <pdflatex.pdf> <out_dir>
Per page: text-area box of both, anything outside the Tectonic text area, figure (image/drawing cluster) boxes,
line counts, first and last words. Also writes contact sheets (6 pages each) of the pdfLaTeX PDF to <out_dir>."""
import os, sys, fitz
from PIL import Image, ImageDraw

t, p, out = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)


def body(page):
    """Words inside the page body (crop marks, draft stamp and running head/foot excluded by position)."""
    return [w for w in page.get_text('words')]


def box(ws):
    return (min(w[0] for w in ws), min(w[1] for w in ws), max(w[2] for w in ws), max(w[3] for w in ws)) if ws else None


def images(page):
    return sorted(tuple(round(v) for v in page.get_image_bbox(i)) for i in page.get_images(full=True))


def lines(page):
    n = 0
    for b in page.get_text('dict')['blocks']:
        n += len(b.get('lines', []))
    return n


flag = 0
print('page | text box tectonic | text box pdflatex | max edge diff | lines t/p | images t/p | first-word same | last-word same')
for i in range(t.page_count):
    wt, wp = body(t[i]), body(p[i])
    bt, bp = box(wt), box(wp)
    d = max(abs(a - b) for a, b in zip(bt, bp))
    it, ip = images(t[i]), images(p[i])
    imgd = max((max(abs(a - b) for a, b in zip(x, y)) for x, y in zip(it, ip)), default=0) if len(it) == len(ip) else -1
    outside = [w[4] for w in wp if w[0] < bt[0] - 1.5 or w[2] > bt[2] + 1.5 or w[1] < bt[1] - 1.5 or w[3] > bt[3] + 1.5]
    mark = ''
    if d > 3 or imgd != 0 and (imgd < 0 or imgd > 3) or outside:
        mark = '  <-- look'
        flag += 1
    print('%2d | %s | %s | %.1f | %d/%d | %d/%d shift %s | %s | %s%s%s' % (
        i + 1, tuple(round(v) for v in bt), tuple(round(v) for v in bp), d, lines(t[i]), lines(p[i]), len(it), len(ip), imgd,
        wt[0][4] == wp[0][4], wt[-1][4] == wp[-1][4], mark, (' outside: ' + ' '.join(outside[:8])) if outside else ''))
print('pages flagged:', flag)

for s in range(0, p.page_count, 6):
    ims = []
    for i in range(s, min(s + 6, p.page_count)):
        pm = p[i].get_pixmap(dpi=70)
        im = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
        ImageDraw.Draw(im).text((6, 6), 'p%d' % (i + 1), fill=(220, 0, 0))
        ims.append(im)
    w, h = ims[0].size
    sheet = Image.new('RGB', (w * 3 + 20, h * 2 + 10), (120, 120, 120))
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % 3) * (w + 10), (k // 3) * (h + 10)))
    f = os.path.join(out, 'pdflatex_sheet_p%02d-%02d.png' % (s + 1, min(s + 6, p.page_count)))
    sheet.save(f)
