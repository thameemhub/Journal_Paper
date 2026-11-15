"""Round 12, Step 2: compare an old and a new LaTeX passage. Read-only.
Usage: python rewrite_check.py <old.tex> <new.tex> [--json out.json]
Reports: math expressions, numbers, \\ref/\\cite keys, word counts, sentence lengths, and style checks
(em dashes, banned words, run-in bold labels, list environments, C-labels, unspelled integers <= 10 in prose)."""
import collections, io, json, re, sys

old, new = (io.open(p, encoding='utf-8').read().replace('\r\n', '\n') for p in sys.argv[1:3])

MATH = re.compile(r'\$[^$]+\$')
norm = lambda m: re.sub(r'\s+', '', m)


def numbers(s):
    """every number with its context: in math, in prose, or inside a component name"""
    out = []
    for m in MATH.finditer(s):
        for n in re.findall(r'\d+(?:\.\d+)?', m.group(0)):
            out.append(('math', n))
    t = MATH.sub(' ', s)
    t = re.sub(r'\\(label|ref|cite|citep|citet)\{[^}]*\}', ' ', t)
    for m in re.finditer(r'(?<![\w.])\d+(?:\.\d+)?(?![\w.])', t):
        out.append(('prose', m.group(0)))
    for m in re.finditer(r'\b[A-Za-z]+[\w]*-\d+(?:-[A-Za-z]+)*|\b\d+-[A-Z][A-Za-z]*', t):
        out.append(('name', m.group(0)))
    return out


def plain(s):
    s = MATH.sub(' X ', s)
    s = re.sub(r'\\(sub)*section\{([^}]*)\}', r'\2.', s)
    s = re.sub(r'\\(label|ref|cite|citep|citet)\{[^}]*\}', ' REF ', s)
    s = re.sub(r'\\item\[[^\]]*\]', ' ', s)
    s = re.sub(r'\\(textbf|textit|textsf|emph)\{([^}]*)\}', r'\2', s)
    s = re.sub(r'\\(begin|end)\{[^}]*\}', ' ', s)
    s = s.replace('~', ' ')
    s = re.sub(r'\\[A-Za-z]+', ' ', s)
    return s


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-./%]*", plain(s))


def sentences(s):
    body = '\n'.join(l for l in s.split('\n') if not l.startswith('\\subsection') and not l.startswith('\\label'))
    t = plain(body)
    t = re.sub(r'\b(Fig|Sec|e\.g|i\.e|cf|vs)\.', r'\1', t)
    parts = re.split(r'(?<=[.:])\s+(?=[A-Z])', ' '.join(t.split()))
    return [p for p in parts if p.strip()]


res = {}
for tag, s in (('old', old), ('new', new)):
    res[tag] = dict(math=[norm(m) for m in MATH.findall(s)], numbers=numbers(s),
                    refs=re.findall(r'\\(?:ref|label|cite|citep|citet)\{([^}]*)\}', s),
                    words=len(words(s)), sentences=[(len(re.findall(r"[A-Za-z0-9][\w'\-./%]*", x)), x) for x in sentences(s)])

print('=== math expressions')
co, cn = collections.Counter(res['old']['math']), collections.Counter(res['new']['math'])
for k in sorted(set(co) | set(cn)):
    print('  %-48s old %d  new %d  %s' % (k, co[k], cn[k], '' if co[k] == cn[k] else '<-- DIFFERENT'))
print('=== numbers')
no = collections.Counter(n for c, n in res['old']['numbers'])
nn = collections.Counter(n for c, n in res['new']['numbers'])
for k in sorted(set(no) | set(nn), key=lambda x: (len(x), x)):
    print('  %-24s old %d  new %d  %s' % (k, no[k], nn[k], '' if no[k] == nn[k] else '<-- DIFFERENT'))
print('  number tokens: old %d, new %d' % (sum(no.values()), sum(nn.values())))
print('=== refs/labels: old %s | new %s' % (res['old']['refs'], res['new']['refs']))
print('=== words: old %d, new %d' % (res['old']['words'], res['new']['words']))
for tag in ('old', 'new'):
    L = [n for n, _ in res[tag]['sentences']]
    print('=== %s sentences: %d | mean %.1f | max %d | over 35: %d' % (tag, len(L), sum(L) / len(L), max(L), sum(1 for x in L if x > 35)))
    for n, x in res[tag]['sentences']:
        print('   %3d %s %s' % (n, '*' if n > 35 else ' ', x[:150]))
print('=== style checks on new text')
BANNED = ['requisite', 'acquire', 'strictly', 'ensur', 'prevent', 'catastrophic', 'Furthermore', 'Moreover', 'Crucially', 'Additionally',
          'Notably', 'Importantly', 'Concurrently', 'leverag', 'robust', 'seamless', 'novel approach', 'delve', 'pivotal', 'utiliz']
for b in BANNED:
    for tag, s in (('old', old), ('new', new)):
        c = len(re.findall(b, s, re.I))
        if c:
            print('  %-14s %s: %d' % (b, tag, c))
print('  em dashes (--- or U+2014) in new:', new.count('---') + new.count('\u2014'))
print('  en dashes (--) in new prose:', len(re.findall(r'(?<!-)--(?!-)', MATH.sub('', new))))
print('  run-in bold labels in new:', len(re.findall(r'\\textbf\{', new)))
print('  list environments in new:', len(re.findall(r'\\begin\{(enumerate|itemize|description)\}', new)))
print('  C-labels in new:', len(re.findall(r'\\textsf\{C[1-7n]\}|\bC[1-7]\b', MATH.sub('', new))))
print('  integers 1-10 written as digits in new prose:', [m for c, m in numbers(new) if c == 'prose' and m.isdigit() and int(m) <= 10])
print('  \\ref or \\cite without a non-breaking space before it:', re.findall(r'\S\s\\(?:ref|cite)\{[^}]*\}', new))
print('  British spellings in new:', re.findall(r'\b\w+(?:isation|ise[ds]?|our)\b', new))
if '--json' in sys.argv:
    json.dump(res, io.open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
