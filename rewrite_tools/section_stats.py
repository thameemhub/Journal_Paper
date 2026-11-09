"""Before/after running-text stats for given section files (same tokenization as Step 0 audit).
Usage: python section_stats.py 01_introduction.tex [...]"""
import re, sys, os, statistics
sys.path.insert(0, os.path.dirname(__file__))
from prose import prose_lines

M = r'C:\Journal_Paper\manuscript'
BANNED = r'\b(delineat\w*|orchestrat\w*|leverag\w*|harness\w*|pristine|unforgiving|aggressive|paramount|remarkabl\w*|rigorous\w*|guarantee\w*|eliminat\w*|strict\w*|near-zero|never|first|Crucially|Critically|Notably|Furthermore|Moreover|Consequently|Specifically|Importantly|severe\w*|substantial\w*|collaps\w*|significant\w*|robust\w*|systematic\w*|foundational|fundamental\w*|comprehensive\w*|granular)\b'


def plain(s):
    s = re.sub(r'\$[^$]*\$', ' X ', s)
    s = re.sub(r'\\(cite[pt]?|ref|label|texttt)\{[^}]*\}', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', ' ', s)
    s = s.replace('{', ' ').replace('}', ' ').replace('~', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def sentences(t):
    t = re.sub(r'\b(e\.g|i\.e|et al|vs|Fig|Eq|cf)\.', lambda m: m.group(0).replace('.', '<D>'), t)
    return [p for p in re.split(r'(?<=[.!?])\s+(?=[A-Z(])', t) if len(p.split()) > 2]


def stats(path, captions=False):
    rows = [s for i, s in prose_lines(path, 1)
            if not s.strip().startswith(('\\section', '\\subsection', '\\label'))]
    body = [r for r in rows if '\\caption' not in r]
    caps = [r for r in rows if '\\caption' in r]
    sl = [len(x.split()) for r in body for x in sentences(plain(r))]
    words = sum(len(plain(r).split()) for r in body)
    cwords = sum(len(plain(r).split()) for r in caps)
    banned = sum(len(re.findall(BANNED, plain(r))) for r in rows)
    dashes = sum(r.count('---') for r in rows)
    return dict(words=words, caption_words=cwords, sentences=len(sl),
                mean=round(statistics.mean(sl), 1) if sl else 0, max=max(sl) if sl else 0,
                over35=sum(1 for x in sl if x > 35), banned=banned, emdash=dashes)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        a = stats(os.path.join(M, 'sections', f)) if not f.startswith('main') else None
        b = stats(os.path.join(M, 'sections_rewritten', f)) if not f.startswith('main') else None
        print(f)
        for k in a:
            print(f'  {k:14s} {a[k]:>6} -> {b[k]:>6}')
        print(f'  change: {100 * (b["words"] - a["words"]) / a["words"]:+.1f}% running words')
