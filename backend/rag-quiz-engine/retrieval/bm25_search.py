import re
from rank_bm25 import BM25Okapi
from vectorstore.chroma import collection

def build_bm25_index():
    """Build a BM25 index from all chunks stored in ChromaDB."""

    data = collection.get(
        include=["documents", "metadatas"]
    )

    records = []

    for chunk_id, text, metadata in zip(
        data["ids"],
        data["documents"],
        data["metadatas"]
    ):
        records.append({
            "id": chunk_id,
            "text": text,
            "metadata": metadata
        })

    tokenized_corpus = [
        tokenize(record["text"])
        for record in records
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    return bm25, records

def tokenize(text: str) -> list[str]:
    """Convert text into lowercase searchable tokens."""
    return re.findall(r"[a-z0-9]+", text.lower())
def search_bm25(
    query: str,
    bm25,
    records: list[dict],
    top_k: int = 5,
    subject: str | None = None,
    unit: str | None = None
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    # Calculate BM25 scores for every document.
    scores = bm25.get_scores(query_tokens)

    ranked_results = []

    for index, score in enumerate(scores):
        record = records[index]
        metadata = record["metadata"]

        # Apply metadata filters.
        if subject and metadata["subject"] != subject.upper():
            continue

        if unit and metadata["unit"] != unit.upper():
            continue

        # Ignore documents with no lexical overlap.
        document_tokens = set(tokenize(record["text"]))

        if not document_tokens.intersection(query_tokens):
            continue

        ranked_results.append({
            "id": record["id"],
            "text": record["text"],
            "metadata": metadata,
            "score": float(score)
        })

    # Highest BM25 score first.
    ranked_results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return ranked_results[:top_k]
# if __name__ == "__main__":
#     bm25, records = build_bm25_index()
#
#     print("BM25 index created successfully!")
#     print("Total documents indexed:", len(records))
#     print("Sample document ID:", records[0]["id"])
#     print("Sample metadata:", records[0]["metadata"])

if __name__ == "__main__":

    bm25, records = build_bm25_index()

    query = "Explain Boyce Codd Normal Form with an example"

    results = search_bm25(
        query=query,
        bm25=bm25,
        records=records,
        top_k=5,
        subject="DBMS",
        unit="IV"
    )

    print("\n========== BM25 SEARCH RESULTS ==========")

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Score: {result['score']:.4f}")
        print(f"ID: {result['id']}")
        print(f"Page: {result['metadata']['page']}")
        print(f"Text: {result['text'][:300]}")

    print("\n=========================================")