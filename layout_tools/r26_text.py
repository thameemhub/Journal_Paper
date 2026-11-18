"""Round 26: Table 10 (few-shot results on the external dataset) - remove the rows "FNR Defective_cap" and "FNR Dirt"
and the column "V4-V0 (paired)". Author's instruction 2026-11-18. Remaining cells unchanged; the table note loses the
sentence that described the removed column and says where the paired differences are reported (text of Sec. 7).
The table block is rewritten by a deterministic transform; apply_to() is reused by r26_integrity.py."""
import os, re
ROOT = r'C:\Journal_Paper'
M = os.path.join(ROOT, 'manuscript_r26_DRAFT')
F = 'sections_rewritten/07_results_comparative_analysis.tex'
START = r'\caption{Few-Shot Adaptation on the External Dataset ($K{=}10$, Five Seeds)}'
END = r'\end{table}'

OLD_SPEC = r'\begin{tlaybody}{T{90pt} T{81pt} T{81pt} T{89pt}}'
NEW_SPEC = r'\begin{tlaybody}{T{120pt} T{105pt} T{105pt}}'
OLD_HEAD = r'\tlayhead Metric & \tlayhead $V0$ (TFA, cosine) & \tlayhead $V4$ (Extreme R-CNN) & \tlayhead $V4-V0$ (paired) \\'
NEW_HEAD = r'\tlayhead Metric & \tlayhead $V0$ (TFA, cosine) & \tlayhead $V4$ (Extreme R-CNN) \\'
OLD_NOTE = r' Last column: $V4-V0$, mean\,$\pm$\,standard deviation of the five per-seed differences and the paired bootstrap interval.'
NEW_NOTE = r' Paired differences $V4-V0$ and their bootstrap intervals are given in the text.'
DROP_ROWS = (r'\quad $\mathrm{FNR}$ \textit{Defective\_cap}', r'\quad $\mathrm{FNR}$ \textit{Dirt}')


def transform(block):
    eol = '\r\n' if '\r\n' in block else '\n'
    lines = block.split(eol)
    out, i, body = [], 0, False
    while i < len(lines):
        l = lines[i]
        if l.startswith(DROP_ROWS):                      # row = this line + its interval line
            i += 2
            continue
        if l == r'\midrule':
            body = True
        elif l == r'\bottomrule':
            body = False
        elif body:
            cells = l.split(' & ')
            assert len(cells) == 4, l
            last = cells[3]
            tail = re.search(r'( \\\\(\[2pt\])?)$', last).group(1)
            l = ' & '.join(cells[:3]) + tail
        out.append(l)
        i += 1
    b = eol.join(out)
    for o, n in ((OLD_SPEC, NEW_SPEC), (OLD_HEAD, NEW_HEAD), (OLD_NOTE, NEW_NOTE)):
        assert b.count(o) == 1, o
        b = b.replace(o, n)
    return b


def apply_to(base):
    p = os.path.join(base, F)
    s = open(p, 'rb').read().decode('utf-8')
    a = s.index(START)
    b = s.index(END, a) + len(END)
    s = s[:a] + transform(s[a:b]) + s[b:]
    open(p, 'wb').write(s.encode('utf-8'))


if __name__ == '__main__':
    apply_to(M)
    print('Table 10 rewritten')
