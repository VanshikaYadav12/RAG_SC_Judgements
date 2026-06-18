from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer
from app.retrieval.rrf import reciprocal_rank_fusion

RRF_K = 60

client = MilvusClient(
    uri="http://localhost:19530"
)

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)


def reciprocal_rank_fusion(
    dense_results,
    bm25_results
):
    scores = {}

    merged_hits = {}

    # Dense Ranking
    for rank, hit in enumerate(
        dense_results,
        start=1
    ):
        chunk_id = hit["entity"]["chunk_id"]

        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + 1 / (RRF_K + rank)
        )

        merged_hits[chunk_id] = hit

    # BM25 Ranking
    for rank, hit in enumerate(
        bm25_results,
        start=1
    ):
        chunk_id = hit["entity"]["chunk_id"]

        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + 1 / (RRF_K + rank)
        )

        if chunk_id not in merged_hits:
            merged_hits[chunk_id] = hit

    ranked = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        merged_hits[chunk_id]
        for chunk_id, _ in ranked
    ]


def hybrid_retrieve(
    query,
    top_k=10
):

    # ------------------------
    # Dense Search
    # ------------------------

    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    dense_results = client.search(
        collection_name="legal_rag",
        data=[query_embedding],
        anns_field="dense",
        limit=top_k,
        output_fields=[
            "chunk_id",
            "title",
            "court",
            "text",
            "doc_id",
            "year"
        ]
    )[0]

    # ------------------------
    # BM25 Search
    # ------------------------

    bm25_results = client.search(
        collection_name="legal_rag",
        data=[query],
        anns_field="sparse",
        limit=top_k,
        output_fields=[
            "chunk_id",
            "title",
            "court",
            "text",
            "doc_id",
            "year"
        ]
    )[0]

    # ------------------------
    # RRF Fusion
    # ------------------------

    fused_results = reciprocal_rank_fusion(
        dense_results,
        bm25_results
    )

    return fused_results[:top_k]


if __name__ == "__main__":

    query = "What are the principles governing anticipatory bail?"

    results = hybrid_retrieve(
        query=query,
        top_k=5
    )

    print("\n===== HYBRID RESULTS =====\n")

    for i, hit in enumerate(
        results,
        start=1
    ):

        entity = hit["entity"]

        print(f"Rank: {i}")
        print(f"Title: {entity['title']}")
        print(f"Court: {entity['court']}")
        print(f"Chunk ID: {entity['chunk_id']}")
        print(
            f"Text: {entity['text'][:500]}"
        )
        print("-" * 100)