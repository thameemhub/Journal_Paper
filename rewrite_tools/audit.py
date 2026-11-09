"""Step 0 writing audit: pattern counts, sentence lengths, repetition, terminology.
Reads the ORIGINAL manuscript only. Prints markdown fragments to stdout."""
import re, os, sys, statistics
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(__file__))
from prose import prose_lines

ROOT = r'C:\Journal_Paper\manuscript'
FILES = ['main_ijprai.tex'] + ['sections/' + f for f in [
    '01_introduction.tex', '02_related_work.tex', '03_problem_formulation.tex',
    '04_proposed_methodology.tex', '05_dataset_experimental_design.tex',
    '06_implementation_details.tex', '07_results_comparative_analysis.tex',
    '08_ablation_study.tex', '09_error_analysis_discussion.tex',
    '10_deployment_considerations.tex', '11_limitations_future_work.tex',
    '12_conclusion.tex']]
SHORT = {f: (f.split('/')[-1][:2] if '/' in f else 'abs') for f in FILES}


def get_lines():
    rows = []
    for f in FILES:
        p = os.path.join(ROOT, f)
        for i, s in prose_lines(p, min_words=1):
            if f == 'main_ijprai.tex' and not (111 <= i <= 113):
                continue  # only abstract from main file
            if s.strip().startswith('\\label') or s.strip().startswith('\\section') or s.strip().startswith('\\subsection'):
                continue
            rows.append((SHORT[f], f, i, s))
    return rows


def plain(s):
    s = re.sub(r'\$[^$]*\$', ' X ', s)
    s = re.sub(r'\\(cite[pt]?|ref|label|texttt)\{[^}]*\}', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', ' ', s)
    s = s.replace('{', ' ').replace('}', ' ').replace('~', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def sentences(text):
    t = plain(text)
    t = re.sub(r'\b(e\.g|i\.e|et al|vs|Fig|Eq|cf)\.', lambda m: m.group(0).replace('.', '<D>'), t)
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z(])', t)
    return [p.replace('<D>', '.') for p in parts if len(p.split()) > 2]


PATTERNS = {
    'G1 inflated wording': r'\b(delineat\w*|orchestrat\w*|encapsulat\w*|elucidat\w*|showcas\w*|leverag\w*|harness\w*|concerted|synerg\w*|holistic|pristine|transformative|outstanding|unforgiving|aggressive|honest|remarkabl\w*|paramount|notorious|catalyz\w*|pioneer\w*|foundational|requisite|comprehensive\w*|granular|profound\w*|blueprint|actionable|industrial-grade|immutable|harmoniz\w*|uninhibited|vanishingly|massive|surgical|fundamental\w*|elegance|pillar|landscape|systematic\w*)\b',
    'G2 reflexive openers': r'(?:^|[.:]\s+|\\item\s+(?:\\textbf\{[^}]*\}\s*)?)(Crucially|Critically|Notably|Importantly|Furthermore|Moreover|Consequently|Specifically|Concurrently|Conversely|Additionally|In addition|Simultaneously|Conceptually|Mathematically|Formally|In tandem|In parallel|Finally|However|In contrast)\b',
    'G3 figure/table narration': r'(Figure|Table|Algorithm)~\\ref\{[^}]*\}\s+(delineates|depicts|illustrates|visualizes|presents|plots|compares|systematically|catalogs|demonstrates|provides|details)|(is|are)\s+(visually\s+)?(illustrated|depicted|presented|compiled|summarized|documented|detailed|delineated|catalogued|formally detailed|comprehensively detailed)\s+in\s+(Figure|Table|Algorithm)|(As|as)\s+(detailed|documented|summarized|reported|formalized|illustrated)\s+in\s+(Figure|Table|Algorithm)',
    'G5 em dashes (---)': r'---',
    'G5 announce/recap padding': r'\b(As established|As demonstrated|As detailed in Section|As documented|As summarized|As reported|As formalized|In summary|The remainder of this manuscript|To provide transparent|To establish complete transparency|To place our|To investigate how|To examine|To evaluate)\b',
    'G5 not-X-but-Y / rather than': r'\b(not just|not only|not merely|rather than|instead of)\b',
    'G6 certainty verbs (unhedged causal/generalization)': r'\b(guarantee\w*|ensur\w*|confirm\w*|demonstrat\w*|validat\w*|prov(e|es|en)|establish\w*|eliminat\w*|prevent\w*|resolv\w*)\b',
    'G8 vague intensifiers': r'\b(significant\w*|sever\w*|dramatic\w*|substantial\w*|sharp\w*|pronounced|stark|plummet\w*|collaps\w*|acute|strongly|highly|heavily|drastic\w*|firmly|thoroughly|deeply|rapidly|leading|robust\w*|strict\w*|exclusively|completely|entirely|merely|barely|inevitabl\w*|truly|effectively)\b',
}
OVERCLAIM = r'\b(state-of-the-art|first|rigorous\w*|pristine|guarantee\w*|eliminat\w*|markedly|transformative|outstanding|strict\w*|perfect\w*|never|near-zero|consistently|optimal\w*|genuine)\b'
TERMS = {
    'few-shot / few shot': r'\bfew[- ]shot\b',
    'no-cap / no cap / missing cap': r'\bno[- ]cap\b',
    'not-crumbled / not crumbled': r'\bnot[- ]crumbled\b',
    'Extreme R-CNN vs our adaptation / proposed framework': r'\b(Extreme R-CNN|our adaptation|our industrial Extreme R-CNN adaptation|the proposed framework|the proposed approach|the architecture|the framework|proposed Extreme R-CNN)\b',
    'Teacher/teacher, Student/student': r'\b(Teacher|teacher|Student|student)\b',
    'FNR forms': r'FNR\}?_\{?\\mathrm\{(def|defects)\}|\bFNR\b',
    'novel AP forms': r'(n\\mathrm\{AP\}_\{50\}|[Nn]ovel \$?\\?m?(athrm\{)?mAP|novel category mean Average Precision|novel mean Average Precision|novel accuracy|novel AP)',
    'hint distillation forms': r'\b(masked (feature )?hint distillation|base-gated (feature )?hint distillation|feature-level hint distillation|feature hint distillation|hint distillation|hint KD|intermediate feature distillation|multi-scale hint distillation)\b',
    'triplet forms': r'\b(Siamese cosine triplet( metric)?( learning| loss)?|cosine triplet( metric)?( learning| loss)?|semi-hard (cosine )?triplet( metric)?( loss)?|metric triplet( loss| learning)?|Siamese metric( triplet)?( learning| loss| objective| regularization)?|Siamese triplet( loss)?|triplet metric( loss| learning)?|triplet loss)\b',
    'canvas forms': r'\b(zero-padded( neutral)? canvas\w*|neutral canvas\w*|black canvas\w*|pure black)\b',
    'non-defective adjective': r'\b(pristine|compliant|intact|defect-free|undamaged|nominal|structurally sound)\b',
    'dataset naming': r'\b(Primary Dataset|primary dataset|primary industrial|primary bottling|benchmark corpus|industrial bottling corpus|Universal Bottling Corpus|primary container)\b',
    'head names': r'\b(TwoMLP|two-layer MLP|two-layer multi-layer perceptron|Conv-4( BN)?|four-layer convolutional)\b',
    'Seed spacing': r'Seed(~| )\d',
    'British spelling': r'\b(licence|formalis\w*|optimis\w*|normalis\w*|catalogu\w*|behaviour|colour|modell\w*|labell\w*)\b',
    'Figure vs Fig.': r'\b(Figure|Fig\.)~\\ref',
    'small integers as digits (<=10, outside math)': None,
}


def main():
    rows = get_lines()
    out = []
    # ---- pattern counts
    out.append('## PATTERN COUNTS')
    for name, pat in PATTERNS.items():
        hits = []
        for sec, f, i, s in rows:
            src = s if 'dash' in name or 'narration' in name or 'openers' in name else plain(s) if 'openers' not in name else s
            for m in re.finditer(pat, src if 'narration' in name or 'dash' in name or 'openers' in name else plain(s), flags=0 if 'openers' in name else re.I):
                hits.append((sec, i, m.group(0)))
        out.append(f'### {name}: {len(hits)}')
        bysec = defaultdict(list)
        for sec, i, w in hits:
            bysec[sec].append(f'L{i} "{w.strip()}"')
        for sec in bysec:
            out.append(f'- {sec}: ' + '; '.join(bysec[sec]))
    # ---- overclaims
    out.append('## OVERCLAIM WORDS')
    for sec, f, i, s in rows:
        for m in re.finditer(OVERCLAIM, plain(s), flags=re.I):
            p = plain(s); a = max(0, m.start() - 60); b = min(len(p), m.end() + 60)
            out.append(f'- {sec} L{i} **{m.group(0)}**: ...{p[a:b]}...')
    # ---- terminology
    out.append('## TERMINOLOGY')
    for name, pat in TERMS.items():
        if pat is None:
            continue
        c = Counter(); locs = defaultdict(list)
        for sec, f, i, s in rows:
            for m in re.finditer(pat, s):
                c[m.group(0)] += 1; locs[m.group(0)].append(f'{sec}:L{i}')
        out.append(f'### {name}')
        for k, v in c.most_common():
            out.append(f'- `{k}` x{v}: ' + ', '.join(sorted(set(locs[k]))[:25]))
    # small integers
    out.append('### small integers as digits (outside math, prose only)')
    hits = []
    for sec, f, i, s in rows:
        t = re.sub(r'\$[^$]*\$', ' ', s)
        t = re.sub(r'\\(cite[pt]?|ref|label|texttt|caption)\{[^}]*\}', ' ', t)
        t = re.sub(r'\\textsf\{[^}]*\}', ' ', t)
        for m in re.finditer(r'(?<![\w.\-/{$])([1-9]|10)(?![\w.%\-/}]|~?(BPM|ms|FPS|GB|px|pixels))\s+([a-z]+)', t):
            hits.append(f'{sec}:L{i} "{m.group(0)}"')
    out.append(f'{len(hits)} hits: ' + '; '.join(hits))
    # ---- sentence lengths
    out.append('## SENTENCE LENGTHS')
    allsent = []
    bysec = defaultdict(list)
    for sec, f, i, s in rows:
        if '\\caption' in s:
            continue
        for snt in sentences(s):
            n = len(snt.split()); bysec[sec].append(n); allsent.append((n, sec, i, snt))
    out.append('| Section | Sentences | Words | Mean | Median | Max | >35 words |')
    out.append('|---|---|---|---|---|---|---|')
    for sec in bysec:
        v = bysec[sec]
        out.append(f'| {sec} | {len(v)} | {sum(v)} | {statistics.mean(v):.1f} | {statistics.median(v):.0f} | {max(v)} | {sum(1 for x in v if x > 35)} |')
    v = [a[0] for a in allsent]
    out.append(f'| ALL | {len(v)} | {sum(v)} | {statistics.mean(v):.1f} | {statistics.median(v):.0f} | {max(v)} | {sum(1 for x in v if x > 35)} |')
    out.append('### 15 longest')
    for n, sec, i, snt in sorted(allsent, reverse=True)[:15]:
        out.append(f'- {n} words, {sec} L{i}: "{snt[:160]}..."')
    # ---- caption words
    out.append('## CAPTIONS')
    for sec, f, i, s in rows:
        if '\\caption' in s:
            out.append(f'- {sec} L{i}: {len(plain(s).split())} words')
    # ---- word counts per section (running prose, excl captions)
    out.append('## RUNNING-TEXT WORDS')
    for sec in bysec:
        out.append(f'- {sec}: {sum(bysec[sec])}')
    # ---- repetition of key numbers
    out.append('## KEY NUMBER RECURRENCE')
    keys = ['92.4', '7.1', '3.6', '17.9', '97.1', '93.4', '91.4', '46.8', '140.4', '44.4', '22.8', '117', '0.842', '84.2', '82.6', '21.4', '74.8', '79.4', '67.2', '100\\,ms', '600~BPM', '48.63', '30,744', '3.57', '17.86', '0.870']
    for k in keys:
        locs = [f'{sec}:L{i}' for sec, f, i, s in rows if k in s]
        out.append(f'- `{k}` x{len(locs)}: ' + ', '.join(locs))
    print('\n'.join(out))


main()
