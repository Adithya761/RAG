
from pathlib import Path
import chromadb


# Resolve the database path relative to the project root.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHROMA_PATH = PROJECT_ROOT / "chroma_db"

# Create a persistent ChromaDB client.
client = chromadb.PersistentClient(path=str(CHROMA_PATH))

# One shared collection for all subjects and units.
collection = client.get_or_create_collection(
    name="study_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_embeddings(embedded_chunks: list[dict]) -> int:
    if not embedded_chunks:
        return collection.count()

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for chunk in embedded_chunks:
        ids.append(chunk["chunk_id"])
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])

        metadatas.append({
            "document_id": chunk["document_id"],
            "source_file": chunk["source_file"],
            "subject": chunk["subject"],
            "unit": chunk["unit"],
            "page": chunk["page"],
            "chunk_index": chunk["chunk_index"],
            "start": chunk["start"],
            "end": chunk["end"],
            "content_type": chunk["content_type"]
        })

    # Remove old chunks for these documents before inserting
    # the latest version. This prevents stale chunks after re-ingestion.
    document_ids = list({
        chunk["document_id"] for chunk in embedded_chunks
    })

    for document_id in document_ids:
        collection.delete(
            where={"document_id": document_id}
        )

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection.count()
