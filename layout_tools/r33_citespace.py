"""Round 33 step 2: superscript citations attach directly to the word, as in the template (text\\cite{...}).
Removes a tie or space immediately before \\citep{ / \\cite{. Format only."""
import os, re, sys, glob

B = sys.argv[1]
n = 0
for f in [os.path.join(B, 'main_ijprai_rewritten.tex')] + sorted(glob.glob(os.path.join(B, 'sections_rewritten', '*.tex'))):
    s = open(f, 'rb').read().decode('utf-8')
    s2, k = re.subn(r'(?<=[^\s~])[ ~]+(\\cite[pt]?\{)', r'\1', s)
    if k:
        open(f, 'wb').write(s2.encode('utf-8'))
        n += k
print('citations attached:', n)
