"""Export presentation and teacher-aid PDFs with the same LibreOffice setup."""

from pathlib import Path
import subprocess


NOTES_PROFILE = Path("/tmp/p2-lo-notes")


def export(documents, out, profile):
    """Export distinct document names into a fresh output directory."""
    pdfs = [out / document.with_suffix(".pdf").name for document in documents]
    if len(set(pdfs)) != len(pdfs) or any(pdf.exists() for pdf in pdfs):
        raise ValueError("LibreOffice export requires distinct, unused PDF output paths")
    result = subprocess.run(
        ["soffice", f"-env:UserInstallation={profile.as_uri()}", "--headless",
         "--convert-to", "pdf", "--outdir", out, *documents],
        capture_output=True, text=True, timeout=300,
    )
    missing = [pdf.name for pdf in pdfs if not pdf.is_file() or not pdf.stat().st_size]
    if result.returncode or missing:
        raise RuntimeError(f"LibreOffice PDF export failed ({result.returncode}, missing {missing})\n"
                           f"{result.stdout}{result.stderr}")
    return pdfs
