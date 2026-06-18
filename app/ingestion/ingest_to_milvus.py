import json

from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

BATCH_SIZE = 500

print("Connecting to Milvus...")

client = MilvusClient(
    uri="http://localhost:19530"
)

COLLECTION_NAME = "legal_rag"

print("Loading embedding model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

print("Loading chunks...")

with open(
    "data/chunks.json",
    "r",
    encoding="utf-8"
) as f:
    chunks = json.load(f)

total_chunks = len(chunks)

RESUME_FROM = 39000

print(f"Total Chunks: {total_chunks}")
print(f"Resuming from: {RESUME_FROM}")

for start in range(
    RESUME_FROM,
    total_chunks,
    BATCH_SIZE
):

    end = min(
        start + BATCH_SIZE,
        total_chunks
    )

    batch = chunks[start:end]

    texts = [
        item["text"]
        for item in batch
    ]

    dense_embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    ).tolist()

    insert_data = []

    for chunk, embedding in zip(
        batch,
        dense_embeddings
    ):

        insert_data.append({

            "doc_id":
                chunk["doc_id"],

            "chunk_id":
                chunk["chunk_id"],

            "court":
                chunk.get("court") or "",

            "title":
                chunk.get("title") or "",

            "judgment_date":
                chunk.get("judgment_date") or "",

            "year":
                chunk.get("year") or 0,

            "month":
                chunk.get("month") or 0,

            "author":
                chunk.get("author") or "",

            "bench":
                chunk.get("bench") or "",

            "petitioner":
                chunk.get("petitioner") or "",

            "respondent":
                chunk.get("respondent") or "",

            "url":
                chunk.get("url") or "",

            "citations_count":
                chunk.get("citations_count") or 0,

            "text":
                chunk["text"],

            "dense":
                embedding
        })

    print(
        f"Inserting batch {start} -> {end} | Records: {len(insert_data)}"
    )

    client.insert(
        collection_name=COLLECTION_NAME,
        data=insert_data
    )

    if end % 5000 == 0:
        print(
            f"Inserted {end}/{total_chunks}"
        )

print("\nDone!")