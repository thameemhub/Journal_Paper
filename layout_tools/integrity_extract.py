"""Character-level text-layer extraction for the similarity-checker integrity diagnosis.
Usage: python integrity_extract.py <pdf> <out_dir>
Writes chars_pymupdf.jsonl (texttrace: colour, render mode, opacity, seqno) and chars_pdfminer.jsonl
(pdfminer via pdfplumber: colour, font, size) plus summary_extract.json. Read-only on the PDF."""
import sys, os, json, collections, unicodedata
import fitz, pdfplumber

pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)


def lum(c):
    if c is None:
        return None
    if isinstance(c, (int, float)):
        c = (c,)
    c = tuple(float(x) for x in c)
    if len(c) == 1:
        return c[0]
    if len(c) == 3:
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if len(c) == 4:  # CMYK
        r, g, b = [(1 - x) * (1 - c[3]) for x in c[:3]]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    return None


doc = fitz.open(pdf)
n_mu = 0
with open(os.path.join(out, 'chars_pymupdf.jsonl'), 'w', encoding='utf-8') as f:
    for pno, page in enumerate(doc, 1):
        pr = page.rect
        # opaque fills and images, with their drawing order, to test "covered by a later shape"
        covers = []
        for d in page.get_drawings():
            if d.get('fill') is not None and d['type'] in ('f', 'fs') and (d.get('fill_opacity') or 1) >= 0.99:
                covers.append((d['seqno'], fitz.Rect(d['rect']), 'fill', d['fill'], len(d['items'])))
        for b in page.get_bboxlog():
            if b[0] in ('fill-image', 'fill-shade'):
                pass
        for tr in page.get_texttrace():
            for ch in tr['chars']:
                cp, gid, origin, bbox = ch
                r = fitz.Rect(bbox)
                inside = pr.contains(r)
                cov = [(s, tuple(round(x, 1) for x in cr), col) for s, cr, k, col, ni in covers
                       if s > tr['seqno'] and cr.contains(r)]
                rec = dict(page=pno, cp=cp, ch=chr(cp) if cp > 0 else '', font=tr['font'], size=round(tr['size'], 3),
                           color=[round(x, 4) for x in tr['color']], lum=round(lum(tr['color']), 4),
                           opacity=tr['opacity'], rmode=tr['type'], seqno=tr['seqno'],
                           bbox=[round(x, 2) for x in bbox], inside_page=inside, covered_by=cov, layer=tr.get('layer'))
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')
                n_mu += 1

n_pm = 0
with pdfplumber.open(pdf) as pl, open(os.path.join(out, 'chars_pdfminer.jsonl'), 'w', encoding='utf-8') as f:
    for pno, page in enumerate(pl.pages, 1):
        for c in page.chars:
            col = c.get('non_stroking_color')
            rec = dict(page=pno, text=c['text'], cps=[ord(x) for x in c['text']], font=c['fontname'],
                       size=round(c['size'], 3), color=col, lum=lum(col), stroke=c.get('stroking_color'),
                       bbox=[round(c['x0'], 2), round(c['top'], 2), round(c['x1'], 2), round(c['bottom'], 2)],
                       upright=c.get('upright'),
                       inside_page=(c['x0'] >= 0 and c['top'] >= 0 and c['x1'] <= page.width and c['bottom'] <= page.height))
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            n_pm += 1
json.dump(dict(pdf=pdf, pages=doc.page_count, chars_pymupdf=n_mu, chars_pdfminer=n_pm),
          open(os.path.join(out, 'summary_extract.json'), 'w'), indent=1)
print('pages', doc.page_count, 'pymupdf chars', n_mu, 'pdfminer chars', n_pm)
