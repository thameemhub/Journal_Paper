"""Replace the manual-minipage biography block with the class's \\biophoto macro (template convention:
two sketches side by side, then the next row). The three biography texts are copied byte-for-byte from the
current file; the script asserts that they are unchanged. Photos: grayscale copies in \\ArtDir (= \\jobname/).
Usage: python bio_biophoto.py"""
import re
BS = chr(92)
P = r'C:\Journal_Paper\manuscript\main_ijprai_rewritten.tex'
raw = open(P, 'rb').read()
nl = '\r\n' if b'\r\n' in raw else '\n'
s = raw.decode('utf-8')
start = s.index(BS + 'section*{Biographical Sketch and Photo}')
end = s.index(BS + 'end{document}')
old = s[start:end]
# biography texts: the line after "\figurecaptionfont\baselineskip=10pt" in each minipage
texts = re.findall(re.escape(BS + 'figurecaptionfont' + BS + 'baselineskip=10pt') + r'\r?\n(.*?)\r?\n' + re.escape(BS + 'end{minipage}'), old, re.S)
assert len(texts) == 3, len(texts)
intro = 'Upon acceptance of an article, a brief biographical sketch and photograph of each author are to be supplied to the Publisher.'
assert intro in old
photos = ['author1_sulthan_1x13_gray.png', 'author2_lingesh_1x13_gray.png', 'author3_george_1x13_gray.png']
L = [BS + 'section*{Biographical Sketch and Photo}', '', intro, '',
     '% Layout round 5: class \\biophoto macro (2.3 in sketch, 1.0 x 1.3 in photo, 8/10 pt text), two sketches per row',
     '% as in the template sample. The template\'s \\vglue-1.75truein pairing assumes 1.75 in sketches; these are taller,',
     '% so the pair is set with \\hfill on one line instead. Photos are grayscale copies (template: black-and-white only)',
     '% in \\ArtDir = \\jobname/; the colour originals in main_ijprai/ and profile/ are unchanged.',
     BS + 'biophoto{' + photos[0] + '}{' + texts[0] + '}' + BS + 'hfill',
     BS + 'biophoto{' + photos[1] + '}{' + texts[1] + '}', '',
     BS + 'biophoto{' + photos[2] + '}{' + texts[2] + '}', '', '']
new = nl.join(L)
s2 = s[:start] + new + s[end:]
# self-check: every biography text survives verbatim, once
for t in texts:
    assert s2.count(t) == 1
open(P, 'wb').write(s2.encode('utf-8'))
print('biography block replaced; texts verified verbatim:', [len(t) for t in texts])
