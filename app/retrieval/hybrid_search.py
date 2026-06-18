from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer

client = MilvusClient(
    uri="http://localhost:19530"
)

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

query = "What is anticipatory bail?"

query_embedding = model.encode(
    query,
    normalize_embeddings=True
).tolist()

dense_results = client.search(
    collection_name="legal_rag",
    data=[query_embedding],
    anns_field="dense",
    limit=5,
    output_fields=[
        "title",
        "court",
        "text",
        "chunk_id"
    ]
)

sparse_results = client.search(
    collection_name="legal_rag",
    data=[query],
    anns_field="sparse",
    limit=5,
    output_fields=[
        "title",
        "court",
        "text",
        "chunk_id"
    ]
)

print("\n===== DENSE RESULTS =====")

for hit in dense_results[0]:

    print(
        hit["entity"]["title"]
    )

print("\n===== BM25 RESULTS =====")

for hit in sparse_results[0]:

    print(
        hit["entity"]["title"]
    )