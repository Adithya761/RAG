
import ollama

from vectorstore.chroma import collection


EMBEDDING_MODEL = "nomic-embed-text"


def retrieve_chunks(
    query: str,
    top_k: int = 3,
    subject: str | None = None,
    unit: str | None = None
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    # 1. Convert the user's question into an embedding.
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=query
    )

    query_embedding = response.embeddings[0]

    # 2. Construct metadata filters.
    conditions = []

    if subject:
        conditions.append({"subject": subject.upper()})

    if unit:
        conditions.append({"unit": unit.upper()})

    where = None

    if len(conditions) == 1:
        where = conditions[0]
    elif len(conditions) > 1:
        where = {"$and": conditions}

    # 3. Search ChromaDB.
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where=where,
        include=["documents", "metadatas", "distances"]
    )

    # 4. Format the retrieved chunks.
    retrieved_chunks = []

    for i in range(len(results["ids"][0])):
        retrieved_chunks.append({
            "id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks
