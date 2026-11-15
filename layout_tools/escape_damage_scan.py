"""Round 9: scan the manuscript sources for damage left by escape-sequence handling in earlier scripts. Read-only.
Usage: python escape_damage_scan.py [out.json]
Classes:
  ctrl   control characters: TAB BS FF VT BEL, NUL, and CR not followed by LF (TAB is reported with its context;
         a TAB used as indentation at the start of a line is counted separately)
  nobs   command names that lost their backslash (extit, extbf, rac, imes, ightarrow, ...)
  nl     a line that starts with the tail of a command whose backslash+first letter became a line break (\\n, \\r)
  eol    a line ending in a single backslash where a row end (double backslash) is expected
  nonascii  any non-ASCII byte
"""
import glob, io, json, os, re, sys

M = r'C:\Journal_Paper\manuscript'
FILES = ([os.path.join(M, 'main_ijprai_rewritten.tex'), os.path.join(M, 'cmex-tounicode.tex'), os.path.join(M, 'references.bib')]
         + sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex')))
         + sorted(glob.glob(os.path.join(M, 'figures', 'src', '*.tex'))))

CTRL = {0x00: 'NUL', 0x07: 'BEL (\\a)', 0x08: 'BS (\\b)', 0x09: 'TAB (\\t)', 0x0b: 'VT (\\v)', 0x0c: 'FF (\\f)'}
# tails of commands after the escape letter was eaten: \t \f \b \r \n \v \a + rest
TAILS = {
    't': ['extit', 'extbf', 'extrm', 'exttt', 'extsc', 'extsf', 'ext', 'extsuperscript', 'extsubscript', 'extwidth', 'extcolor',
          'imes', 'au', 'heta', 'o', 'abular', 'abularx', 'able', 'ilde', 'op', 'oprule', 'ag', 'exorpdfstring', 'iny', 'hanks',
          'riangle', 'odo', 'ikz', 'frac', 'extheight', 'ableofcontents', 'ypeout', 'he', 'hinspace', 'itle', 'oday', 'extasciitilde'],
    'f': ['rac', 'ootnote', 'ootnotesize', 'igurename', 'box', 'orall', 'lat', 'lushleft', 'ontsize', 'i', 'ill', 'ontseries', 'boxsep', 'ootnotemark'],
    'b': ['egin', 'f', 'ar', 'oldsymbol', 'eta', 'ibitem', 'ibliography', 'ibliographystyle', 'ullet', 'ig', 'igg', 'ottomrule', 'm', 'aselineskip',
          'ackslash', 'igl', 'igr', 'oxed', 'inom', 'ody', 'iophoto', 'igskip', 'ot', 'ecause'],
    'r': ['ightarrow', 'ho', 'ef', 'm', 'ule', 'aggedright', 'enewcommand', 'ight', 'angle', 'equire', 'aisebox', 'ange', 'eturn', 'otatebox', 'elax', 'ightmark', 'owcolor'],
    'n': ['ewline', 'abla', 'eq', 'u', 'ode', 'oindent', 'ewcommand', 'ormalsize', 'ot', 'otin', 'onumber', 'ewpage', 'eg', 'i', 'ormalfont', 'ewlength', 'ame', 'ocite', 'ormalcolor'],
    'v': ['ec', 'space', 'ert', 'arepsilon', 'box', 'dots', 'fill', 'skip', 'arphi', 'ee', 'artheta', 'phantom', 'ersion'],
    'a': ['lpha', 'pprox', 'st', 'ddlinespace', 'rraystretch', 'nd', 'cute', 'uthor', 'bove', 'ddtolength', 'ddcontentsline', 'lgorithmicrequire', 'ngle', 'ppendix'],
}
ALLTAILS = sorted({t for v in TAILS.values() for t in v if len(t) >= 3}, key=len, reverse=True)
# a backslash-less command tail: not preceded by a letter or a backslash, followed by { [ _ ^ or a non-letter in a math-like context
NOBS = re.compile(r'(?<![A-Za-z\\])(' + '|'.join(map(re.escape, ALLTAILS)) + r')(?=[\{\[])')
NOBS_WORD = re.compile(r'(?<![A-Za-z\\])(extit|extbf|extrm|exttt|extsc|ewline|abular|abularx|ightarrow|imes|oprule|ottomrule|oindent|ormalsize|ootnotesize|'
                       r'aggedright|ddlinespace|oldsymbol|ibitem|egin|lpha|pprox|heta|abla|arepsilon|ullet|orall|onumber|ightmark|aselineskip)(?![A-Za-z])')
ENGLISH_OK = {'ext', 'box', 'ref', 'fill', 'skip', 'ill', 'bar', 'big', 'hat', 'vec', 'and', 'the', 'bot', 'not', 'box', 'lat', 'top', 'tag', 'name', 'node', 'body',
              'able', 'range', 'angle', 'right', 'because', 'above', 'title', 'today', 'thanks', 'version', 'author', 'appendix', 'return', 'require', 'relax', 'rule', 'eta'}

out = []


def add(cls, f, line, col, damaged, context, note=''):
    out.append(dict(cls=cls, file=os.path.relpath(f, M).replace('\\', '/'), line=line, col=col, damaged=damaged, context=context, note=note))


def show(b):
    """bytes -> printable text with control characters made visible"""
    s = b.decode('utf-8', errors='replace')
    return ''.join('<%s>' % {9: 'TAB', 8: 'BS', 12: 'FF', 11: 'VT', 7: 'BEL', 13: 'CR', 0: 'NUL'}[ord(c)] if ord(c) in (9, 8, 12, 11, 7, 13, 0) else c for c in s)


summary = {}
for f in FILES:
    data = open(f, 'rb').read()
    crlf, lone_cr, lf = data.count(b'\r\n'), len(re.findall(rb'\r(?!\n)', data)), len(re.findall(rb'(?<!\r)\n', data))
    indent_tabs = 0
    lines = re.split(rb'\r\n|\n', data)
    in_tab = False
    for n, raw in enumerate(lines, 1):
        # control characters
        for m in re.finditer(rb'[\x00\x07\x08\x09\x0b\x0c]|\r', raw):
            ch = m.group(0)[0]
            if ch == 0x09 and raw[:m.start()].strip(b'\t ') == b'':
                indent_tabs += 1
                continue
            name = CTRL.get(ch, 'CR (\\r) not followed by LF')
            add('ctrl', f, n, m.start() + 1, name, show(raw[max(0, m.start() - 40):m.end() + 40]))
        text = raw.decode('utf-8', errors='replace')
        # non-ASCII
        for m in re.finditer(r'[^\x00-\x7f]', text):
            add('nonascii', f, n, m.start() + 1, 'U+%04X' % ord(m.group(0)), text[max(0, m.start() - 30):m.end() + 30])
        # commands without backslash
        seen = set()
        for rx in (NOBS, NOBS_WORD):
            for m in rx.finditer(text):
                if m.start() in seen:
                    continue
                w = m.group(1)
                if rx is NOBS and w in ENGLISH_OK and not re.match(r'[\{]', text[m.end():m.end() + 1]):
                    continue
                if rx is NOBS and w in ENGLISH_OK and text[m.end():m.end() + 1] == '[':
                    continue
                seen.add(m.start())
                add('nobs', f, n, m.start() + 1, w, show(raw[max(0, m.start() - 40):m.end() + 40]))
        # line starting with a command tail after an eaten \n or \r
        s = text.lstrip()
        for t in sorted(TAILS['n'] + TAILS['r'], key=len, reverse=True):
            if len(t) >= 3 and re.match(re.escape(t) + r'(?![A-Za-z])', s) and t not in ENGLISH_OK and n > 1:
                add('nl', f, n, 1, t, show(lines[n - 2][-40:]) + ' <LINE BREAK> ' + show(raw[:50]))
                break
        # single backslash at end of line inside tabular/align
        if re.search(r'\\begin\{(tabular|tabularx|align|aligned|array|eqnarray)', text):
            in_tab = True
        if in_tab and re.search(r'(?<!\\)\\\s*$', text) and not re.search(r'\\\\\s*$', text):
            add('eol', f, n, len(text), 'single backslash at end of row', show(raw[-60:]))
        if re.search(r'\\end\{(tabular|tabularx|align|aligned|array|eqnarray)', text):
            in_tab = False
    summary[os.path.relpath(f, M).replace('\\', '/')] = dict(bytes=len(data), crlf=crlf, lf=lf, lone_cr=lone_cr, indent_tabs=indent_tabs)

print('files scanned: %d' % len(FILES))
for k, v in summary.items():
    print('  %-58s %7d bytes | CRLF %4d | LF %4d | lone CR %d | indentation TABs %d' % (k, v['bytes'], v['crlf'], v['lf'], v['lone_cr'], v['indent_tabs']))
print()
for cls in ('ctrl', 'nobs', 'nl', 'eol', 'nonascii'):
    hits = [o for o in out if o['cls'] == cls]
    print('== %s: %d' % (cls, len(hits)))
    for o in hits:
        print('  %s:%d:%d  [%s]  %s' % (o['file'], o['line'], o['col'], o['damaged'], o['context']))
if len(sys.argv) > 1:
    json.dump(dict(summary=summary, hits=out), io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
