"""Round 33 (2026-11-29): template fixes on r32, wording/format only, no numbers.
1. sub- and sub-sub-headings to sentence case (IJPRAI template rule)
2. \\citet{key} -> 'Surname et al.\\cite{key}' (superscript citations cannot be a sentence subject)
3. abstract trimmed below 200 words (wording only)
4. ORCID separator '--' -> '-' as in the template sample"""
import os, re, sys, glob

B = sys.argv[1]
KEEP = {'Extreme', 'Faster', 'Siamese'}
NAMES = {'fan2020few': 'Fan', 'hinton2015distilling': 'Hinton', 'jain2022synthetic': 'Jain', 'park2020surface': 'Park',
         'qiao2021defrcn': 'Qiao', 'romero2015fitnets': 'Romero', 'tabernik2020segmentation': 'Tabernik',
         'wang2020frustratingly': 'Wang', 'zhang2024extreme': 'Zhang', 'zhou2019bottle': 'Zhou'}


def part(p, first):
    if first or not p or p in KEEP or len(p) == 1 or any(c.isupper() for c in p[1:]) or not p[0].isupper():
        return p
    return p[0].lower() + p[1:]


def sentence_case(t):
    out = []
    for i, w in enumerate(t.split(' ')):
        pre = '(' if w.startswith('(') else ''
        core = w[len(pre):]
        bits = core.split('-')
        bits = [part(b, i == 0 and j == 0) for j, b in enumerate(bits)]
        out.append(pre + '-'.join(bits))
    return ' '.join(out)


def read(p):
    return open(p, 'rb').read().decode('utf-8')


def write(p, s):
    open(p, 'wb').write(s.encode('utf-8'))


log = []
for f in sorted(glob.glob(os.path.join(B, 'sections_rewritten', '*.tex'))):
    s = read(f)

    def h(m):
        new = sentence_case(m.group(2))
        if new != m.group(2):
            log.append('heading: %s -> %s' % (m.group(2), new))
        return m.group(1) + new + '}'
    s = re.sub(r'(\\sub(?:sub)?section\{)([^}$\\]*)\}', h, s)

    def c(m):
        keys = m.group(1)
        k0 = keys.split(',')[0].strip()
        log.append('cite: %s' % keys)
        return NAMES[k0] + ' et al.\\cite{' + keys + '}'
    s = re.sub(r'\\citet\{([^}]*)\}', c, s)
    write(f, s)

M = os.path.join(B, 'main_ijprai_rewritten.tex')
s = read(M)
AB = [
    ('Automated high-speed container packaging lines need continuous visual inspection to catch structural deformation and closure defects,',
     'High-speed container packaging lines need continuous visual inspection for structural deformation and closure defects,'),
    ('with a test set of 25 images and 28 defect instances these data do not allow a firm conclusion.',
     'with a test set of 25 images and 28 defect instances no firm conclusion is possible.'),
]
for old, new in AB:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
    log.append('abstract: ' + new[:60])
o = s[s.find('\\section*{ORCID}'):s.find('\\bibliographystyle')]
s = s.replace(o, o.replace(' -- \\url', ' - \\url'))
write(M, s)
log.append('ORCID separators: %d' % o.count(' -- \\url'))
print('\n'.join(log))
print('%d changes' % len(log))
