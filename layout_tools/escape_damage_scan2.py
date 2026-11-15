"""Round 9, second pass (read-only): checks that do not depend on a fixed word list.
 A. For every command \\name used anywhere in the sources whose first letter is one of t n r b f v a,
    look for the tail name[1:] standing alone (not after a backslash or a letter). Short tails (< 4 letters) are
    searched only inside math.
 B. Literal two-character escapes left as text: backslash + t/n/r/f/b/v/a followed by a non-letter.
 C. Doubled backslash directly before a command name outside tabular/align/array environments.
 D. Files pulled in by \\input / \\include / \\includegraphics from the main file, to show the scan covered them.
Usage: python escape_damage_scan2.py"""
import glob, os, re

M = r'C:\Journal_Paper\manuscript'
FILES = ([os.path.join(M, 'main_ijprai_rewritten.tex'), os.path.join(M, 'references.bib')]
         + sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')))
         + sorted(glob.glob(os.path.join(M, 'figures', 'src', '*.tex'))))
txt = {f: open(f, encoding='utf-8', errors='replace', newline='').read() for f in FILES}
rel = lambda f: os.path.relpath(f, M).replace('\\', '/')

cmds = set()
for s in txt.values():
    cmds |= set(re.findall(r'\\([A-Za-z]+)', s))
tails = sorted({c[1:] for c in cmds if c[0] in 'tnrbfva' and len(c) > 1})
ENGLISH = set('''he ext op able ag ex ox ill and nd ar ig ot or ode ame ef ule ight ange eq box bar big hat vec the bot not top tag name node body
range angle right because above title today thanks version author appendix return require relax rule eta egin skip fill ee in at old i u o m f
st is it id an as ox on of to up we be by if so do no us am my me he she all any ask ear end eat our out own use one two ten row raw lat low
oxed ext able hanks itle oday ersion uthor ppendix eturn equire elax ule ange ngle ight ecause bove ame ode ody small tiny
'''.split())
print('commands in use: %d | tails to test: %d' % (len(cmds), len(tails)))

print('\n== A. command tails without a backslash')
n = 0
for f, s in txt.items():
    math_spans = [(m.start(), m.end()) for m in re.finditer(r'\$[^$]*\$|\\begin\{(equation|align|eqnarray)\*?\}.*?\\end\{\1\*?\}', s, re.S)]
    in_math = lambda p: any(a <= p < b for a, b in math_spans)
    for t in tails:
        for m in re.finditer(r'(?<![A-Za-z\\@])' + re.escape(t) + r'(?![A-Za-z])', s):
            p = m.start()
            line = s.count('\n', 0, p) + 1
            ls = s.rfind('\n', 0, p) + 1
            if s[ls:p].lstrip().startswith('%') or '%' in s[ls:p].replace('\\%', ''):
                continue
            if len(t) < 4:
                if not in_math(p):
                    continue
                # inside \mathrm{...}, \text{...}, \label{...}, \ref{...} a short word is a label, not a command
                before = s[max(0, p - 60):p]
                if re.search(r'\\(mathrm|text|textit|textbf|mathtt|texttt|label|ref|operatorname|mathit|mathbf|mathcal)\{[^}]*$', before):
                    continue
                if len(t) == 1:
                    continue
            elif t in ENGLISH or t.lower() in ENGLISH:
                continue
            else:
                # a long tail that is an ordinary word in running text is not damage unless followed by { [ or in math
                nxt = s[m.end():m.end() + 1]
                if nxt not in '{[' and not in_math(p) and s[max(0, p - 1):p] not in ('\t', '\x0c', '\x08', '\x0b', '\x07', '\r', '\n'):
                    continue
                if s[max(0, p - 1):p] == '\n' and nxt not in '{[':
                    continue
            n += 1
            print('  %s:%d  [%s]  %r' % (rel(f), line, t, s[max(0, p - 45):m.end() + 45]))
print('  hits:', n)

print('\n== B. literal escapes left as text (backslash + t n r f b v a + non-letter)')
n = 0
for f, s in txt.items():
    for m in re.finditer(r'(?<!\\)\\[tnrfbva](?![A-Za-z@])', s):
        line = s.count('\n', 0, m.start()) + 1
        n += 1
        print('  %s:%d  %r' % (rel(f), line, s[max(0, m.start() - 45):m.end() + 45]))
print('  hits:', n)

print('\n== C. doubled backslash before a command, outside table/alignment environments')
n = 0
for f, s in txt.items():
    env = [(m.start(), m.end()) for m in re.finditer(
        r'\\begin\{(tabular\*?|tabularx|align\*?|aligned|array|eqnarray\*?|cases|algorithmic|tikzpicture|center|minipage)\}.*?\\end\{\1\}', s, re.S)]
    for m in re.finditer(r'\\\\[A-Za-z]{2,}', s):
        if any(a <= m.start() < b for a, b in env):
            continue
        line = s.count('\n', 0, m.start()) + 1
        n += 1
        print('  %s:%d  %r' % (rel(f), line, s[max(0, m.start() - 45):m.end() + 30]))
print('  hits:', n)

print('\n== D. files read by the main file')
main = txt[os.path.join(M, 'main_ijprai_rewritten.tex')]
for a in re.findall(r'^[^%\n]*\\(?:input|include|bibliography)\{([^}]+)\}', main, re.M):
    print('  input:', a)
inc = set()
for f, s in txt.items():
    if 'figures' + os.sep + 'src' in f:
        continue
    inc |= set(re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', s))
print('  graphics included: %d' % len(inc))
for a in sorted(inc):
    print('    %s%s' % (a, '' if os.path.isfile(os.path.join(M, a)) else '   <-- NOT FOUND'))
