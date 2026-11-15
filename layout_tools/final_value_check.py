"""Cross-check every number/parameter drawn in the diagram figures against the paper text and equations. Read-only.
Usage: python final_value_check.py <manuscript_dir>"""
import glob, os, re, sys

M = sys.argv[1]
text = ''
for f in sorted(glob.glob(os.path.join(M, 'sections_rewritten', '*.tex'))):
    text += open(f, encoding='utf-8').read() + '\n'
flat = re.sub(r'\s+', ' ', text)
# (figure, what is drawn, regexes that must occur in the paper text)
CHECKS = [
    ('Fig. 5a', 'triplet margin m = 0.3', [r'm\s*=\s*0\.3', r'0\.3']),
    ('Fig. 5a', 'cosine scale s = 20', [r's\s*=\s*20']),
    ('Fig. 6b / 8', 'lambda_d = 10.0', [r'\\lambda_d\s*=\s*10(\.0)?']),
    ('Fig. 8', 'lambda_t = 0.5', [r'\\lambda_t\s*=\s*0\.5']),
    ('Fig. 8', 'detection loss weight 1.0', [r'1\.0']),
    ('Fig. 8', 'backbone LR 0.1x, heads 1.0x', [r'0\.1\s*\\times', r'1\.0\s*\\times']),
    ('Fig. 7b', 'unit hypersphere, norm = 1', [r'\\\|\s*\\hat\{\\mathbf\{v\}\}\s*\\\|_2\s*=\s*1|unit hypersphere|L2-normali|\\ell_2']),
    ('Fig. 7a/b', 'D_an <= / > D_ap + m', [r'D_\{an\}', r'D_\{ap\}']),
    ('Fig. 10', 'FNR <= 10% gate', [r'10\s*\\%']),
    ('Fig. 11', '716 frames', [r'716']),
    ('Fig. 11', '681 base images', [r'681']),
    ('Fig. 11', '10 validation images', [r'10 (validation|images)|validation[^.]{0,40}10']),
    ('Fig. 11', '25 test images', [r'25']),
    ('Fig. 11', 'K = 10 exemplars', [r'K\s*=\s*10']),
    ('Fig. 11', '3 base classes, 2 novel classes', [r'three|3 classes|\|\\mathcal\{C\}_\{\\mathrm\{base\}\}\|\s*=\s*3', r'two|2 classes']),
    ('Fig. 17', '46.8 ms latency', [r'46\.8']),
    ('Fig. 17', 'gamma*_conf = 0.60', [r'0\.60']),
    ('Fig. 17', '2-of-3 voting', [r'2-of-3|two-of-three|two of three']),
    ('Fig. 17', '600 BPM', [r'600']),
    ('Fig. 17', 'belt speed 1.2 m/s (F1)', [r'1\.2\s*\\?,?\s*\\mathrm\{m/s\}|1\.2 m/s']),
    ('Fig. 17', 't_delay = d / v', [r't_\{\\mathrm\{delay\}\}|t_\{delay\}']),
    ('Fig. 4b', 'p_syn = 0.5', [r'p_\{\\mathrm\{syn\}\}\s*=\s*0\.5|p_\{syn\}\s*=\s*0\.5']),
    ('Fig. 4b', 'IoU = 0 rejection sampling', [r'IoU[^.]{0,30}0|rejection sampling']),
    ('Fig. 6b', 'hint loss ||F^S - F^T||_F^2 gated by 1_base(X)', [r'\\mathbf\{1\}_\{\\mathrm\{base\}\}', r'\\mathbf\{F\}\^S|\\mathbf\{F\}\^\{S\}']),
]
bad = 0
for fig, what, pats in CHECKS:
    hits = [bool(re.search(p, flat)) for p in pats]
    ok = all(hits)
    bad += not ok
    print('%-4s %-11s %-45s %s' % ('OK' if ok else 'MISS', fig, what, '' if ok else 'not found: %s' % [p for p, h in zip(pats, hits) if not h]))
# F1 detail: speeds in text
print('belt speeds in text:', sorted(set(re.findall(r'(\d\.\d)\s*\\?,?\s*\\mathrm\{m/s\}|(\d\.\d)\s*m/s', flat))))
print('MISSING', bad)
