
from ingestion.extract import extract_pdf
from ingestion.chunk import chunk_pages

pdf_path = "data/documents/DSP unit 1.pdf"
pages = extract_pdf(pdf_path)

chunks = chunk_pages(
    pages,
    chunk_size=1000,
    overlap=150
)

print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

for chunk in chunks[:3]:
    print("\n" + "=" * 50)
    print("Chunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page"])
    print("Characters:", len(chunk["text"]))
    print("Text:", chunk["text"][:300])
