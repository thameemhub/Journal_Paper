"""Byte-safe literal replacement (keeps CRLF/LF line endings exactly as they are).
Usage: python bytes_replace.py <file> <old> <new> <expected_count>
Fails without writing if <old> does not occur exactly <expected_count> times."""
import sys
path, old, new, n = sys.argv[1], sys.argv[2].encode('utf-8'), sys.argv[3].encode('utf-8'), int(sys.argv[4])
data = open(path, 'rb').read()
found = data.count(old)
if found != n:
    sys.exit('ABORT %s: expected %d occurrence(s) of %r, found %d' % (path, n, sys.argv[2], found))
open(path, 'wb').write(data.replace(old, new))
print('%s: replaced %d occurrence(s)' % (path, n))
