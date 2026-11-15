"""Round 12, Step 2 (approved 2026-11-15): replace Section 4.3 (lines 49-64 of 04_proposed_methodology.tex)
with the approved draft, minus "but spatially critical". Byte-safe: every other byte of the file is unchanged.
The ten math expressions are checked byte for byte before writing.
Usage: python apply_section_4_3.py <draft.tex>"""
import re, sys

P = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
data = open(P, 'rb').read()
L = data.split(b'\n')
assert L[48].startswith(b'\\subsection{Architectural Alignment and Change Mapping}'), L[48][:60]
assert L[63].startswith(b'These changes follow from the defects'), L[63][:60]
assert L[64] == b'\r' and L[65].startswith(b'\\subsection{Instance-Level Sample Synthesis}')
old_block = b'\n'.join(L[48:64])

draft = open(sys.argv[1], 'rb').read().decode('utf-8').replace('\r\n', '\n')
a = 'which are visually subtle but spatially critical.'
assert draft.count(a) == 1
draft = draft.replace(a, 'which are visually subtle.')
lines = draft.rstrip('\n').split('\n')
assert lines[0] == r'\subsection{Differences from the Baseline}' and lines[1] == r'\label{subsec:change_mapping}'

# line endings as in the surrounding file: heading, label and blank lines CRLF; paragraph lines LF
out = []
for ln in lines:
    if ln == '' or ln.startswith('\\subsection') or ln.startswith('\\label'):
        out.append(ln + '\r')
    else:
        out.append(ln)
new_block = '\n'.join(out).encode('utf-8')

MATH = re.compile(rb'\$[^$]+\$')
mo, mn = MATH.findall(old_block), MATH.findall(new_block)
print('math expressions: old %d, new %d' % (len(mo), len(mn)))
assert sorted(mo) == sorted(mn), (sorted(set(mo) ^ set(mn)))
for m in mn:
    print('   byte-identical:', m.decode())

new = data.replace(old_block, new_block, 1)
assert new.count(new_block) == 1 and data.count(old_block) == 1
# everything outside the block unchanged
i = data.index(old_block)
assert new[:i] == data[:i] and new[i + len(new_block):] == data[i + len(old_block):]
open(P, 'wb').write(new)
print('written: %d -> %d bytes; lines %d -> %d' % (len(data), len(new), data.count(b'\n'), new.count(b'\n')))
