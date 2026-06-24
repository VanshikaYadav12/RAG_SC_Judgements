import json


from sentence_transformers import (
    SentenceTransformer
)

from pymilvus import (
    MilvusClient
)


BATCH_SIZE = 500

COLLECTION_NAME = "legal_bare_acts"

INPUT_FILE = (
    "app/data/acts_sections_async.jsonl"
)

print("Connecting to Milvus...")

client = MilvusClient(
    uri="http://localhost:19530"
)

print("Loading Embedding Model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

print("Loading Acts Data...")

records = []

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as f:

    for line in f:

        records.append(
            json.loads(line)
        )

total_records = len(records)

print(
    f"Total Sections: {total_records}"
)

RESUME_FROM = 37000
MAX_TEXT_LENGTH = 65000

for start in range(
    RESUME_FROM,
    total_records,
    BATCH_SIZE
):

    end = min(
        start + BATCH_SIZE,
        total_records
    )

    batch = records[start:end]

    texts = [
        item["text"]
        for item in batch
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    ).tolist()

    insert_data = []

    for item, embedding in zip(
        batch,
        embeddings
    ):

        insert_data.append({

            "act_name":
                item.get(
                    "act_name",
                    ""
                ),

            "chapter":
                item.get(
                    "chapter",
                    ""
                ),

            "section_number":
                item.get(
                    "section_number",
                    ""
                ),

            "section_title":
                item.get(
                    "section_title",
                    ""
                ),

            "url":
                item.get(
                    "url",
                    ""
                ),

            "text":
                item.get(
                    "text",
                    ""
                )[:65000],

            "dense":
                embedding
        })

    print(
        f"Inserting "
        f"{start} -> {end}"
    )

    client.insert(
        collection_name=
        COLLECTION_NAME,
        data=insert_data
    )

print(
    "\nActs Ingestion Complete!"
)