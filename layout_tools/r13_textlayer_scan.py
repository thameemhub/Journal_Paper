"""Round 13, Step 5: text-layer scan of the whole paper. Read-only.
Usage: python r13_textlayer_scan.py <before.pdf> <after.pdf>
Reports for the after PDF: white, invisible (render mode 3), transparent, off-page and sub-3-pt characters,
U+FFFD and private-use characters, tabs and control characters, command fragments; and the non-ASCII characters
that occur in the after PDF but not in the before PDF (new symbols).
Each page is read in its own process (worker mode: --page <pdf> <index>), because get_texttrace over many pages
in one process crashes this PyMuPDF build."""
import collections, json, re, subprocess, sys

FRAG = re.compile(r'(?<![A-Za-z])(extit|extbf|ewline|abular|ightarrow|textsf|mathrm|includegraphics|begin\{|end\{)|\\[A-Za-z]{2,}')


def page(path, i):
    import fitz
    pg = fitz.open(path).load_page(i)
    R = pg.rect
    res = collections.defaultdict(list)
    for tr in pg.get_texttrace():
        s = ''.join(chr(c[0]) for c in tr['chars'])
        if not s.strip():
            continue
        col = tr.get('color') or (0, 0, 0)
        if len(col) >= 3 and min(col[:3]) > 0.9:
            res['white'].append(s[:30])
        if tr.get('type') == 3:
            res['invisible'].append(s[:30])
        if tr.get('opacity', 1) < 0.99:
            res['transparent'].append(s[:30])
        if tr['size'] < 3:
            res['under 3 pt'].append([s[:30], round(tr['size'], 2)])
        for c in tr['chars']:
            b = fitz.Rect(c[3])
            if not b.is_empty and not R.contains(b):
                res['off page'].append(chr(c[0]))
    t = pg.get_text()
    chars = collections.Counter()
    for ch in t:
        o = ord(ch)
        if o == 0xFFFD:
            res['replacement U+FFFD'].append(1)
        elif 0xE000 <= o <= 0xF8FF or o >= 0xF0000:
            res['private use'].append(hex(o))
        elif ch == '\t' or (o < 32 and ch != '\n') or o == 0x7F:
            res['tab or control'].append(hex(o))
        if o > 127:
            chars[ch] += 1
    res['command fragment'] = [m.group(0) for m in FRAG.finditer(t)]
    print(json.dumps(dict(res=res, chars=chars), ensure_ascii=False))


def scan(path):
    import fitz
    n = fitz.open(path).page_count
    res, chars = collections.defaultdict(list), collections.Counter()
    for i in range(n):
        r = subprocess.run([sys.executable, __file__, '--page', path, str(i)], capture_output=True, text=True, encoding='utf-8')
        if r.returncode:
            res['page could not be read'].append(i + 1)
            continue
        j = json.loads(r.stdout)
        for k, v in j['res'].items():
            res[k] += [(i + 1, x) for x in v]
        chars.update(j['chars'])
    return res, chars


if __name__ == '__main__':
    if sys.argv[1] == '--page':
        page(sys.argv[2], int(sys.argv[3]))
        sys.exit(0)
    rb, cb = scan(sys.argv[1])
    ra, ca = scan(sys.argv[2])
    print('after: %s' % sys.argv[2])
    for k in ('white', 'invisible', 'transparent', 'under 3 pt', 'off page', 'replacement U+FFFD', 'private use', 'tab or control',
              'command fragment', 'page could not be read'):
        print('  %-22s %d %s' % (k, len(ra[k]), ra[k][:8]))
    new = {('U+%04X %s' % (ord(c), c)): n for c, n in ca.items() if c not in cb}
    gone = {('U+%04X %s' % (ord(c), c)): n for c, n in cb.items() if c not in ca}
    print('  non-ASCII characters new in the after PDF: %s' % new)
    print('  non-ASCII characters no longer present:     %s' % gone)
    print('  before, for comparison: tab or control %d, replacement %d, under 3 pt %d' % (len(rb['tab or control']), len(rb['replacement U+FFFD']), len(rb['under 3 pt'])))
