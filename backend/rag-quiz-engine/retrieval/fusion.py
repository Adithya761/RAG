def reciprocal_rank_fusion(
    *result_lists: list[dict],
    k: int = 60,
    top_k: int = 5
) -> list[dict]:

    scores = {}
    documents = {}

    for results in result_lists:

        for rank, result in enumerate(results, start=1):

            chunk_id = result["id"]

            if chunk_id not in scores:
                scores[chunk_id] = 0.0
                documents[chunk_id] = result

            scores[chunk_id] += 1 / (k + rank)

    fused_results = []

    for chunk_id, score in scores.items():

        fused_results.append({
            **documents[chunk_id],
            "rrf_score": score
        })

    fused_results.sort(
        key=lambda item: item["rrf_score"],
        reverse=True
    )

    return fused_results[:top_k]
if __name__ == "__main__":

    dense_results = [
        {"id": "A", "text": "Document A"},
        {"id": "B", "text": "Document B"},
        {"id": "C", "text": "Document C"}
    ]

    bm25_results = [
        {"id": "B", "text": "Document B"},
        {"id": "C", "text": "Document C"},
        {"id": "A", "text": "Document A"}
    ]

    results = reciprocal_rank_fusion(
        dense_results,
        bm25_results,
        top_k=3
    )

    for rank, result in enumerate(results, start=1):
        print(
            rank,
            result["id"],
            round(result["rrf_score"], 6)
        )