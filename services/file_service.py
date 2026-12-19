"""
Lightweight file parsing service for PDF, TXT, CSV, Python, Markdown, and JSON files.
"""

import io
from pathlib import Path

MAX_CHARS = 15000
SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".csv", ".py", ".md", ".json"}


def extract_text_from_upload(uploaded_file) -> tuple[str, str | None]:
    """
    Extract text from a Streamlit UploadedFile.
    Returns (extracted_text, error_message).
    """
    if uploaded_file is None:
        return "", None

    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        return "", f"Unsupported file type: `{suffix}`. Supported: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"

    try:
        raw_bytes = uploaded_file.getvalue()
        if suffix == ".pdf":
            text = _extract_pdf(raw_bytes)
        else:
            text = raw_bytes.decode("utf-8", errors="replace")

        text = text.strip()
        if not text:
            return "", f"No readable text found in `{uploaded_file.name}`."

        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS] + "\n\n[...truncated for performance...]"

        return text, None
    except Exception as exc:
        return "", f"Could not read `{uploaded_file.name}`: {exc}"


def _extract_pdf(raw_bytes: bytes) -> str:
    """Extract text from PDF bytes using pypdf."""
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(raw_bytes))
    pages = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            pages.append(page_text)
    return "\n\n".join(pages)
