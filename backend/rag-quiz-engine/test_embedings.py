
from ingestion.extract import extract_pdf
from ingestion.chunk import chunk_pages
from ingestion.embed import generate_embeddings

pdf_path = "data/documents/DSP unit 1.pdf"

pages = extract_pdf(pdf_path)
chunks = chunk_pages(pages, chunk_size=1000, overlap=150)

embedded_chunks = generate_embeddings(chunks)

print("Total chunks:", len(embedded_chunks))

first_chunk = embedded_chunks[0]
print("First chunk:", first_chunk)
print(len(first_chunk[0]))
# print("\nOriginal text:")
# print(first_chunk["text"][:200])
#
# print("\nEmbedding type:", type(first_chunk["embedding"]))
# print("Embedding dimensions:", len(first_chunk["embedding"]))
# print("First 10 values:", first_chunk["embedding"][::10])
# print(len(first_chunk["embedding"][::10]))
