from pymilvus import MilvusClient

client = MilvusClient(
    uri="http://localhost:19530"
)

results = client.search(
    collection_name="legal_rag",
    data=["anticipatory bail"],
    anns_field="sparse",
    limit=5,
    output_fields=[
        "title",
        "court",
        "text"
    ]
)

for hit in results[0]:
    print("\nScore:", hit["distance"])
    print("Title:", hit["entity"]["title"])
    print("Court:", hit["entity"]["court"])
    print("Text:", hit["entity"]["text"][:500])