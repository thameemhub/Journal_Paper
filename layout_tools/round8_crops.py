"""Round 8 crops: page 38 line with 'trade-off' and the Fig. 4 area of page 13, for the Tectonic and pdfLaTeX PDFs.
Usage: python round8_crops.py <tectonic.pdf> <pdflatex.pdf> <out_dir> [<tectonic_before.pdf>]"""
import os, sys, fitz
out = sys.argv[3]
pdfs = [('tectonic', sys.argv[1]), ('pdflatex', sys.argv[2])] + ([('tectonic_before', sys.argv[4])] if len(sys.argv) > 4 else [])
for tag, f in pdfs:
    d = fitz.open(f)
    pg = d[37]
    hits = [w for w in pg.get_text('words') if w[4] == 'trade-off']
    for w in hits:
        print(tag, 'p38 trade-off', [round(v, 1) for v in w[:4]])
    if hits and tag != 'tectonic_before':
        r = hits[-1]
        pg.get_pixmap(dpi=160, clip=fitz.Rect(110, r[1] - 60, 500, r[3] + 40)).save(os.path.join(out, 'p38_tradeoff_%s.png' % tag))
    d[12].get_pixmap(dpi=130, clip=fitz.Rect(110, 150, 500, 400)).save(os.path.join(out, 'p13_fig4_%s.png' % tag))
