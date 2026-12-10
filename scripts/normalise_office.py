#!/usr/bin/env python3
"""Fixed build date for Python-built Office files (coordination issue #30; Mark, 2026-12-10: NEW builds only).
Stamps 2026-01-01T00:00:00Z in docProps/core.xml (dcterms:created and dcterms:modified) and on every ZIP entry, and changes
nothing else (entry order, names, bytes and compression are kept). Python counterpart of generators/lib/normalise.js.

Use in a builder (one line near the imports; every later Document.save / Presentation.save is normalised):
    sys.path.insert(0, "<repo>/scripts"); import normalise_office; normalise_office.install()
Or on finished files:   python3 scripts/normalise_office.py FILE.docx [FILE.pptx ...]
"""
import os, re, sys, shutil, tempfile, zipfile

FIXED_ISO = "2026-01-01T00:00:00Z"
FIXED_DT = (2026, 1, 1, 0, 0, 0)
_CORE = re.compile(r"(<dcterms:(created|modified)\b[^>]*>)[^<]*(</dcterms:\2>)")


def normalise_office_zip(path):
    path = os.fspath(path)
    fd, tmp = tempfile.mkstemp(suffix=".tmp", dir=os.path.dirname(os.path.abspath(path)))
    os.close(fd)
    try:
        with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for zi in zin.infolist():
                data = zin.read(zi.filename)
                if zi.filename == "docProps/core.xml":
                    data = _CORE.sub(lambda m: m.group(1) + FIXED_ISO + m.group(3), data.decode("utf-8")).encode("utf-8")
                ni = zipfile.ZipInfo(zi.filename, FIXED_DT)
                ni.compress_type = zipfile.ZIP_DEFLATED if not zi.is_dir() else zipfile.ZIP_STORED
                ni.external_attr = zi.external_attr
                ni.create_system = zi.create_system
                zout.writestr(ni, data)
        shutil.move(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def install():
    """Patch python-docx and python-pptx so every save() to a file path ends with the fixed date."""
    patched = []
    for mod, cls in (("docx.document", "Document"), ("pptx.presentation", "Presentation")):
        try:
            m = __import__(mod, fromlist=[cls])
        except ImportError:
            continue
        c = getattr(m, cls)
        if getattr(c.save, "_fixed_date", False):
            continue
        orig = c.save

        def save(self, file, _orig=orig):
            _orig(self, file)
            if isinstance(file, (str, os.PathLike)):
                normalise_office_zip(file)
        save._fixed_date = True
        c.save = save
        patched.append(cls)
    return patched


if __name__ == "__main__":
    for f in sys.argv[1:]:
        normalise_office_zip(f); print("normalised", f)
