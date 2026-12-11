
from ingestion.extract import extract_pdf

pdf_path = r"C:\Users\lalit\PycharmProjects\PythonProject2\rag-quiz-engine\data\documents\DSP unit 1.pdf"

pages = extract_pdf(pdf_path)

print("Total pages:", len(pages))

for page in pages[:5]:
    print(f"\nPage {page['page']}")
    print(page["text"][:500])
