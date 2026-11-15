"""Round 12: compare shapes (drawings) and text positions of an old and a new figure PDF. Read-only.
Usage: python fig_shape_compare.py <old.pdf> <new.pdf>
Lists the dashed container boxes (largest drawings) of both, and the largest shift of any text object that exists in both."""
import sys, fitz

a, b = fitz.open(sys.argv[1])[0], fitz.open(sys.argv[2])[0]


def boxes(pg):
    out = []
    for d in pg.get_drawings():
        r = d['rect']
        if d.get('dashes') and d['dashes'] not in ('[] 0', '[] 0.0') and r.width > 60 and r.height > 40:
            out.append(tuple(round(v, 1) for v in r))
    return sorted(set(out))


ba, bb = boxes(a), boxes(b)
print('dashed containers old:', ba)
print('dashed containers new:', bb)
if ba and len(ba) == len(bb):
    print('largest container edge change: %.2f pt' % max(max(abs(x - y) for x, y in zip(p, q)) for p, q in zip(ba, bb)))


def texts(pg):
    return {(''.join(chr(c[0]) for c in tr['chars']), i): tr['bbox'] for i, tr in enumerate(pg.get_texttrace())}


ta = [(''.join(chr(c[0]) for c in tr['chars']), tr['bbox']) for tr in a.get_texttrace()]
tb = [(''.join(chr(c[0]) for c in tr['chars']), tr['bbox']) for tr in b.get_texttrace()]
used, worst = set(), (0, '')
for s, r in ta:
    for j, (s2, r2) in enumerate(tb):
        if s2 == s and j not in used:
            used.add(j)
            d = max(abs(p - q) for p, q in zip(r, r2))
            worst = max(worst, (d, s))
            break
print('text objects old %d new %d | matched %d | largest shift of a kept text object: %.2f pt (%s)' % (len(ta), len(tb), len(used), worst[0], worst[1]))
# do kept labels stay inside their containers?
for s, r in tb:
    rr = fitz.Rect(r)
    for c in bb:
        cr = fitz.Rect(c)
        if rr.intersects(cr) and not cr.contains(rr):
            print('   text crosses a container edge:', s, tuple(round(v, 1) for v in r), 'container', c)
