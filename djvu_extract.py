#!/usr/bin/env python3
"""Extract text from a DJVU file using pure Python."""
import struct, sys, zlib

DJVPATH = '/opt/projects/deepseek/CFT/Quantum Groups in Two-Dimensional Physics - Cisar Gomez.djvu'

with open(DJVPATH, 'rb') as f:
    data = f.read()

# Parse IFF-style chunks
pos = 0
text_pages = {}
while pos < len(data) - 8:
    cid = data[pos:pos+4]
    if cid not in (b'FORM', b'DIRM', b'TXTz', b'TXTa', b'Djbz', b'Sjbz',
                   b'INCL', b'BG44', b'BGjp', b'FG44', b'FGjp',
                   b'Smmr', b'THUM', b'ANTa', b'ANTz', b'NAVM', b'INFO'):
        pos += 1
        continue
    try:
        size = struct.unpack('>I', data[pos+4:pos+8])[0]
    except:
        pos += 1
        continue
    cid_str = cid.decode('ascii','replace')
    if cid == b'FORM':
        pos += 12
    elif cid_str in ('TXTz',):
        raw = data[pos+8:pos+8+size]
        try:
            txt = zlib.decompress(raw).decode('utf-8', errors='replace')
            text_pages[pos] = txt
            print(f"Page at offset {pos}: {len(txt)} chars (zlib)")
        except:
            print(f"TXTz at {pos}: zlib failed ({size} bytes)")
        pos += 8 + size + (size % 2)
    else:
        pos += 8 + size + (size % 2)

print(f"\nTotal TXTz pages: {len(text_pages)}")
for offset, txt in list(text_pages.items())[:3]:
    print(f"\n=== Page offset {offset} ===")
    print(txt[:3000])
