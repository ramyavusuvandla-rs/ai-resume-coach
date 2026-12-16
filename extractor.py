"""Utilities for extracting text from resume files."""

import pdfplumber


def extract_text_from_pdf(file) -> str:
    """Extract and return the text content from all pages of a PDF file."""
    pages = []
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)
    return "\n".join(pages).strip()
