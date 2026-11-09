"""Render figure PDFs and stack them into contact sheets for visual inspection.
Usage: python contact_sheet.py <out.png> <fig> [<fig> ...]   (pairs of half-width panels are placed side by side
when given as 'a+b')"""
import sys, fitz
from PIL import Image, ImageDraw
FIG = r'C:\Journal_Paper\manuscript\figures\\'
out, items = sys.argv[1], sys.argv[2:]
rows = []
for it in items:
    names = it.split('+')
    ims = []
    for n in names:
        pm = fitz.open(FIG + n + '.pdf')[0].get_pixmap(dpi=200)
        ims.append(Image.frombytes('RGB', (pm.width, pm.height), pm.samples))
    w = sum(i.width for i in ims) + 20 * (len(ims) - 1)
    h = max(i.height for i in ims) + 30
    row = Image.new('RGB', (w, h), 'white')
    x = 0
    for i, n in zip(ims, names):
        row.paste(i, (x, 30))
        ImageDraw.Draw(row).text((x + 4, 4), n, fill=(200, 0, 0))
        ImageDraw.Draw(row).rectangle([x, 30, x + i.width - 1, 30 + i.height - 1], outline=(0, 160, 255))
        x += i.width + 20
    rows.append(row)
W = max(r.width for r in rows)
H = sum(r.height for r in rows) + 10 * len(rows)
sheet = Image.new('RGB', (W, H), 'white')
y = 0
for r in rows:
    sheet.paste(r, (0, y)); y += r.height + 10
sheet.save(out)
print(out, sheet.size)
