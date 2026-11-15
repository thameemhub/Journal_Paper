"""Flag 2, Step 2: exact text-layer counts for one or more PDFs, with PyMuPDF and pdfminer.six. Read-only.
Usage: python mathflag_counts.py label=pdf [label=pdf ...]
Counts characters (not tokens) except where stated."""
import sys, re, collections, unicodedata
import fitz
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTChar, LTContainer, LAParams

ROWS = ['Greek letters (U+0370-03FF)', 'tokens: Greek + Latin letter (class a)', 'math alphanumerics U+1D400-1D7FF (class b)',
        'U+FFFD replacement character', 'unmapped glyph "(cid:N)"', 'private-use code points',
        'CMEX glyph extracted as an ASCII letter', 'variation selectors U+FE00-FE0F', 'combining marks U+20D0-20FF',
        'ligature presentation forms U+FB00-FB06 (class d)', 'Greek in a non-math font (class e)',
        'spacing accents U+02C6/U+02DC from math \\hat, \\tilde', 'spacing accents U+02C7/U+00B4 in reference names',
        'precomposed accented Latin letters', 'zero-width / control / format characters']


def tally(chars, tokens):
    c = collections.Counter()
    for ch, font in chars:
        m = re.fullmatch(r'\(cid:\d+\)', ch)
        if m:
            c[ROWS[4]] += 1
            continue
        for x in ch:
            cp = ord(x)
            math = bool(re.search(r'(CMMI|CMSY|CMEX|CMR|CMBX|MSBM)\d*$', re.sub(r'^[A-Z]{6}\+', '', font or ''), re.I))
            if 0x370 <= cp <= 0x3FF:
                c[ROWS[0]] += 1
                if not math:
                    c[ROWS[10]] += 1
            if 0x1D400 <= cp <= 0x1D7FF: c[ROWS[2]] += 1
            if cp == 0xFFFD: c[ROWS[3]] += 1
            if 0xE000 <= cp <= 0xF8FF or cp >= 0xF0000: c[ROWS[5]] += 1
            if 'CMEX' in (font or '').upper() and x.isascii() and x.isalpha(): c[ROWS[6]] += 1
            if 0xFE00 <= cp <= 0xFE0F: c[ROWS[7]] += 1
            if 0x20D0 <= cp <= 0x20FF: c[ROWS[8]] += 1
            if 0xFB00 <= cp <= 0xFB06: c[ROWS[9]] += 1
            if cp in (0x2C6, 0x2DC): c[ROWS[11]] += 1
            if cp in (0x2C7, 0xB4): c[ROWS[12]] += 1
            if cp > 0x7F and unicodedata.category(x)[0] == 'L' and unicodedata.name(x, '').startswith('LATIN') and not 0xFB00 <= cp <= 0xFB06:
                c[ROWS[13]] += 1
            if unicodedata.category(x) in ('Cc', 'Cf') and x not in '\t\n\r':
                c[ROWS[14]] += 1
    for t in tokens:
        g = any(0x370 <= ord(x) <= 0x3FF for x in t)
        l = any(unicodedata.name(x, '').startswith('LATIN') for x in t)
        if g and l:
            c[ROWS[1]] += 1
    return c


def pymupdf(path):
    chars, tokens = [], []
    for page in fitz.open(path):
        for b in page.get_text('rawdict', flags=fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE)['blocks']:
            for ln in b.get('lines', []):
                s = ''
                for sp in ln['spans']:
                    for ch in sp['chars']:
                        chars.append((ch['c'], sp['font'])); s += ch['c']
                tokens += s.split()
    return tally(chars, tokens)


def pdfminer(path):
    chars, tokens = [], []

    def walk(o):
        if isinstance(o, LTChar):
            chars.append((o.get_text(), o.fontname))
        elif isinstance(o, LTContainer):
            if hasattr(o, 'get_text') and type(o).__name__.startswith('LTTextLine'):
                tokens.extend(o.get_text().split())
            for x in o:
                walk(x)
    for lay in extract_pages(path, laparams=LAParams(all_texts=True)):
        walk(lay)
    return tally(chars, tokens)


pdfs = [a.split('=', 1) for a in sys.argv[1:]]
res = {lab: (pymupdf(p), pdfminer(p)) for lab, p in pdfs}
print('| Count (PyMuPDF / pdfminer.six) | ' + ' | '.join(l for l, _ in pdfs) + ' |')
print('|---|' + '---|' * len(pdfs))
for r in ROWS:
    print('| %s | ' % r + ' | '.join('%d / %d' % (res[l][0][r], res[l][1][r]) for l, _ in pdfs) + ' |')
