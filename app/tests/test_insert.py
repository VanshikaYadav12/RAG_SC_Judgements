import json

from sentence_transformers import SentenceTransformer

from pymilvus import (
    connections,
    Collection
)

connections.connect(
    host="localhost",
    port="19530"
)

collection = Collection(
    "legal_rag"
)

print("Loading model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

with open(
    "data/chunks.json",
    "r",
    encoding="utf-8"
) as f:

    chunks = json.load(f)[:10]

texts = [
    chunk["text"]
    for chunk in chunks
]

print("Generating embeddings...")

embeddings = model.encode(
    texts,
    normalize_embeddings=True
).tolist()

data = []

for chunk, embedding in zip(
    chunks,
    embeddings
):

    data.append({
        "doc_id":
            chunk["doc_id"],

        "chunk_id":
            chunk["chunk_id"],

        "court":
            chunk["court"],

        "title":
            chunk["title"],

        "judgment_date":
            chunk["judgment_date"],

        "year":
            chunk["year"],

        "month":
            chunk["month"],

        "author":
            chunk["author"],

        "bench":
            chunk["bench"],

        "petitioner":
            chunk["petitioner"],

        "respondent":
            chunk["respondent"],

        "url":
            chunk["url"],

        "citations_count":
            chunk["citations_count"],

        "text":
             chunk["text"],

        "embedding":
            embedding
    })

collection.insert(data)

collection.flush()

print(
    "Inserted:",
    len(data)
)