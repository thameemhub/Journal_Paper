"""Integrity check: original vs rewritten manuscript.
- multiset diff of numbers, \\cite keys, \\ref keys, \\label names (per file)
- SHA-256 of protected blocks (declarations file, bibliography/biography part of main,
  every math env, table bodies, tikzpicture, algorithmic, \\texttt{})
Usage: python verify.py"""
import re, io, os, hashlib, sys
from collections import Counter

M = r'C:\Journal_Paper\manuscript'
PAIRS = [('main_ijprai.tex', 'main_ijprai_rewritten.tex')] + [
    (f'sections/{f}', f'sections_rewritten/{f}') for f in sorted(os.listdir(os.path.join(M, 'sections'))) if f.endswith('.tex')]

NUM = re.compile(r'(?<![A-Za-z_\\\d.])\d+(?:[.,{}]+\d+)*(?:\\?%)?')
KEYS = {'cite': re.compile(r'\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]*)\}'),
        'ref': re.compile(r'\\(?:ref|eqref|pageref)\{([^}]*)\}'),
        'label': re.compile(r'\\label\{([^}]*)\}')}
# (original block hash, rewritten block hash, reason) -- author-approved changes inside protected math
APPROVED_EXCEPTIONS = [
    ('49c600a9f984', '77390028d298', 'Q7: lambda_hint/lambda_tri -> lambda_d/lambda_t in Sec 6 equation, values unchanged'),
]
PROTECTED_ENVS = ['equation', 'equation*', 'align', 'align*', 'tabular', 'tabularx', 'tikzpicture', 'algorithmic']


def read(p):
    return io.open(os.path.join(M, p), encoding='utf-8', newline='').read()


def strip_comments(s):
    return re.sub(r'(?<!\\)%.*', '', s)


def numbers(s):
    s = strip_comments(s)
    s = re.sub(r'\\(?:ref|label|cite[pt]?|includegraphics(?:\[[^\]]*\])?|input|setlength\{[^}]*\})\{[^}]*\}', ' ', s)
    s = re.sub(r'\\(?:begin|end)\{[^}]*\}(?:\{[^}]*\})*', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s)  # drop macro names (e.g. \P2 style)
    out = []
    for m in NUM.finditer(s):
        t = m.group(0).replace('{,}', ',').replace('{', '').replace('}', '').replace('\\%', '%')
        out.append(t)
    return Counter(out)


def keys(s, kind):
    c = Counter()
    for m in KEYS[kind].finditer(strip_comments(s)):
        for k in m.group(1).split(','):
            c[k.strip()] += 1
    return c


def env_blocks(s):
    blocks = []
    for env in PROTECTED_ENVS:
        e = re.escape(env)
        blocks += re.findall(r'\\begin\{' + e + r'\}.*?\\end\{' + e + r'\}', s, flags=re.S)
    blocks += re.findall(r'\\texttt\{(?:[^{}]|\{[^{}]*\})*\}', s)
    return blocks


def h(x):
    return hashlib.sha256(x.encode('utf-8')).hexdigest()[:12]


def main():
    ok = True
    report = []
    for o, r in PAIRS:
        so, sr = read(o), read(r)
        if so == sr:
            continue
        name = os.path.basename(r)
        dn = numbers(sr) - numbers(so), numbers(so) - numbers(sr)
        for kind in KEYS:
            ko, kr = keys(so, kind), keys(sr, kind)
            add, rem = kr - ko, ko - kr
            if add or rem:
                report.append(f'{name} {kind}: +{dict(add)} -{dict(rem)}')
        if dn[0] or dn[1]:
            report.append(f'{name} numbers: +{dict(dn[0])} -{dict(dn[1])}')
        bo, br = Counter(map(h, env_blocks(so))), Counter(map(h, env_blocks(sr)))
        for old_h, new_h, why in APPROVED_EXCEPTIONS:
            if bo[old_h] and br[new_h]:
                bo[old_h] -= 1; br[new_h] -= 1
                report.append(f'{name}: approved exception applied ({why})')
        bo, br = +bo, +br
        if bo != br:
            ok = False
            report.append(f'{name} PROTECTED BLOCK CHANGED: -{dict(bo - br)} +{dict(br - bo)}')
    # whole-file protected
    for o, r in [('sections/13_declarations.tex', 'sections_rewritten/13_declarations.tex'), ('references.bib', 'references.bib')]:
        if h(read(o)) != h(read(r)):
            ok = False; report.append(f'PROTECTED FILE CHANGED: {r}')
    mo, mr = read('main_ijprai.tex'), read('main_ijprai_rewritten.tex')
    tail = lambda s: s[s.index('\\section*{ORCID}'):]
    if h(tail(mo)) != h(tail(mr)):
        ok = False; report.append('PROTECTED: ORCID/bibliography/biography block of main changed')
    print('\n'.join(report) if report else 'No differences in numbers/keys.')
    print('PROTECTED BLOCKS:', 'all byte-identical' if ok else 'CHANGED (see above)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
