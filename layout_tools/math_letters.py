"""List the Latin letters used as math symbols in the section sources (word labels in \\mathrm etc. excluded). Read-only."""
import re, glob, collections, string
c = collections.Counter()
for f in glob.glob(r'C:\Journal_Paper\manuscript\sections_rewritten\*.tex'):
    s = open(f, encoding='utf-8').read()
    for m in re.findall(r'\$[^$]+\$|\\begin\{(?:equation|align)\}.*?\\end\{(?:equation|align)\}', s, re.S):
        m = re.sub(r'\\(?:mathrm|text|operatorname|mathtt|texttt|label|begin|end)\{[^}]*\}', '', m)
        m = re.sub(r'\\[A-Za-z]+', '', m)
        for ch in re.findall(r'[A-Za-z]', m):
            c[ch] += 1
print('used:', ' '.join('%s:%d' % (k, c[k]) for k in sorted(c)))
print('free:', ' '.join(x for x in string.ascii_letters if x not in c))
