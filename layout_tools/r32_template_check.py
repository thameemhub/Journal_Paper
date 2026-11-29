"""Round 32: format-only check of Journal_Final_Version_paper_r32 against the IJPRAI template (no numbers)."""
import re, glob, os, sys
import fitz

O = r'C:\Journal_Paper\Journal_Final_Version_paper_r32\overleaf_source'
PDF = r'C:\Journal_Paper\Journal_Final_Version_paper_r32\Journal_Final_Version_paper_r32.pdf'
TPL = sys.argv[1]
if len(sys.argv) > 3:
    O, PDF = sys.argv[2], sys.argv[3]
m = open(os.path.join(O, 'main_ijprai_rewritten.tex'), encoding='utf-8').read()

ab = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', m, re.S).group(1)
print('abstract words (limit 200):', len(re.sub(r'\$[^$]*\$', 'X', ab).split()),
      '| citations in abstract:', '\\cite' in ab, '| displayed equations:', '\\[' in ab or '\\begin{equation' in ab)
kw = re.search(r'\\keywords\{(.*?)\}\n', m).group(1)
print('keywords:', len([k for k in kw.split(';') if k.strip()]))
rh = re.search(r'\\markboth\{.*?\}\{(.*?)\}', m).group(1)
print('running head words (limit 8):', len(rh.split()), '->', rh)

bad = []
heads = []
for f in sorted(glob.glob(os.path.join(O, 'sections_rewritten', '*.tex'))):
    s = open(f, encoding='utf-8').read()
    for h in re.finditer(r'\\(sub)?(sub)?section\*?\{(.*?)\}\s*(?:\\label|\r?\n)', s):
        lvl = 'sub-sub' if h.group(2) else ('sub' if h.group(1) else 'major')
        heads.append((lvl, h.group(3)))
    for env in re.finditer(r'\\begin\{(figure|table)\*?\}(.*?)\\end\{\1\*?\}', s, re.S):
        body = env.group(2)
        c = body.rfind('\\caption{')
        g = max(body.rfind('\\includegraphics'), body.rfind('\\begin{tikzpicture'), body.rfind('\\input'), body.rfind('\\end{subfigure'))
        t = max(body.find('\\begin{tlaybody'), body.find('\\begin{tabular'))
        if env.group(1) == 'figure' and c != -1 and g > c:
            bad.append((os.path.basename(f), 'figure caption above figure'))
        if env.group(1) == 'table' and t != -1 and c > t:
            bad.append((os.path.basename(f), 'table caption below table'))
print('caption placement problems:', bad or 'none')

SMALL = {'a', 'an', 'the', 'and', 'or', 'of', 'for', 'to', 'in', 'on', 'at', 'by', 'with', 'via', 'versus', 'from', 'across', 'as'}
def words(t):
    return [w for w in re.sub(r'\$[^$]*\$|\\[a-zA-Z]+', ' ', t).replace('{', ' ').replace('}', ' ').split() if w[0].isalpha()]
print('\nheadings not matching the template rule (major: Title Case; sub/sub-sub: sentence case):')
n = 0
for lvl, t in heads:
    ws = words(t)
    if lvl == 'major':
        wrong = [w for w in ws[1:] if w.lower() not in SMALL and w[0].islower()]
    else:
        wrong = [w for w in ws[1:] if w[0].isupper() and not (w.isupper() or any(ch.isupper() for ch in w[1:]) or '-' in w and w.split('-')[0][1:].isupper() or w in ('Siamese', 'Faster', 'Extreme', 'Meta', 'TFA', 'YOLO', 'Stage', 'K'))]
    if wrong:
        n += 1
        print('  [%s] %s' % (lvl, t))
print('  total: %d of %d headings' % (n, len(heads)))

a = fitz.open(TPL)[0].rect
d = fitz.open(PDF)
print('\npage size template %.0fx%.0f pt, paper %.0fx%.0f pt' % (a.width, a.height, d[0].rect.width, d[0].rect.height))
t1 = d[0].get_text('dict')
print('pages:', len(d))
orcid = re.search(r'\\section\*\{ORCID\}(.*?)\\bibliographystyle', m, re.S).group(1)
print('ORCID entries:', orcid.count('orcid.org'), '| authors:', m.count('\\author{'))
order = [k for k in ('Declarations', 'ORCID', 'bibliographystyle', 'Biographical Sketch') if k in m or k == 'Declarations']
print('back-matter order: Declarations(Acknowledgment) -> ORCID -> References -> Biographies:',
      m.find('13_declarations') < m.find('section*{ORCID}') < m.find('bibliographystyle') < m.find('Biographical Sketch'))
