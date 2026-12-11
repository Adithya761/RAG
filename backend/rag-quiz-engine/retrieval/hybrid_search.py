from retrieval.search import retrieve_chunks
from retrieval.bm25_search import (
    build_bm25_index,
    search_bm25
)
from retrieval.fusion import reciprocal_rank_fusion


# Build BM25 index once when this module is loaded.
BM25_INDEX, BM25_RECORDS = build_bm25_index()


def hybrid_search(
    query: str,
    top_k: int = 5,
    candidate_k: int = 10,
    subject: str | None = None,
    unit: str | None = None
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0 or candidate_k <= 0:
        raise ValueError("top_k and candidate_k must be positive.")

    # 1. Dense semantic retrieval
    dense_results = retrieve_chunks(
        query=query,
        top_k=candidate_k,
        subject=subject,
        unit=unit
    )

    # 2. BM25 lexical retrieval
    bm25_results = search_bm25(
        query=query,
        bm25=BM25_INDEX,
        records=BM25_RECORDS,
        top_k=candidate_k,
        subject=subject,
        unit=unit
    )

    # 3. Combine both rankings using RRF
    hybrid_results = reciprocal_rank_fusion(
        dense_results,
        bm25_results,
        k=60,
        top_k=top_k
    )

    return hybrid_results

if __name__ == "__main__":

    query = "Explain about deadlocks"

    results = hybrid_search(
        query=query,
        top_k=5,
        candidate_k=10,
    )

    print("\n========== HYBRID SEARCH RESULTS ==========")

    for rank, result in enumerate(results, start=1):

        print(f"\nRank: {rank}")
        print(f"RRF Score: {result['rrf_score']:.6f}")
        print(f"ID: {result['id']}")
        print(f"Subject: {result['metadata']['subject']}")
        print(f"Unit: {result['metadata']['unit']}")
        print(f"Page: {result['metadata']['page']}")
        print(f"Text: {result['text'][:300]}")

    print("\n===========================================")