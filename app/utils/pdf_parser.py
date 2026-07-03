import io

import fitz
import pytesseract

from PIL import Image
from fastapi import UploadFile


async def extract_pdf_text(
    file: UploadFile,
) -> str:
    """
    Extract text from a PDF.

    Strategy:
    1. Try direct text extraction using PyMuPDF.
    2. If no text is found, perform OCR using Tesseract.
    """

    pdf_bytes = await file.read()

    text = _extract_with_pymupdf(pdf_bytes)

    if text.strip():
        print("✅ Text extracted using PyMuPDF")
        return text

    print("⚠️ No embedded text found. Falling back to OCR...")

    text = _extract_with_ocr(pdf_bytes)

    return text


def _extract_with_pymupdf(
    pdf_bytes: bytes,
) -> str:

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf",
    )

    pages = []

    for page in document:

        page_text = page.get_text()

        if page_text:
            pages.append(page_text)

    document.close()

    return "\n".join(pages)


def _extract_with_ocr(
    pdf_bytes: bytes,
) -> str:

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf",
    )

    pages = []

    for page in document:

        pix = page.get_pixmap(
            dpi=300,
        )

        image = Image.open(
            io.BytesIO(
                pix.tobytes("png")
            )
        )

        page_text = pytesseract.image_to_string(
            image,
            lang="eng",
        )

        if page_text:
            pages.append(page_text)

    document.close()

    return "\n".join(pages)