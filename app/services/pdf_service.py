import pdfplumber
import io

def extract_pages(file_bytes: bytes) -> dict:
    pages = {}

    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for i, page in enumerate(pdf.pages):
            pages[i + 1] = page.extract_text() or ""

    return pages