"""Move superseded files or folders into C:\\Journal_Paper\\archive_old, verify each file by size and SHA-256, and
append a log section to the given ARCHIVE_LOG.md. Nothing is deleted except folders left empty by the move.
Usage: python archive_move.py <ARCHIVE_LOG.md> <title> <src>=<dst_relative_to_archive_old> [...]"""
import hashlib, os, shutil, sys

ROOT = r'C:\Journal_Paper'
ARCH = os.path.join(ROOT, 'archive_old')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
log, title, pairs = sys.argv[1], sys.argv[2], [a.split('=', 1) for a in sys.argv[3:]]
rows = []


def move_file(src, dst):
    assert os.path.isfile(src), src
    assert not os.path.exists(dst), 'target exists: ' + dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    h, n = sha(src), os.path.getsize(src)
    shutil.move(src, dst)
    assert not os.path.exists(src) and os.path.getsize(dst) == n and sha(dst) == h
    rows.append((os.path.relpath(src, ROOT), os.path.relpath(dst, ROOT), n, h[:12]))


for src, rel in pairs:
    src = os.path.join(ROOT, src)
    dst = os.path.join(ARCH, rel)
    if os.path.isdir(src):
        for dp, _, fs in os.walk(src):
            for f in sorted(fs):
                p = os.path.join(dp, f)
                move_file(p, os.path.join(dst, os.path.relpath(p, src)))
        for dp, ds, fs in os.walk(src, topdown=False):
            assert not fs, dp
            os.rmdir(dp)
    else:
        move_file(src, dst)

new = not os.path.exists(log)
with open(log, 'a', encoding='utf-8', newline='\n') as f:
    if new:
        f.write('# Archive log\n\nFiles moved into `C:\\Journal_Paper\\archive_old\\`. **Nothing was deleted.** '
                'Every file was checked after the move: same size and same SHA-256 as before.\n')
    f.write('\n## %s (%d files)\n\n| From | To | Bytes | SHA-256 (first 12) |\n|---|---|---|---|\n' % (title, len(rows)))
    for a, b, n, h in rows:
        f.write('| `%s` | `%s` | %d | `%s` |\n' % (a, b, n, h))
print('moved %d files' % len(rows))
