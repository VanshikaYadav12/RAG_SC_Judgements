from pymilvus import MilvusClient

client = MilvusClient(
    uri="http://localhost:19530"
)

index_params = client.prepare_index_params()

# Dense Vector Index
index_params.add_index(
    field_name="dense",
    index_type="AUTOINDEX",
    metric_type="COSINE"
)

# Sparse BM25 Index
index_params.add_index(
    field_name="sparse",
    index_type="SPARSE_INVERTED_INDEX",
    metric_type="BM25"
)

client.create_index(
    collection_name="legal_bare_acts",
    index_params=index_params
)

print("Bare Acts Index Created")