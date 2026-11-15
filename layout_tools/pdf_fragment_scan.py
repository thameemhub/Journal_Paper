"""Round 9: scan a PDF's text layer for fragments of damaged commands and for control characters. Read-only.
Usage: python pdf_fragment_scan.py <pdf> [<pdf> ...]"""
import re, sys, fitz

FRAG = ['extit', 'extbf', 'extrm', 'exttt', 'extsc', 'ewline', 'abular', 'ightarrow', 'oprule', 'ottomrule', 'oindent', 'ootnotesize',
        'ormalsize', 'aggedright', 'ddlinespace', 'oldsymbol', 'ibitem', 'egin{', 'lpha', 'pprox', 'abla', 'arepsilon', 'ullet', 'onumber',
        'extwidth', 'extcolor', 'ewcommand', 'enewcommand', 'includegraphics', 'mathrm', 'mathbf', 'textit', 'textbf', 'begin{', 'end{',
        'label{', 'ref{', 'cite{', 'citep{', 'caption{', 'todo', 'TODO', 'RERUN', 'FIXME', 'XXX', '??']
WORDS = re.compile(r'(?<![A-Za-z])(rac|imes|heta|au|ho|eq|ilde)(?=[\{_^])')
for path in sys.argv[1:]:
    d = fitz.open(path)
    print('== %s (%d pages)' % (path, d.page_count))
    n = 0
    for i, pg in enumerate(d):
        t = pg.get_text()
        for m in re.finditer(r'[\x00-\x08\x0b-\x1f\x7f]|\t', t):
            n += 1
            print('  page %d: control character U+%04X | %r' % (i + 1, ord(m.group(0)), t[max(0, m.start() - 30):m.end() + 30]))
        for f in FRAG:
            for m in re.finditer(re.escape(f), t):
                a = t[max(0, m.start() - 1):m.start()]
                if f[0].islower() and f not in ('todo',) and a.isalpha() and f not in ('textit', 'textbf', 'mathrm', 'mathbf', 'includegraphics'):
                    continue  # inside an ordinary word (e.g. "context", "alpha")
                n += 1
                print('  page %d: "%s" | %r' % (i + 1, f, ' '.join(t[max(0, m.start() - 40):m.end() + 40].split())))
        for m in WORDS.finditer(t):
            n += 1
            print('  page %d: "%s" | %r' % (i + 1, m.group(1), ' '.join(t[max(0, m.start() - 40):m.end() + 40].split())))
        for m in re.finditer(r'\\[A-Za-z]+', t):
            n += 1
            print('  page %d: backslash command in text "%s" | %r' % (i + 1, m.group(0), ' '.join(t[max(0, m.start() - 40):m.end() + 40].split())))
    print('  hits: %d' % n)
