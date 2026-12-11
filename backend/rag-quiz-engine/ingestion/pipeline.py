
from pathlib import Path
import re

from ingestion.extract import extract_pdf
from ingestion.chunk import chunk_pages
from ingestion.embed import generate_embeddings
from vectorstore.chroma import store_embeddings


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS_DIR = PROJECT_ROOT / "data" / "documents"


def create_document_id(filename: str) -> str:
    """Create a stable ID from a PDF filename."""
    name = Path(filename).stem.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")



def infer_metadata(filename: str) -> dict:
    """Infer subject and unit from document filenames."""
    name = filename.lower()

    if name.startswith("os_unit_"):
        match = re.search(r"os_unit_([ivx]+)_", name)
        subject = "OS"
        unit = match.group(1).upper() if match else "UNKNOWN"

    elif name.startswith("dbms_unit_"):
        match = re.search(r"dbms_unit_([ivx]+)_", name)
        subject = "DBMS"
        unit = match.group(1).upper() if match else "UNKNOWN"

    elif name.startswith("dsp"):
        match = re.search(r"unit[_ ]*(\d+)", name)
        subject = "DSP"
        unit = match.group(1) if match else "UNKNOWN"

    else:
        match = re.search(r"module[-_ ]*(\d+)", name)
        subject = "UNCLASSIFIED"
        unit = match.group(1) if match else "UNKNOWN"

    return {"subject": subject, "unit": unit}


def ingest_pdf(pdf_path: Path) -> int:
    """Extract, chunk, embed and store one PDF."""

    print(f"\nProcessing: {pdf_path.name}")

    document_id = create_document_id(pdf_path.name)
    metadata = infer_metadata(pdf_path.name)

    # 1. Extract text page by page.
    pages = extract_pdf(str(pdf_path))

    if not any(page["text"].strip() for page in pages):
        print("No extractable text found. Skipping this PDF.")
        return 0

    # 2. Split extracted text into chunks.
    chunks = chunk_pages(
        pages,
        chunk_size=1000,
        overlap=150
    )

    # 3. Attach document-level and chunk-level metadata.
    prepared_chunks = []

    for index, chunk in enumerate(chunks):
        prepared_chunks.append({
            **chunk,
            "chunk_id": f"{document_id}:{index}",
            "document_id": document_id,
            "source_file": pdf_path.name,
            "subject": metadata["subject"],
            "unit": metadata["unit"],
            "chunk_index": index,
            "content_type": "study_material"
        })

    # 4. Generate embeddings using Ollama.
    embedded_chunks = generate_embeddings(prepared_chunks)

    # 5. Store chunks and embeddings in ChromaDB.
    total_count = store_embeddings(embedded_chunks)

    print(f"Subject: {metadata['subject']}")
    print(f"Unit: {metadata['unit']}")
    print(f"Pages extracted: {len(pages)}")
    print(f"Chunks created: {len(embedded_chunks)}")
    print(f"Total chunks in ChromaDB: {total_count}")

    return len(embedded_chunks)


def ingest_directory(directory: Path = DOCUMENTS_DIR) -> None:
    """Ingest every PDF in the documents directory."""

    pdf_files = sorted(directory.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in: {directory}")
        return

    print(f"Found {len(pdf_files)} PDF files.")

    total_chunks = 0

    for pdf_path in pdf_files:
        try:
            total_chunks += ingest_pdf(pdf_path)
        except Exception as error:
            print(f"Failed to process {pdf_path.name}: {error}")

    print("\n========== INGESTION SUMMARY ==========")
    print(f"PDF files found: {len(pdf_files)}")
    print(f"Chunks ingested in this run: {total_chunks}")
    print("=======================================")


if __name__ == "__main__":
    ingest_directory()
