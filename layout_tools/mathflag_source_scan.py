"""Flag 2 diagnosis: scan the active LaTeX sources for Greek-letter commands, text-mode Greek, non-ASCII bytes
and subscript/superscript label forms. Read-only.  Usage: python mathflag_source_scan.py <out_dir>"""
import os, re, sys, json, collections, glob

M = r'C:\Journal_Paper\manuscript'
OUT = sys.argv[1]
GREEK = ('alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho '
         'varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon '
         'Phi Psi Omega').split()
MACROS = {'thetabase': 'theta', 'thetat': 'theta', 'lambdad': 'lambda', 'lambdat': 'lambda', 'gammaconf': 'gamma'}
rx = re.compile(r'\\(' + '|'.join(GREEK + list(MACROS)) + r')(?![A-Za-z])')
rx_text = re.compile(r'\\(text(?:' + '|'.join(GREEK) + r')|textmu|micro|si\{|SI\{|upmu|up(?:' + '|'.join(GREEK) + r'))(?![A-Za-z])')

main = open(os.path.join(M, 'main_ijprai_rewritten.tex'), encoding='utf-8').read()
files = ['main_ijprai_rewritten.tex'] + re.findall(r'\\input\{(sections_rewritten/[^}]*)\}', main) + \
        ['figures/src/notation.tex', 'figures/src/tablestyle.tex', 'figures/src/tablestyleA.tex', 'figures/src/figstyle.tex']
figs = sorted(set(re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{figures/([^}/]*)\.pdf\}',
                             ''.join(open(os.path.join(M, f), encoding='utf-8').read() for f in files[1:14]))))
fig_files = ['figures/src/%s.tex' % f for f in figs if os.path.isfile(os.path.join(M, 'figures/src/%s.tex' % f))]
no_src = [f for f in figs if not os.path.isfile(os.path.join(M, 'figures/src/%s.tex' % f))]

occ = []
nonascii = {}
textgreek = []
subs = collections.Counter()
sub_examples = collections.defaultdict(list)
for f in files + fig_files:
    raw = open(os.path.join(M, f), 'rb').read()
    na = [b for b in raw if b > 0x7F]
    nonascii[f] = len(na)
    for i, line in enumerate(raw.decode('utf-8', errors='replace').split('\n'), 1):
        body = re.sub(r'(?<!\\)%.*', '', line)
        for m in rx.finditer(body):
            name = m.group(1)
            # the construct: command plus an immediately following sub/superscript
            tail = body[m.end():]
            mt = re.match(r'\s*((?:[_^]\s*(?:\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+|.))*)', tail)
            occ.append(dict(file=f, line=i, cmd=name, greek=MACROS.get(name, name), construct='\\' + name + (mt.group(1) if mt else ''),
                            context=body[max(0, m.start() - 70):m.end() + 70].strip()))
        for m in rx_text.finditer(body):
            textgreek.append(dict(file=f, line=i, cmd=m.group(0), context=body[max(0, m.start() - 60):m.end() + 60]))
        # subscript / superscript label forms (multi-letter content)
        for m in re.finditer(r'[_^]\s*\{((?:[^{}]|\{[^{}]*\})*)\}', body):
            c = m.group(1).strip()
            letters = re.sub(r'\\[A-Za-z]+|[^A-Za-z]', '', c)
            if re.fullmatch(r'\\mathrm\{[^{}]*\}', c):
                form = r'\mathrm{word}'
            elif re.fullmatch(r'\\text\{[^{}]*\}', c):
                form = r'\text{word}'
            elif re.fullmatch(r'\\textrm\{[^{}]*\}', c):
                form = r'\textrm{word}'
            elif re.fullmatch(r'\\mathit\{[^{}]*\}', c):
                form = r'\mathit{word}'
            elif re.fullmatch(r'\\mathsf\{[^{}]*\}|\\textsf\{[^{}]*\}', c):
                form = 'sans word'
            elif re.fullmatch(r'[A-Za-z]{2,}', c):
                form = 'bare multi-letter (italic, set as a product of variables)'
            elif re.fullmatch(r'[A-Za-z]', c) or re.fullmatch(r'\\[A-Za-z]+', c):
                form = 'single variable or command'
            elif re.fullmatch(r'[-+0-9.,*]+|\\ast|\*|\\top|\\prime|T|S', c):
                form = 'number or symbol'
            else:
                form = 'compound expression'
            subs[form] += 1
            if len(sub_examples[form]) < 400:
                sub_examples[form].append('%s:%d  %s%s' % (f, i, body[max(0, m.start() - 14):m.start()], m.group(0)))
        for m in re.finditer(r'[_^]\s*([A-Za-z0-9])', body):
            subs['unbraced single character'] += 1

json.dump(dict(files=files, fig_files=fig_files, figures_without_tex_source=no_src, nonascii_bytes=nonascii,
               text_mode_greek=textgreek, greek_occurrences=occ, sub_forms=dict(subs),
               sub_examples={k: v for k, v in sub_examples.items()}),
          open(os.path.join(OUT, 'source_scan.json'), 'w', encoding='utf-8'), indent=1)
print('files', len(files), 'figure sources', len(fig_files), 'figures without .tex source:', no_src)
print('non-ASCII bytes total:', sum(nonascii.values()))
print('text-mode Greek commands:', len(textgreek))
c = collections.Counter((o['greek'], o['construct']) for o in occ)
for (g, k), n in sorted(c.items()):
    fl = sorted(set('%s:%d' % (os.path.basename(o['file'])[:22], o['line']) for o in occ if (o['greek'], o['construct']) == (g, k)))
    print('%-8s %-40s %3d  %s' % (g, k, n, ' '.join(fl)[:230]))
print(dict(subs))
for k in ('bare multi-letter (italic, set as a product of variables)', r'\text{word}', r'\textrm{word}', r'\mathit{word}', 'sans word'):
    print('--', k)
    for e in sub_examples.get(k, [])[:40]:
        print('   ', e)
