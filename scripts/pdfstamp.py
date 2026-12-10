#!/usr/bin/env python3
"""pdfstamp.py - make a PDF reproducible and tie it to its lesson (coordination issues 23 and 30; Mark, 2026-12-10, NEW builds only).

  python3 scripts/pdfstamp.py FILE.pdf [--keywords "ARES-U-... ARES-L-..."] [--title "..."]
  from pdfstamp import stamp; stamp(path, keywords=None, title=None)

What it does, with no library beyond the standard one (no qpdf/pikepdf/pypdf on this machine):
  1. A LibreOffice PDF has its CreationDate (Info dictionary) replaced by 2026-01-01T00:00:00Z, same length, so no offset moves.
  2. The trailer, which comes after the cross-reference table so a change of length moves nothing, loses its changing parts:
     /ID becomes two fixed 16-byte strings and LibreOffice's /DocChecksum becomes a fixed value.
  3. A PDF with no Info dictionary (poppler pdfunite output, e.g. ReferenceFigures.pdf) given keywords/title gets an incremental update:
     one new Info object, a new xref section and a new trailer pointing back to the old one. The original bytes are untouched.
Two exports of the same deck then give byte-identical files. It stops with an error (nothing written) if the file is not in the expected shape.
Tested: LibreOffice 24.2 export and poppler pdfunite output; pdfinfo, pdftotext and Ghostscript read the results.
"""
import re
import sys

FIXED_DATE = b"D:20260101000000+00'00'"
ZERO_ID = b"<" + b"0" * 32 + b">"


def _literal_end(b, i):
    """b[i] == '(' : index just after the matching ')' of a PDF literal string (handles backslash escapes and nesting)."""
    depth = 0
    while i < len(b):
        c = b[i]
        if c == 0x5C: i += 2; continue
        if c == 0x28: depth += 1
        elif c == 0x29:
            depth -= 1
            if depth == 0: return i + 1
        i += 1
    raise ValueError("unterminated string in the PDF trailer")


def _id_span(b, start):
    """(begin, end) of '/ID [ ... ]' at or after `start` (in the last trailer), or None."""
    m = re.compile(rb"/ID\s*\[").search(b, start)
    if not m: return None
    i = m.end()
    while i < len(b) and b[i] != 0x5D:
        if b[i] == 0x28: i = _literal_end(b, i)
        elif b[i] == 0x3C: i = b.index(b">", i) + 1
        else: i += 1
    return m.start(), i + 1


def _esc(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)").encode("latin-1", "replace")


def stamp_bytes(b, keywords=None, title=None):
    t = b.rfind(b"trailer")
    sx = b.rfind(b"startxref")
    if t < 0 or sx < t or b.count(b"/Type /XRef") or b.count(b"/Type/XRef"):
        raise ValueError("not a classic-xref PDF (no trailer keyword, or a cross-reference stream)")
    head, trailer, tail = b[:t], b[t:sx], b[sx:]
    # 1. date: same length, only in the LibreOffice Info dictionary
    head = re.sub(rb"\(D:\d{14}[-+]\d{2}'\d{2}'\)", b"(" + FIXED_DATE + b")", head)
    # 2. trailer: fixed /ID and /DocChecksum
    span = _id_span(trailer, 0)
    if span: trailer = trailer[:span[0]] + b"/ID [" + ZERO_ID + b" " + ZERO_ID + b"]" + trailer[span[1]:]
    trailer = re.sub(rb"(/DocChecksum\s*/)[0-9A-Fa-f]+", lambda m: m.group(1) + b"0" * 32, trailer)
    out = head + trailer + tail
    has_info = re.search(rb"/Info\s+\d+\s+\d+\s+R", trailer) is not None
    if (keywords or title) and not has_info:
        # poppler's trailer /Size can be below its highest object number (pdfunite keeps the source numbering): take the larger
        size = max(int(re.search(rb"/Size\s+(\d+)", trailer).group(1)), max((int(n) for n in re.findall(rb"(?m)^(\d+) 0 obj", head)), default=0) + 1)
        root = re.search(rb"/Root\s+(\d+\s+\d+\s+R)", trailer).group(1)
        prev = int(re.search(rb"startxref\s+(\d+)", tail).group(1))
        info = b"<< /CreationDate (" + FIXED_DATE + b")"
        if title: info += b" /Title (" + _esc(title) + b")"
        if keywords: info += b" /Keywords (" + _esc(keywords) + b")"
        info += b" >>"
        if not out.endswith(b"\n"): out += b"\n"
        obj_at = len(out)
        out += b"%d 0 obj\n" % size + info + b"\nendobj\n"
        xref_at = len(out)
        out += b"xref\n%d 1\n%010d 00000 n \n" % (size, obj_at)
        out += b"trailer\n<< /Size %d /Root %s /Info %d 0 R /Prev %d /ID [%s %s] >>\nstartxref\n%d\n%%%%EOF\n" % (size + 1, root, size, prev, ZERO_ID, ZERO_ID, xref_at)
    return out


def stamp(path, keywords=None, title=None):
    b = open(path, "rb").read()
    out = stamp_bytes(b, keywords, title)
    open(path, "wb").write(out)
    return path


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    kw = a[a.index("--keywords") + 1] if "--keywords" in a else None
    ti = a[a.index("--title") + 1] if "--title" in a else None
    stamp(a[0], kw, ti)
    print("stamped", a[0])
