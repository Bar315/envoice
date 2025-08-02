# File: modules/pdf_parser.py
import fitz  # PyMuPDF
import logging

def extract_text_from_pdf(pdf_path: str) -> str | None:
    """
    Extracts text from a given PDF file.

    Args:
        pdf_path: The path to the PDF file.

    Returns:
        The extracted text as a string, or None if an error occurs.
    """
    try:
        with fitz.open(pdf_path) as doc:
            text = ""
            for page in doc:
                text += page.get_text()
            return text
    except Exception as e:
        logging.error(f"Could not read PDF {pdf_path}: {e}")
        return None
