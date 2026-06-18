# app/retrieval/rrf.py

def reciprocal_rank_fusion(
    dense_results,
    bm25_results,
    k=60
):
    scores = {}

    for rank, hit in enumerate(
        dense_results,
        start=1
    ):
        chunk_id = hit["entity"]["chunk_id"]

        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + 1 / (k + rank)
        )

    for rank, hit in enumerate(
        bm25_results,
        start=1
    ):
        chunk_id = hit["entity"]["chunk_id"]

        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + 1 / (k + rank)
        )

    return scores