from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from docx import Document
from openpyxl import load_workbook
from pptx import Presentation
from pypdf import PdfReader


def extract(name, data):
    ext = Path(name).suffix.lower()
    if ext not in {".pdf", ".docx", ".pptx", ".xlsx"}:
        raise ValueError("Unsupported format")
    if len(data) > 10_000_000:
        raise ValueError("File exceeds 10 MB")
    stream = BytesIO(data)
    if ext != ".pdf":
        with ZipFile(stream) as archive:
            if sum(f.file_size for f in archive.infolist()) > 40_000_000:
                raise ValueError("Office file too large")
        stream.seek(0)
    if ext == ".pdf":
        return "\n".join(p.extract_text() or "" for p in PdfReader(stream).pages)
    if ext == ".docx":
        return "\n".join(p.text for p in Document(stream).paragraphs)
    if ext == ".pptx":
        return "\n".join(
            s.text
            for p in Presentation(stream).slides
            for s in p.shapes
            if s.has_text_frame
        )
    book = load_workbook(stream, read_only=True, data_only=True)
    try:
        return "\n".join(
            " ".join(str(v) for v in row if v is not None)
            for ws in book
            for row in ws.values
        )
    finally:
        book.close()


def passages(files):
    result = []
    if not files or len(files) > 10:
        raise ValueError("Choose one to ten documents")
    for f in files:
        text = extract(f.name, f.getvalue()).strip()
        if not text:
            raise ValueError("No readable text. Scans require OCR first.")
        if len(text) > 500_000:
            raise ValueError("Too much text in one file")
        result.extend(
            f"[{f.name} · {i // 800 + 1}] " + text[i : i + 900]
            for i in range(0, len(text), 800)
        )
    return result
