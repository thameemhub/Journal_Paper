"""Round 36 (2026-11-30): add Lingesh N's ORCID (0009-0009-6287-8488) to the ORCID section and his biography.
No other change. Usage: python r36_orcid.py <overleaf_source_dir>"""
import os, sys

O = '0009-0009-6287-8488'
E = [
 ('\\noindent Mohammed Thameem Sulthan M - \\url{https://orcid.org/0009-0000-5414-9183}\\\\\n',
  '\\noindent Mohammed Thameem Sulthan M - \\url{https://orcid.org/0009-0000-5414-9183}\\\\\n'
  '\\noindent Lingesh N - \\url{https://orcid.org/' + O + '}\\\\\n'),
 ("Chennai, India (affiliated with Anna University, Chennai). He has actively participated",
  "Chennai, India (affiliated with Anna University, Chennai; e-mail: \\url{lingeshnagarajan35@gmail.com}, "
  "ORCID: \\url{https://orcid.org/" + O + "}). He has actively participated"),
]

p = os.path.join(sys.argv[1], 'main_ijprai_rewritten.tex')
s = open(p, 'rb').read().decode('utf-8')
for old, new in E:
    if old not in s and '\r\n' in s:
        old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    assert s.count(old) == 1, (old[:60], s.count(old))
    s = s.replace(old, new)
open(p, 'wb').write(s.encode('utf-8'))
print('%d edits applied' % len(E))
