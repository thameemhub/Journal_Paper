"""Round 13: grayscale and contrast check of the figure palette and the redrawn figures. Read-only.
Usage: python r13_grayscale_check.py <figjournal.tex> <pdf_dir> <out_dir> <name> [<name> ...]
1. Reads every \\definecolor{name}{HTML}{RRGGBB} from the style file and computes relative luminance (WCAG 2.1).
2. Contrast ratio of each text colour on white and on every fill colour (WCAG: 4.5:1 for small text).
3. Grayscale difference between every pair of box fills (as printed on a grayscale printer: Y = 0.299R + 0.587G + 0.114B).
4. Renders every figure in grayscale at 200 dpi to <out_dir> for the visual check."""
import itertools, os, re, sys
import fitz

style, pdf_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
names = sys.argv[4:]
os.makedirs(out, exist_ok=True)
cols = dict(re.findall(r'\\definecolor\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}', open(style, encoding='utf-8').read()))
rgb = {k: tuple(int(v[i:i + 2], 16) / 255 for i in (0, 2, 4)) for k, v in cols.items()}


def lum(c):
    f = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = map(f, c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


gray = lambda c: 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
fills = [k for k in rgb if k.endswith('Fill')]
texts = ['inkText', 'inkSoft', 'arrLoss']
print('colour        hex      grey (0-1)')
for k in rgb:
    print('  %-12s #%s  %.3f' % (k, cols[k], gray(rgb[k])))
print('\ncontrast ratio of text colours (>= 4.5 needed for small text)')
worst = 99
for t in texts:
    row = [('white', ratio(rgb[t], (1, 1, 1)))] + [(f, ratio(rgb[t], rgb[f])) for f in fills]
    worst = min(worst, min(r for _, r in row))
    print('  %-8s ' % t + '  '.join('%s %.1f' % (f, r) for f, r in row))
print('  lowest: %.1f:1' % worst)
print('\ngrey difference between box fills (how far apart two roles print in grayscale)')
for a, b in itertools.combinations(fills, 2):
    print('  %-8s %-8s %.3f' % (a, b, abs(gray(rgb[a]) - gray(rgb[b]))))
print('\nline colours against white (strokes): ' + '  '.join('%s %.1f:1' % (k, ratio(rgb[k], (1, 1, 1))) for k in rgb if k.endswith('Line') or k.startswith('arr')))
for n in names:
    d = fitz.open(os.path.join(pdf_dir, n + '.pdf'))
    d[0].get_pixmap(dpi=200, colorspace=fitz.csGRAY).save(os.path.join(out, n + '_gray.png'))
print('\ngrayscale renders written: %d' % len(names))
