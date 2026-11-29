"""Round 34: numbers outside the new Section 4.1 must equal r33."""
import re, glob, sys
from collections import Counter


def nums(d, cut):
    c = Counter()
    for f in [d + '/main_ijprai_rewritten.tex'] + sorted(glob.glob(d + '/sections_rewritten/*.tex')):
        s = open(f, encoding='utf-8').read()
        if cut:
            s = re.sub(r'\\subsection\{Overall framework\}.*?\\label\{fig:overall_architecture\}', '', s, flags=re.S)
        c += Counter(re.findall(r'\d+(?:\.\d+)?', s))
    return c


a, b = nums(sys.argv[1], False), nums(sys.argv[2], True)
print('numbers changed outside the new subsection:', dict(a - b) or 'none', dict(b - a) or 'none')
