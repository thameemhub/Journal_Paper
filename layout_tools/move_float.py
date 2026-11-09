"""Move one figure environment (found by its includegraphics file) to just before an anchor string.
Keeps the file's line endings and the float body byte-identical; optionally changes only the placement option.
Usage: python move_float.py <tex> <figfile.pdf> <anchor text> [placement]"""
import sys, re
BS = chr(92)
p, fig, anchor = sys.argv[1:4]
place = sys.argv[4] if len(sys.argv) > 4 else None
raw = open(p, 'rb').read()
nl = '\r\n' if b'\r\n' in raw else '\n'
s = raw.decode('utf-8')
k = s.index('{figures/' + fig + '}')
i0 = s.rindex(BS + 'begin{figure}', 0, k)
i1 = s.index(BS + 'end{figure}', k) + len(BS + 'end{figure}')
while s[i1:i1 + len(nl)] == nl:
    i1 += len(nl)
blk = s[i0:i1].rstrip('\r\n')
s = s[:i0] + s[i1:]
if place:
    head = BS + 'begin{figure}'
    m = re.match(re.escape(head) + r'(\[[^\]]*\])?', blk)
    blk = head + '[' + place + ']' + blk[m.end():]
t = s.index(anchor)
s = s[:t] + blk + nl + nl + s[t:]
open(p, 'wb').write(s.encode('utf-8'))
print('moved', fig, 'before', repr(anchor[:40]), 'line ending', repr(nl))
