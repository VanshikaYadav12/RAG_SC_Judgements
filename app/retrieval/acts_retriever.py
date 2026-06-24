from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer

RRF_K = 60

COLLECTION_NAME = "legal_bare_acts"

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
        doc_key = (
            f"{hit['entity'].get('act_name', '')}_"
            f"{hit['entity'].get('section_number', '')}"
        )

        scores[doc_key] = (
            scores.get(doc_key, 0)
            + 1 / (RRF_K + rank)
        )

        merged_hits[doc_key] = hit

    # BM25 Ranking
    for rank, hit in enumerate(
        bm25_results,
        start=1
    ):
        doc_key = (
            f"{hit['entity'].get('act_name', '')}_"
            f"{hit['entity'].get('section_number', '')}"
        )

        scores[doc_key] = (
            scores.get(doc_key, 0)
            + 1 / (RRF_K + rank)
        )

        if doc_key not in merged_hits:
            merged_hits[doc_key] = hit

    ranked = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        merged_hits[key]
        for key, _ in ranked
    ]


def hybrid_retrieve(
    query,
    top_k=10
):

    # ==========================
    # Dense Search
    # ==========================

    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    dense_results = client.search(
        collection_name=COLLECTION_NAME,
        data=[query_embedding],
        anns_field="dense",
        limit=top_k,
        output_fields=[
            "act_name",
            "chapter",
            "section_number",
            "section_title",
            "text",
            "url"
        ]
    )[0]

    # ==========================
    # BM25 Search
    # ==========================

    bm25_results = client.search(
        collection_name=COLLECTION_NAME,
        data=[query],
        anns_field="sparse",
        limit=top_k,
        output_fields=[
            "act_name",
            "chapter",
            "section_number",
            "section_title",
            "text",
            "url"
        ]
    )[0]

    # ==========================
    # RRF Fusion
    # ==========================

    fused_results = reciprocal_rank_fusion(
        dense_results,
        bm25_results
    )

    return fused_results[:top_k]


if __name__ == "__main__":

    query = "What is Aadhaar Number?"

    results = hybrid_retrieve(
        query="Section 30 Advocates Act",
        top_k=5
    )

    print("\n===== HYBRID RESULTS =====\n")

    for i, hit in enumerate(
        results,
        start=1
    ):

        entity = hit["entity"]

        print(f"Rank: {i}")

        print(
            f"Act: "
            f"{entity.get('act_name', '')}"
        )

        print(
            f"Section Number: "
            f"{entity.get('section_number', '')}"
        )

        print(
            f"Section Title: "
            f"{entity.get('section_title', '')}"
        )

        print(
            f"Chapter: "
            f"{entity.get('chapter', '')}"
        )

        print(
            f"URL: "
            f"{entity.get('url', '')}"
        )

        print(
            f"Text: "
            f"{entity.get('text', '')[:500]}"
        )

        print("-" * 100)