"""Module 1a: extract plain text from PDF, DOCX or TXT files."""
import re
import pdfplumber
from docx import Document


def extract_text(file_obj, filename: str) -> str:
    """Read an uploaded file or open file and return its text."""
    name = filename.lower()
    if name.endswith(".pdf"):
        text = _read_pdf(file_obj)
    elif name.endswith(".docx"):
        text = _read_docx(file_obj)
    elif name.endswith(".txt"):
        raw = file_obj.read()
        text = raw.decode("utf-8", errors="ignore") if isinstance(raw, bytes) else raw
    else:
        raise ValueError("Unsupported file type. Please upload PDF, DOCX or TXT.")
    return clean_text(text)


def _read_pdf(file_obj) -> str:
    pages = []
    with pdfplumber.open(file_obj) as pdf:
        for page in pdf.pages:
            pages.append(page.extract_text() or "")
    text = "\n".join(pages)
    if len(text.strip()) < 50:
        raise ValueError(
            "No readable text found. This may be a scanned PDF; OCR is not "
            "included in this prototype (see Limitations)."
        )
    return text


def _read_docx(file_obj) -> str:
    doc = Document(file_obj)
    return "\n".join(p.text for p in doc.paragraphs)


def clean_text(text: str) -> str:
    """Normalise whitespace, quotes and page-number noise."""
    text = text.replace("\r", "\n")
    text = text.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")
    text = re.sub(r"[ \t]+", " ", text)            # collapse spaces
    text = re.sub(r"\n{3,}", "\n\n", text)         # collapse blank lines
    text = re.sub(r"(?im)^\s*page\s+\d+(\s+of\s+\d+)?\s*$", "", text)  # page numbers
    return text.strip()
