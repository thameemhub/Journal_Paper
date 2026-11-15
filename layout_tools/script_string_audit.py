"""Round 9: audit Python scripts for string literals that can damage LaTeX text. Read-only; runs none of the scripts.
Usage: python script_string_audit.py <dir> [<dir> ...]
Per script:
  A  doubled-apostrophe break: two string literals written with nothing between them ('...''...'), which silently
     ends a raw string and starts an ordinary one (the cause of the page-26 damage)
  B  ordinary (non-raw) string literal in which backslash + t n r f b v a 0 x is followed by a letter, so that Python
     turns the start of a LaTeX command into a control character (\\textit -> TAB + extit)
  C  ordinary string literal containing other single backslashes before a letter (kept by Python today with a
     warning, e.g. \\m, \\c, \\l; fragile)
  D  ordinary string literals in which every backslash is doubled (correct, listed as a count only)
  raw  count of raw string literals containing a backslash (correct)"""
import glob, io, os, re, sys, tokenize

rows = []
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, '*.py'))):
        A, B, C = [], [], []
        nD = nraw = 0
        try:
            toks = list(tokenize.generate_tokens(io.open(f, encoding='utf-8', errors='replace').readline))
        except Exception as e:
            rows.append((f, 'TOKENIZE ERROR %s' % e, [], [], [], 0, 0))
            continue
        prev = None
        for t in toks:
            if t.type == tokenize.STRING:
                m = re.match(r'([A-Za-z]*)(\'\'\'|"""|\'|")', t.string)
                prefix, q = m.group(1).lower(), m.group(2)
                body = t.string[len(m.group(0)):-len(q)]
                if prev is not None and prev.type == tokenize.STRING and prev.end == t.start:
                    A.append((t.start[0], (prev.string[-30:] + t.string[:40]).replace('\n', ' ')))
                if 'b' in prefix and 'r' not in prefix and False:
                    pass
                if '\\' in body:
                    if 'r' in prefix:
                        nraw += 1
                    else:
                        stripped = body.replace('\\\\', '')
                        bad = re.findall(r'\\[tnrfbva0x][A-Za-z]{2,}', stripped)
                        # \n or \t followed by a letter is very often a real newline/tab before a word; keep only LaTeX-looking ones
                        latex = [x for x in bad if re.match(r'\\(t(ext|imes|au|heta|abular|op|ilde|o\b)|n(ewline|abla|eq|oindent|u\b|ormalsize)|r(ightarrow|ho|ef|m\b|ule|aggedright)|'
                                                           r'f(rac|ootnote|box|orall)|b(egin|f\b|ar|oldsymbol|eta|ibitem|ullet|ottomrule|ig)|v(ec|space|ert|arepsilon)|a(lpha|pprox|ddlinespace))', x)]
                        other = re.findall(r'\\[A-Za-z]', re.sub(r'\\[tnrfbva0x\'"\\N]|\\u[0-9a-fA-F]{4}', '', stripped))
                        if latex:
                            B.append((t.start[0], ' '.join(sorted(set(latex)))[:80]))
                        elif other:
                            C.append((t.start[0], ' '.join(sorted(set(other)))[:60]))
                        elif '\\\\' in body:
                            nD += 1
            if t.type not in (tokenize.NL, tokenize.COMMENT):
                prev = t
        rows.append((f, '', A, B, C, nD, nraw))

for f, err, A, B, C, nD, nraw in rows:
    risk = 'A' * bool(A) + 'B' * bool(B) + 'C' * bool(C)
    print('%-58s risk %-3s | A %d | B %d | C %d | doubled-backslash literals %d | raw literals %d %s' % (
        os.path.relpath(f, r'C:\Journal_Paper').replace('\\', '/'), risk or '-', len(A), len(B), len(C), nD, nraw, err))
    for ln, s in A:
        print('      A line %d: %s' % (ln, s))
    for ln, s in B:
        print('      B line %d: %s' % (ln, s))
    for ln, s in C[:6]:
        print('      C line %d: %s' % (ln, s))
print('\nscripts: %d | with A: %d | with B: %d | with C: %d' % (
    len(rows), sum(1 for r in rows if r[2]), sum(1 for r in rows if r[3]), sum(1 for r in rows if r[4])))
