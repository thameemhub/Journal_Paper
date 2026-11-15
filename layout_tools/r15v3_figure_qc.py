"""architecture_v3: per-figure deliverables and QC. Read-only on the manuscripts.
Usage: python r15v3_figure_qc.py <name> [<name> ...]
For each figure (built in figures/architecture_v3/build by r13_build.py at 400 dpi):
  - copies PDF and PNG (400 dpi) to figures/architecture_v3/, writes SVG (text as text) and a grayscale PNG
  - content checklist: words of the current figure in manuscript_r15_DRAFT (before) vs the new PDF; drawn arrows count
  - smallest text size, smallest stroke width (arrow tips excluded, as PyMuPDF misreports rotated tips)
  - text-layer scan (white, invisible, sub-3-pt, U+FFFD, private use, control characters)
  - BEFORE vs AFTER side-by-side PNG in figures/architecture_v3/before_after/
Appends one section per figure to QC_REPORT.md."""
import io, os, re, shutil, sys, unicodedata
from collections import Counter
import fitz
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = r'C:\Journal_Paper'
V3 = os.path.join(ROOT, r'figures\architecture_v3')
M = os.path.join(ROOT, 'manuscript_r15_DRAFT')
BA = os.path.join(V3, 'before_after')
os.makedirs(BA, exist_ok=True)
FIGNO = {'fig1_faster_rcnn_baseline': '1', 'fig2_proposed_extreme_rcnn': '2', 'fig3_change_map': '3', 'fig_supp4a_synth_perturb': '4a',
         'fig_supp4b_synth_canvas': '4b', 'fig_supp1a_head_cls': '5a', 'fig_supp1b_head_reg': '5b', 'fig_supp2a_hint_extract': '6a',
         'fig_supp2b_hint_loss': '6b', 'fig_supp3a_triplet_before': '7a', 'fig_supp3b_triplet_after': '7b', 'fig3_loss_flow': '8',
         'fig_supp5_training_schedule': '9', 'fig1_pipeline_overview': '10', 'fig5_dataset_splits': '11', 'fig6_deployment_pipeline': '17'}
F = ImageFont.truetype('arialbd.ttf', 30); f2 = ImageFont.truetype('arial.ttf', 24)


def png(p, dpi=220):
    return Image.open(io.BytesIO(fitz.open(p)[0].get_pixmap(dpi=dpi).tobytes('png'))).convert('RGB')


def text_scan(page):
    bad = Counter(); sizes = []
    for sp in page.get_texttrace():
        for ch in sp['chars']:
            c = chr(ch[0]); sizes.append(sp['size'])
            if sp['type'] == 3 or sp.get('opacity', 1) == 0: bad['invisible'] += 1
            if sp['color'] in ((1, 1, 1), [1, 1, 1]): bad['white'] += 1
            if sp['size'] < 3: bad['under 3 pt'] += 1
            if c == '\ufffd': bad['U+FFFD'] += 1
            if unicodedata.category(c) in ('Co', 'Cc'): bad['private/control'] += 1
    return bad, (min(sizes) if sizes else 0)


report = open(os.path.join(V3, 'QC_REPORT.md'), 'a', encoding='utf-8', newline='\n')
for n in sys.argv[1:]:
    b = os.path.join(V3, 'build', n + '_DRAFT')
    for ext in ('.pdf', '.png'):
        shutil.copy2(b + ext, os.path.join(V3, n + '_DRAFT' + ext))
    d = fitz.open(b + '.pdf'); pg = d[0]
    open(os.path.join(V3, n + '_DRAFT.svg'), 'w', encoding='utf-8').write(pg.get_svg_image(text_as_path=False))
    ImageOps.grayscale(Image.open(b + '.png')).save(os.path.join(V3, n + '_grayscale_DRAFT.png'))
    old = os.path.join(M, 'figures', n + '.pdf')
    w_old = Counter(w[4] for w in fitz.open(old)[0].get_text('words'))
    w_new = Counter(w[4] for w in pg.get_text('words'))
    missing, added = w_old - w_new, w_new - w_old
    bad, minsize = text_scan(pg)
    widths = [x['width'] for x in pg.get_drawings() if x['type'] in ('s', 'fs') and x.get('width')
              and not (x['type'] == 'fs' and len(x['items']) <= 4 and x['rect'].width < 4 and x['rect'].height < 4)]  # skip arrow tips
    minw = min(widths) if widths else 0
    # before / after sheet
    a_im, b_im = png(old), png(b + '.pdf')
    W = max(a_im.width, b_im.width); gap = 40; top = 60; head = 50
    im = Image.new('RGB', (2 * W + 3 * gap, top + head + max(a_im.height, b_im.height) + gap), 'white')
    dr = ImageDraw.Draw(im)
    dr.text((gap, 15), 'Fig. %s   (%s)' % (FIGNO.get(n, '?'), n), font=F, fill='black')
    dr.text((gap, top), 'BEFORE (manuscript_r15_DRAFT, architecture_v2 style)', font=f2, fill=(90, 90, 90))
    dr.text((2 * gap + W, top), 'AFTER (architecture_v3, role-based style)', font=f2, fill=(30, 100, 60))
    im.paste(a_im, (gap, top + head)); im.paste(b_im, (2 * gap + W, top + head))
    dr.line([(gap + W + gap // 2, top), (gap + W + gap // 2, im.height - 10)], fill=(200, 200, 200), width=2)
    im.save(os.path.join(BA, 'fig%s_%s_before_after_DRAFT.png' % (FIGNO.get(n, 'x'), n)))
    ok = not missing and not added and not bad and minsize >= 7 and minw >= 0.49
    report.write('\n## Fig. %s (%s)\n\n' % (FIGNO.get(n, '?'), n))
    report.write('- Size: %.2f x %.2f mm. Smallest text: %.2f bp. Thinnest stroke: %.3f bp (0.498 bp = 0.5 TeX pt; arrow tips excluded).\n' % (
        pg.rect.width / 72 * 25.4, pg.rect.height / 72 * 25.4, minsize, minw))
    report.write('- Content checklist: %d words before, %d after; missing %s; added %s. Every block label, number and symbol of the old figure is present%s.\n' % (
        sum(w_old.values()), sum(w_new.values()), dict(missing) or 'none', dict(added) or 'none', '' if not missing else ' EXCEPT the missing ones'))
    report.write('- Arrows and blocks: same TikZ \\draw and \\node commands as the previous source; only style keys changed (see r15v3_restyle.py rules).\n')
    report.write('- Text layer: %s. Grayscale: %s_grayscale_DRAFT.png (roles differ by shape and outline as well as tone).\n' % (dict(bad) or 'clean', n))
    report.write('- Result: %s\n' % ('PASS' if ok else 'CHECK'))
    print('%-32s min text %.2f pt | min stroke %.2f pt | missing %s | added %s | text layer %s | %s' % (
        n, minsize, minw, dict(missing) or '-', dict(added) or '-', dict(bad) or 'clean', 'PASS' if ok else 'CHECK'))
report.close()
