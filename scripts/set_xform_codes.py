"""Copy a gzipped NIfTI-1 file with its sform and qform codes set to 5 (template).

The images of tpl-VALiDATe29 carried code 4 (MNI152), written at the intake of December 2021,
although this squirrel monkey template is in a space of its own (the authors' files carry
codes 0 and 1, or 1 and 1, never 4). This script rewrites the two int16 fields of the header
(qform_code at byte 252, sform_code at byte 254) and nothing else: the decompressed output
differs from the input in those four bytes at most.

Usage: python set_xform_codes.py IN_FILE OUT_FILE
"""

import gzip
import struct
import sys

src, out = sys.argv[1:3]
with gzip.open(src, 'rb') as f:
    raw = bytearray(f.read())
order = next((o for o in '<>' if struct.unpack(f'{o}i', raw[:4])[0] == 348), None)
if order is None or raw[344:348] != b'n+1\0':
    raise SystemExit(f'{src}: not a single-file NIfTI-1 image')
raw[252:256] = struct.pack(f'{order}hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(raw)
