"""Compare label numbers and pages between two .aux files. Usage: python mathflag_compare_aux.py <a.aux> <b.aux>"""
import re, sys


def lab(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    return {a: (b, c) for a, b, c in re.findall(r'\\newlabel\{((?:fig|tab|eq|alg|sec|subsec)[^}]*)\}\{\{([^}]*)\}\{(\d+)\}', s)}


t, p = lab(sys.argv[1]), lab(sys.argv[2])
print('labels', len(t), len(p), '| only in one file:', sorted(set(t) ^ set(p)))
print('numbers that differ:', [(k, t[k][0], p[k][0]) for k in t if k in p and t[k][0] != p[k][0]])
print('pages that differ:', [(k, t[k][1], p[k][1]) for k in t if k in p and t[k][1] != p[k][1]])
