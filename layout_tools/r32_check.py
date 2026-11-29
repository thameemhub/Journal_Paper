"""Round 32 check: numbers in the humanized PDF must equal those of r31 (only wording changes)."""
import re, sys
from collections import Counter
import fitz

a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
ta = ''.join(p.get_text() for p in a)
tb = ''.join(p.get_text() for p in b)
num = lambda t: Counter(re.findall(r'\d+(?:[.,]\d+)*', t))
na, nb = num(ta), num(tb)
print('pages r31 / r32:', len(a), '/', len(b))
print('numbers only in r31:', dict(na - nb) or 'none')
print('numbers only in r32:', dict(nb - na) or 'none')
wa, wb = len(ta.split()), len(tb.split())
print('words r31 / r32: %d / %d' % (wa, wb))
for pat in ('—', '– ', ' -- ', 'Two observations', 'Dissection', 'hallucinat', 'Behavioral Dynamics'):
    print('%r in r32: %d' % (pat, tb.count(pat)))
