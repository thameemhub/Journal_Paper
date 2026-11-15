"""r15 decision 1: BEFORE vs AFTER sheet for the Fig. 7a and Fig. 10 layout fixes. Read-only on the manuscripts.
BEFORE = v3 figure as integrated in Stage E (archived as *_v2.pdf); AFTER = current figure in manuscript_r15_DRAFT."""
import io, os
import fitz
from PIL import Image, ImageDraw, ImageFont

ROOT = r'C:\Journal_Paper'
A = os.path.join(ROOT, r'archive_old\figures_before_r15\pdf')
M = os.path.join(ROOT, r'manuscript_r15_DRAFT\figures')
OUT = os.path.join(ROOT, r'figures\architecture_v3\before_after\r15_decision1_fixes_before_after_v2_DRAFT.png')
F = ImageFont.truetype('arialbd.ttf', 30); f2 = ImageFont.truetype('arial.ttf', 24)
png = lambda p: Image.open(io.BytesIO(fitz.open(p)[0].get_pixmap(dpi=220).tobytes('png'))).convert('RGB')
tiles = []
for n, title, what in [('fig1_pipeline_overview', 'Fig. 10', 'Fail label now ends left of the dashed Fail path'),
                       ('fig_supp3a_triplet_before', 'Fig. 7a', 'D_ap label moved 1.4 mm off its arrow')]:
    a, b = png(os.path.join(A, n + '_v2.pdf')), png(os.path.join(M, n + '.pdf'))
    W = max(a.width, b.width, 700); gap = 40; top = 95; head = 40
    im = Image.new('RGB', (2 * W + 3 * gap, top + head + max(a.height, b.height) + gap), 'white')
    d = ImageDraw.Draw(im)
    d.text((gap, 12), '%s   (%s): %s' % (title, n, what), font=F, fill='black')
    d.text((gap, top - 30), 'BEFORE (v3, Stage E)', font=f2, fill=(90, 90, 90))
    d.text((2 * gap + W, top - 30), 'AFTER (layout fix)', font=f2, fill=(30, 100, 60))
    im.paste(a, (gap, top + head - 30)); im.paste(b, (2 * gap + W, top + head - 30))
    d.line([(gap + W + gap // 2, top - 30), (gap + W + gap // 2, im.height - 10)], fill=(200, 200, 200), width=2)
    tiles.append(im)
W = max(t.width for t in tiles)
S = Image.new('RGB', (W, sum(t.height + 20 for t in tiles)), 'white'); y = 0
for t in tiles:
    S.paste(t, (0, y)); y += t.height + 20
S.save(OUT); print(OUT, S.size)
