"""Round 11: move superseded outputs into C:\\Journal_Paper\\archive_old and log every moved file. Nothing is deleted.
Usage: python archive_old_builds.py <ARCHIVE_LOG.md>"""
import glob, hashlib, os, shutil, sys

ROOT = r'C:\Journal_Paper'
ARCH = os.path.join(ROOT, 'archive_old')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
rows = []


def move(src, dst):
    assert os.path.isfile(src), src
    assert not os.path.exists(dst), 'target exists: ' + dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    h, size = sha(src), os.path.getsize(src)
    shutil.move(src, dst)
    assert os.path.isfile(dst) and not os.path.exists(src) and sha(dst) == h and os.path.getsize(dst) == size
    rows.append((os.path.relpath(src, ROOT), os.path.relpath(dst, ROOT), size, h[:12]))


# 1. older PDF builds, rounds 6 to 9
pdfs = []
for d in sorted(glob.glob(os.path.join(ROOT, 'layout_rounds', 'round[6-9]_*'))):
    for f in sorted(glob.glob(os.path.join(d, '*.pdf'))):
        pdfs.append(f)
for f in pdfs:
    move(f, os.path.join(ARCH, 'pdf_builds', os.path.basename(os.path.dirname(f)), os.path.basename(f)))
n_pdf = len(rows)

# 2. old Overleaf folder, file by file so that every file is verified
old = os.path.join(ROOT, 'overleaf_upload_2026-11-15')
files = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(old) for f in fs)
for f in files:
    move(f, os.path.join(ARCH, 'overleaf_upload_2026-11-15', os.path.relpath(f, old)))
left = [os.path.join(dp, f) for dp, _, fs in os.walk(old) for f in fs]
assert not left, left
for dp, ds, fs in os.walk(old, topdown=False):  # remove the now-empty folders only
    os.rmdir(dp)

with open(sys.argv[1], 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Archive log, 2026-11-15\n\nFiles moved into `C:\\Journal_Paper\\archive_old\\`. **Nothing was deleted.** '
            'Every file was checked after the move: same size and same SHA-256 as before.\n\n')
    f.write('## 1. Older PDF builds, rounds 6 to 9 (%d files)\n\nNow in `archive_old\\pdf_builds\\`, in a sub-folder named after the round each came from.\n\n' % n_pdf)
    f.write('| From | To | Bytes | SHA-256 (first 12) |\n|---|---|---|---|\n')
    for a, b, size, h in rows[:n_pdf]:
        f.write('| `%s` | `%s` | %d | `%s` |\n' % (a, b, size, h))
    f.write('\n## 2. Old Overleaf folder (%d files)\n\n`overleaf_upload_2026-11-15\\` is now `archive_old\\overleaf_upload_2026-11-15\\`, with the same sub-folders. '
            'The empty original folder was removed after its last file had been moved.\n\n' % (len(rows) - n_pdf))
    f.write('| From | To | Bytes | SHA-256 (first 12) |\n|---|---|---|---|\n')
    for a, b, size, h in rows[n_pdf:]:
        f.write('| `%s` | `%s` | %d | `%s` |\n' % (a, b, size, h))
print('moved: %d PDFs, %d Overleaf files' % (n_pdf, len(rows) - n_pdf))
