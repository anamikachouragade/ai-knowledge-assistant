from pypdf import PdfReader


def extract_text_from_pdf(file_path: str):
    """
    Extract text from a PDF while preserving page numbers.

    Returns:
        list of dictionaries containing page number and page text.
    """

    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "text": text
        })

    return pages
