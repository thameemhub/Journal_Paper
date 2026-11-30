"""Round 37 (2026-11-30): reference check. All 38 cited references exist and are on topic; none removed.
Two metadata fixes in references.bib, checked against the publisher/CVF/ECVA records:
 - wang2024realiad: author list was wrong; real authors from the CVPR 2024 open-access paper.
 - zou2022spot: LNCS volume 13681 -> 13690 and DOI -> 10.1007/978-3-031-20056-4_23.
Usage: python r37_refs.py <overleaf_source_dir>"""
import os, sys

E = [
 ('{Wang, Chengjie and Guan, Wenbing and Zhu, Hongxu and Wang, Bo and Lv, Zhihao and Shen, Wei}',
  '{Wang, Chengjie and Zhu, Wenbing and Gao, Bin-Bin and Gan, Zhenye and Zhang, Jiangning and Gu, Zhihao '
  'and Qian, Shuguang and Chen, Mingang and Ma, Lizhuang}'),
 ('volume    = {13681},', 'volume    = {13690},'),
 ('10.1007/978-3-031-19821-2_23', '10.1007/978-3-031-20056-4_23'),
]
p = os.path.join(sys.argv[1], 'references.bib')
s = open(p, 'rb').read().decode('utf-8')
for old, new in E:
    assert s.count(old) == 1, (old[:50], s.count(old))
    s = s.replace(old, new)
open(p, 'wb').write(s.encode('utf-8'))
print('%d edits applied' % len(E))
