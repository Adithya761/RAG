
from pathlib import Path
from pypdf import PdfReader


def extract_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.

    Returns:
        List of dictionaries containing page number and text.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        extracted_pages.append({
            "page": page_number,
            "text": text.strip()
        })

    return extracted_pages


if __name__ == "__main__":

    pdf_path = "../../sample.pdf"

    pages = extract_pdf(pdf_path)

    print(f"Total pages extracted: {len(pages)}")

    for page in pages[:2]:
        print(f"\nPage {page['page']}")
        print(page["text"][:500])
